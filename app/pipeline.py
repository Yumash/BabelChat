"""Translation pipeline: watcher -> parser -> filters -> translation stage -> output."""

from __future__ import annotations

import itertools
import logging
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from lingua import Language

from app.cache import DEFAULT_DB_PATH, TranslationCache
from app.dedup import SCREEN_REPEAT_WINDOW, DeduplicationBuffer
from app.detector import ChatLanguageDetector
from app.parser import Channel, parse_line
from app.text_utils import clean_message_text
from app.translation_stage import TranslatedMessage, run_translation
from app.translator import TranslatorService
from app.watcher import ChatLogWatcher

# Memory reader is optional — requires pymem and admin privileges
try:
    from app.memory_reader import MemoryChatWatcher

    HAS_MEMORY_READER = True
except ImportError:
    HAS_MEMORY_READER = False

logger = logging.getLogger(__name__)

# Max characters to show in log preview messages
_LOG_PREVIEW = 60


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
    use_memory_reader: bool = True  # Reads addon buffer from WoW process memory
    # Which source feeds the pipeline: "memory" (addon buffer, read out of the
    # game process) or "ocr" (the chat area, read off the screen).
    capture_source: str = "memory"
    ocr_region: dict = field(default_factory=dict)
    ocr_interval: float = 1.0
    ocr_script: str = "default"  # concrete script; the entry points resolve "auto"
    ocr_portal_token: str = ""
    ocr_on_token: Callable[[str], None] | None = None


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
        self._on_message = on_message

        self._cache = TranslationCache(db_path=config.db_path)
        self._cache.cleanup()  # remove expired entries on startup
        self._detector = ChatLanguageDetector(own_language=config.own_language)
        self._translator = TranslatorService(
            providers=config.providers,
            priority=config.translator_priority,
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
        self._msg_id_counter = itertools.count(1)

        # Memory reader (optional, real-time delivery)
        #: Channels already named as switched off, so the notice appears once
        #: rather than on every message.
        self._reported_off_channels: set = set()
        self._memory_watcher = None
        self._ocr_watcher = None
        self._started = False
        # Identifies the sources built last. A line from any other source is
        # from one that has been replaced; see `_from_current_source`.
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
        )

    def _build_source(self, config: PipelineConfig) -> None:
        """Create the one live chat source the config asks for.

        Exactly one of the two exists at a time. Running both would deliver every
        message twice, and the screen source in particular must be a choice, not
        something that quietly runs alongside reading the game.
        """
        token = object()
        self._source_token = token
        on_new_line = self._from_current_source(token, self._on_new_line)
        if config.capture_source == "ocr":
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
            return
        if config.use_memory_reader and HAS_MEMORY_READER:
            self._memory_watcher = MemoryChatWatcher(on_new_line)
            logger.info("Memory reader available, will try real-time mode")

    # Problems under which the screen source cannot deliver anything for as
    # long as they last. The other two it reports (a black picture, text that is
    # not chat) are about the area being wrong, and the file cannot put that right.
    _SCREEN_CANNOT_READ = frozenset({"ocr_no_region", "ocr_no_engine", "ocr_capture"})

    def _on_ocr_problem(self, problem: str) -> None:
        """The screen source said what is wrong with it. Called from its thread.

        While it cannot read at all, the chat log file stands in, so the chat
        does not go quiet for as long as the problem lasts: a player who has
        not chosen the chat area yet, or whose first read needs a model that
        has not downloaded, still sees messages. The source keeps reporting
        its problem the whole time. The moment it can read again the file is
        stopped, because two sources delivering is every message twice.
        """
        if not self._started:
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
        memory and log sources, which see every channel whether it is shown or not.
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
            self._dedup.is_duplicate((msg.author, msg.text))
            self._on_message(TranslatedMessage(original=msg, translation=None, msg_id=next(self._msg_id_counter)))

    def _stop_source(self, *, clear: bool = True) -> None:
        for watcher in (self._memory_watcher, self._ocr_watcher):
            if watcher is not None:
                watcher.stop()
        if clear:
            self._memory_watcher = None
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
        if self._memory_watcher is not None:
            try:
                self._memory_watcher.start()
                logger.info("Pipeline started (memory reader only)")
                return True
            except (RuntimeError, OSError) as e:
                logger.warning("Memory reader failed to start: %s", e)
        return False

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
        """The live source (screen or memory), for status display. May be None."""
        return self._ocr_watcher or self._memory_watcher

    @property
    def translation_enabled(self) -> bool:
        return self._config.translation_enabled

    @translation_enabled.setter
    def translation_enabled(self, value: bool) -> None:
        self._config.translation_enabled = value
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
        old_source = self._config.capture_source
        self._config = config
        self._detector.own_language = config.own_language
        if config.capture_source != old_source:
            self._switch_source(config)
        elif self._ocr_watcher is not None:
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
        """Start watching the chat log and translating.

        Tries memory reader first for real-time delivery.
        File watcher only starts as fallback when memory reader is unavailable.
        Running both causes duplicate messages (WoW buffers chatlog writes
        for minutes, then flushes a huge batch that bypasses dedup TTL).
        """
        self._started = True
        self._start_sources()

    def _start_sources(self) -> None:
        """Run the live source, or the log file when there is none that runs.

        The same rule at start-up and after a change of source: a live source
        (screen or memory) first, and the file watcher only as the fallback when
        none is available or none can start. Running both causes duplicate
        messages (WoW buffers chatlog writes for minutes, then flushes a huge
        batch that bypasses dedup TTL).
        """
        if self._start_source():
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
        self._stop_source(clear=False)
        self._watcher.stop()  # safe even if not started
        self._cache.close()
        logger.info("Pipeline stopped")

    def _on_screen_line(self, line: str, **kwargs: object) -> None:
        """A line read off the screen, judged for repeats by the short window."""
        self._on_new_line(line, from_screen=True, **kwargs)

    def _on_new_line(
        self,
        line: str,
        *,
        dict_translated: bool = False,
        from_screen: bool = False,
        **_kwargs: object,
    ) -> None:
        """Process a new line from the chat log, the memory reader or the screen.

        `dict_translated` means the addon's dictionary already translated this
        message inline in chat; `from_screen` picks the short repeat window.
        """
        # Length, not content: this runs before parsing and therefore before
        # the channel filter, so quoting the line here would put a whisper in
        # the log of a user who had unticked Whispers. The opt-in capture
        # trace is where the full text belongs.
        logger.debug("New line (%d chars)", len(line))
        msg = parse_line(line)
        if msg is None:
            logger.debug("Parse returned None for: %s", line[:150])
            return

        # Snapshot config for consistent reads within this method.
        # Reference assignment is atomic under CPython's GIL, so this is safe
        # even when update_config() replaces self._config from another thread.
        cfg = self._config

        # Deduplicate: two sources may deliver the same message, late
        recent = self._dedup_screen if from_screen else self._dedup
        if recent.is_duplicate((msg.author, msg.text)):
            logger.debug("Duplicate message from %s, skipping", msg.author)
            return
        if from_screen:
            # Also kept for the long window: the chat log file must not deliver
            # the same line again while it stands in for the screen.
            self._dedup.is_duplicate((msg.author, msg.text))

        # Filter by channel
        if not self._channel_allowed(cfg, msg.channel):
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

        # Only now, past the channel filter, and at DEBUG. This line carries the
        # author and the message text, and it used to run BEFORE the filter at
        # INFO — the default level — so a user who had unticked Whispers still
        # got other people's whispers written to their log file.
        logger.debug(
            "Parsed: [%s] %s: %s (dict=%s)",
            msg.channel.value,
            msg.author,
            msg.text[:_LOG_PREVIEW],
            dict_translated,
        )

        # NPC filter: NPC names contain spaces (e.g. "High King Anduin"),
        # player names never do. Only applies to Say/Yell channels.
        if msg.channel in (Channel.SAY, Channel.YELL) and " " in msg.author:
            logger.debug("NPC message filtered: %s", msg.author[:40])
            return

        # Own messages — show in overlay but skip translation when configured
        own_char = cfg.own_character
        if not own_char and self._memory_watcher:
            own_char = self._memory_watcher.player_name
        if cfg.skip_own_messages and own_char and msg.author == own_char:
            logger.debug("Skip own message (no translate): %s", msg.text[:_LOG_PREVIEW])
            self._on_message(TranslatedMessage(original=msg, translation=None))
            return

        # Translation disabled — still emit message without translation
        if not cfg.translation_enabled:
            self._on_message(TranslatedMessage(original=msg, translation=None))
            return

        # The addon's own dictionary gloss is not a translation: the line goes
        # to the translator like any other.
        if dict_translated:
            logger.debug("Dict message ignored, translating instead: %s", msg.text[:_LOG_PREVIEW])

        # Clean and validate text
        cleaned_text = clean_message_text(msg.text)
        if not cleaned_text.strip():
            return

        # --- STREAMING: emit original immediately, then update with translation ---
        for message in run_translation(
            msg,
            cleaned_text,
            config=cfg,
            detector=self._detector,
            cache=self._cache,
            translator=self._translator,
            msg_id=next(self._msg_id_counter),
        ):
            self._on_message(message)
