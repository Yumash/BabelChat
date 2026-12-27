"""Translation pipeline: watcher -> parser -> filters -> translation stage -> output."""

from __future__ import annotations

import itertools
import logging
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from lingua import Language

from app import debug_log
from app.cache import DEFAULT_DB_PATH, TranslationCache
from app.dedup import SCREEN_REPEAT_WINDOW, DeduplicationBuffer
from app.detector import ChatLanguageDetector
from app.parser import Channel, parse_line
from app.session_chat import SessionChat
from app.text_utils import clean_message_text
from app.translation_delivery import TranslationDelivery
from app.translation_stage import TranslatedMessage, run_translation
from app.translator import TranslatorService
from app.watcher import ChatLogWatcher

logger = logging.getLogger(__name__)


@dataclass
class PipelineConfig:
    """Pipeline configuration."""

    chatlog_path: Path = Path("WoWChatLog.txt")
    # Provider credentials keyed by provider id — see app.translators.
    providers: dict[str, dict[str, str]] = field(default_factory=dict)
    translator_priority: str = "gigachat"
    target_lang: str = "EN"
    own_language: Language = Language.ENGLISH
    own_character: str = ""
    enabled_channels: set[Channel] = field(
        default_factory=lambda: {
            Channel.SAY,
            Channel.YELL,
            Channel.PARTY,
            Channel.PARTY_LEADER,
            Channel.RAID,
            Channel.RAID_LEADER,
            Channel.GUILD,
            Channel.WHISPER_FROM,
            Channel.WHISPER_TO,
            Channel.INSTANCE,
            Channel.INSTANCE_LEADER,
        }
    )
    skip_own_messages: bool = True
    translation_enabled: bool = True
    db_path: str = field(default_factory=lambda: DEFAULT_DB_PATH)
    # Product path is always "ocr" (decision #21). "memory" is coerced away.
    capture_source: str = "ocr"
    online: bool = True
    fallback: bool = True
    share_whispers: bool = True
    strict_screen: bool = False
    guild_terms: dict[str, str] = field(default_factory=dict)
    ocr_region: dict = field(default_factory=dict)
    ocr_interval: float = 1.0
    ocr_script: str = "default"  # concrete script; the entry points resolve "auto"
    ocr_portal_token: str = ""
    ocr_on_token: Callable[[str], None] | None = None


def _sender_key(msg):
    return f"{msg.channel.value}\n{msg.author}\n{msg.server}"


class TranslationPipeline:
    """Orchestrates the full translation pipeline.

    Flow: file watcher -> line parser -> language detector -> cache lookup
    -> API translation -> output callback.
    """

    def __init__(
        self,
        config: PipelineConfig,
        on_message: Callable[[TranslatedMessage], None],
    ) -> None:
        self._config = config
        self.session = SessionChat()

        def deliver(msg, elapsed=None):
            self.session.record(msg, elapsed)
            on_message(msg)

        self._on_message = deliver

        self._cache = TranslationCache(db_path=config.db_path)
        self._cache.cleanup()  # remove expired entries on startup
        self._detector = ChatLanguageDetector(own_language=config.own_language)
        self._translator = TranslatorService(
            config.providers, config.translator_priority, online=config.online, fallback=config.fallback
        )
        self._watcher = ChatLogWatcher(config.chatlog_path, self._on_new_line)

        # Deduplication: track recent (author, text) to avoid double-delivery
        # when two sources deliver the same message, late. The screen source
        # reports a line once however long it stays on screen, so there the long
        # window only swallowed real repeats; it gets a short one.
        self._dedup = DeduplicationBuffer()
        self._dedup_screen = DeduplicationBuffer(ttl=SCREEN_REPEAT_WINDOW)

        # Streaming: monotonic message ID for progressive rendering
        # itertools.count is thread-safe in CPython (atomic C-level next())
        self._trace_seq = itertools.count(1)
        self._msg_id_counter = itertools.count(1)

        #: Channels already named as switched off, so the notice appears once
        #: rather than on every message.
        self._reported_off_channels: set = set()
        self._ocr_watcher = None
        self._started = False
        self._delivery: TranslationDelivery | None = None
        # Identifies the sources built last. A line from any other source is
        # from one that has been replaced; see `_from_current_source`.
        self._source_epoch = 0
        self._source_token: object | None = None
        self._build_source(config)

    # ── chat source ───────────────────────────────────────────────────────

    def _from_current_source(self, token: object, handler: Callable[..., None]) -> Callable[..., None]:
        """`handler`, taking calls only while `token` names the sources now in use.

        Stopping a source waits a few seconds for its thread and no longer: a
        screen read that is loading the recognition model takes longer than that.
        The thread left behind finishes its read and hands over what it found.
        Without this gate that line would arrive from a source that has already
        been replaced, next to the same line from the new one.
        """

        def guarded(*args: object, **kwargs: object) -> None:
            if token is self._source_token:
                handler(*args, **kwargs)

        return guarded

    @staticmethod
    def _ocr_settings(config: PipelineConfig):
        from app.ocr_capture import OcrRegion
        from app.ocr_reader import OcrSettings

        return OcrSettings(
            region=OcrRegion.from_dict(config.ocr_region),
            script=config.ocr_script,
            interval=max(0.25, float(config.ocr_interval or 1.0)),
            restore_token=config.ocr_portal_token,
            strict_screen=config.strict_screen,
        )

    def _build_source(self, config: PipelineConfig) -> None:
        """Create the live OCR chat source, including for legacy settings."""
        config.capture_source = "ocr"
        token = object()
        self._source_token = token
        try:
            from app.ocr_reader import OcrChatWatcher

            self._ocr_watcher = OcrChatWatcher(
                self._from_current_source(token, self._on_screen_line),
                self._ocr_settings(config),
                on_token=config.ocr_on_token,
                on_history=self._from_current_source(token, self._on_ocr_history),
                on_problem=self._from_current_source(token, self._on_ocr_problem),
            )
            logger.info("Screen capture (OCR) selected as the chat source")
        except ImportError as exc:
            logger.warning("OCR source unavailable (%s); falling back to the chat log file", exc)

    # Problems under which the screen source cannot deliver anything for as
    # long as they last. The other two it reports (a black picture, text that is
    # not chat) are about the area being wrong, and the file cannot put that right.
    _SCREEN_CANNOT_READ = frozenset({"ocr_no_region", "ocr_no_engine", "ocr_capture"})

    def _on_ocr_problem(self, problem: str) -> None:
        """Only legacy non-desktop callers opt into a log-file fallback."""
        if problem and self._config.strict_screen:
            self._source_epoch += 1
        if not self._started or self._config.strict_screen:
            return
        wanted = problem in self._SCREEN_CANNOT_READ
        if wanted == self._watcher.is_running:
            return
        if wanted:
            logger.warning("Screen capture cannot read (%s); the chat log file stands in until it can", problem)
            self._watcher.start()
        else:
            self._watcher.stop()

    @staticmethod
    def _channel_allowed(config: PipelineConfig, channel: Channel) -> bool:
        """Whether a message from `channel` is wanted.

        Reading the screen takes whatever the chat window shows: the player
        already chooses which channels are visible in the game's own chat
        settings, and a second, invisible filter here could only make a message
        they can see on screen silently fail to arrive. The toggles are for the
        chat log, which sees every channel whether it is shown or not.
        """
        return config.capture_source == "ocr" or channel in config.enabled_channels

    def _on_ocr_history(self, lines: list[str]) -> None:
        """Show the chat that was already on screen when reading began.

        The same thing `load_history` does for the log file: shown as it is, not
        translated, and only for channels that are switched on. They are also
        remembered by the duplicate filter, so a line that scrolls by again is not
        sent to the translator as if it were new.
        """
        for line in lines:
            msg = parse_line(line)
            if msg is None or not self._channel_allowed(self._config, msg.channel):
                continue
            self._dedup.is_duplicate((_sender_key(msg), msg.text))
            self._on_message(TranslatedMessage(original=msg, translation=None, msg_id=next(self._msg_id_counter)))

    def _stop_source(self, *, clear: bool = True) -> None:
        if self._ocr_watcher is not None:
            self._ocr_watcher.stop()
        if clear:
            self._ocr_watcher = None
            # Whatever a thread still winding down hands over is not wanted.
            self._source_token = None

    def _switch_source(self, config: PipelineConfig) -> None:
        """Settings changed the source: swap it without restarting the app.

        Everything that was delivering stops first, the log file included. The
        file may have been standing in for the source being replaced, and left
        running it delivers every message a second time, next to the new source.
        """
        self._stop_source()
        self._watcher.stop()
        self._build_source(config)
        if self._started:
            self._start_sources()

    def _start_source(self) -> bool:
        """Start whichever source exists. False means fall back to the file watcher."""
        if self._ocr_watcher is not None:
            self._ocr_watcher.start()  # problems are reported through .problem, never raised
            logger.info("Pipeline started (screen capture)")
            return True
        return False

    def set_terms(self, terms):
        self._config.guild_terms = dict(terms)

    @property
    def active_providers(self):
        return self._translator.active_ids

    def source_status(self) -> str:
        """What the overlay's connection indicator should say about the source.

        "attached" and "searching" are the ordinary answers, "offline" means there
        is no live source, and anything else is the NAME of a specific problem the
        overlay can explain. A named problem outranks "attached": that is the
        whole point of naming them.
        """
        source = self.chat_source
        if source is None:
            return "offline"
        problem = getattr(source, "problem", "")
        if problem:
            return problem
        return "attached" if source.is_attached else "searching"

    @property
    def chat_source(self):
        """The screen source for status display. May be None."""
        return self._ocr_watcher

    @property
    def translation_enabled(self) -> bool:
        return self._config.translation_enabled

    @translation_enabled.setter
    def translation_enabled(self, value: bool) -> None:
        was_enabled = self._config.translation_enabled
        self._config.translation_enabled = value
        if not value and was_enabled:
            self._translator.cancel()
            self._translator = TranslatorService.from_config(self._config)
        logger.info("Translation %s", "enabled" if value else "disabled")

    def update_config(self, config: PipelineConfig) -> None:
        """Hot-update pipeline settings without restart.

        Updates detector language, target language, enabled channels, etc.
        Called from the main thread when user saves settings.
        """
        old_own = self._config.own_language
        old_target = self._config.target_lang
        # Preserve the RUNTIME translation on/off state: the incoming config
        # carries translation_enabled_default, which would silently override a
        # user's live TL toggle (and desync the toggle button) on settings save.
        config.translation_enabled = self._config.translation_enabled
        config.capture_source = "ocr"  # decision #21: memory is not a product path
        new_translator = TranslatorService.from_config(config)
        self._translator.cancel()
        self._config = config
        self._translator = new_translator
        self._detector.own_language = config.own_language
        if self._ocr_watcher is not None:
            self._ocr_watcher.configure(self._ocr_settings(config))
        if old_own != config.own_language:
            logger.info("Own language changed: %s -> %s", old_own, config.own_language)
        if old_target != config.target_lang:
            logger.info("Target language changed: %s -> %s", old_target, config.target_lang)

    def load_history(self, max_lines: int = 50) -> list[TranslatedMessage]:
        """Read last N lines from the log and parse them (no translation)."""
        lines = self._watcher.read_tail(max_lines)
        messages = []
        for line in lines:
            msg = parse_line(line)
            if msg is None:
                continue
            if not self._channel_allowed(self._config, msg.channel):
                continue
            messages.append(TranslatedMessage(original=msg, translation=None))
        return messages

    def start(self) -> None:
        """Start the live source and its independent translation worker."""
        if self._delivery is None:
            self._delivery = TranslationDelivery()
        self._started = True
        self._start_sources()

    def _start_sources(self) -> None:
        """Run a single source, falling back to the file when needed."""
        if self._start_source() or self._config.strict_screen:
            return
        self._watcher.start()
        logger.info("Pipeline started (file watcher only)")

    def clear_cache(self) -> int:
        """Forget every cached translation, in SQLite and in memory.

        Exposed here because the pipeline owns the live cache. A caller that
        opens its own TranslationCache clears whichever database the DEFAULT
        path points at — not necessarily this one — and leaves this instance's
        in-memory LRU serving the very messages the user asked to be forgotten.
        """
        return self._cache.clear()

    def stop(self) -> None:
        """Stop the pipeline."""
        self._started = False
        self._translator.cancel()
        self._stop_source(clear=False)
        self._watcher.stop()  # safe even if not started
        if self._delivery is None:
            self._cache.close()
        else:
            self._delivery.stop(self._cache.close)
        logger.info("Pipeline stopped")

    def _on_screen_line(self, line: str, **kwargs: object) -> None:
        """A line read off the screen, judged for repeats by the short window."""
        self._on_new_line(line, from_screen=True, **kwargs)

    def _on_new_line(
        self,
        line: str,
        *,
        from_screen: bool = False,
        screen_clock: str | None = None,
        **_kwargs: object,
    ) -> None:
        """Process a new line from the chat log or the screen.

        Screen messages use their own repeat window.
        """
        # Read client first. Updates cancel the old client before publishing
        # new settings and publish the replacement client last.
        translator = self._translator
        cfg = self._config
        token = self._source_token
        epoch = self._source_epoch
        logger.debug("New line (%d chars)", len(line))
        msg = parse_line(line)
        if msg is None:
            logger.debug("Unparsed line")
            return

        # Deduplicate: two sources may deliver the same message, late
        self.session.count("read")
        recent = self._dedup_screen if from_screen else self._dedup
        text_key = f"{screen_clock}\n{msg.text}" if from_screen and screen_clock else msg.text
        identity = _sender_key(msg)
        if recent.is_duplicate((identity, text_key)):
            self.session.count("duplicate")
            logger.debug("Duplicate message")
            return
        if from_screen:
            # Also kept for the long window: the chat log file must not deliver
            # the same line again while it stands in for the screen.
            self._dedup.is_duplicate((identity, msg.text))

        # Filter by channel
        if not self._channel_allowed(cfg, msg.channel):
            self.session.count("skipped")
            # Once per channel, at a level the user will actually see. A tester
            # joined a channel, typed in it, and got nothing — the reason was
            # here, at DEBUG, behind a console that is off by default. The
            # channel name carries no message text, so this is safe to log.
            if msg.channel not in self._reported_off_channels:
                self._reported_off_channels.add(msg.channel)
                logger.warning(
                    "Channel %s is switched off in Settings -> Channels, so its messages are not translated",
                    msg.channel.value,
                )
            return

        logger.debug("Parsed channel %s", msg.channel.value)
        if from_screen and debug_log.is_enabled():
            debug_log.record(next(self._trace_seq), "OCR", msg.channel.value, "", f"{len(msg.text)} chars")

        # NPC filter: NPC names contain spaces (e.g. "High King Anduin"),
        # player names never do. Only applies to Say/Yell channels.
        if msg.channel in (Channel.SAY, Channel.YELL) and " " in msg.author:
            self.session.count("skipped")
            logger.debug("NPC message filtered")
            return

        # Own messages — show in overlay but skip translation when configured
        own_char = cfg.own_character
        if cfg.skip_own_messages and own_char and msg.author == own_char:
            self.session.count("skipped")
            logger.debug("Skip own message")
            self._on_message(TranslatedMessage(original=msg, translation=None))
            return

        # Translation disabled — still emit message without translation
        if not cfg.translation_enabled or (not cfg.share_whispers and msg.is_whisper):
            self.session.count("skipped")
            self._on_message(TranslatedMessage(original=msg, translation=None))
            return

        # Clean and validate text
        cleaned_text = clean_message_text(msg.text)
        if not cleaned_text.strip():
            return

        started = time.monotonic()
        stream = run_translation(
            msg,
            cleaned_text,
            config=cfg,
            detector=self._detector,
            cache=self._cache,
            translator=translator,
            msg_id=next(self._msg_id_counter),
        )
        first = next(stream)
        if first.translation is None and (not first.msg_id or not cfg.online):
            self.session.count("skipped")
        self._on_message(first)
        if not cfg.online or not first.msg_id or first.translation is not None:
            return
        delivery = self._delivery
        if delivery is None:
            for message in stream:
                self._on_message(message)
            return

        def current() -> bool:
            return (
                self._started
                and (not from_screen or (token is self._source_token and epoch == self._source_epoch))
                and translator is self._translator
                and cfg is self._config
                and self._config.translation_enabled
                and self._config.target_lang == cfg.target_lang
            )

        def finish() -> None:
            if not current():
                return
            for message in stream:
                if current():
                    self._on_message(message, time.monotonic() - started)

        if delivery.submit(finish) is False:
            self.session.count("full")
