"""The OCR chat source: reads the chat area off the screen.

It hands chat-log format lines to the same parser and translation pipeline
used for the optional file fallback.

One pass of the loop:

    grab region -> skip if the pixels have not changed -> recognise text
    -> group into lines -> join wrapped lines -> keep only what is new
    -> `on_new_line(line)`

Two things keep it cheap. Recognition only runs when the region's pixels
actually changed, so an idle chat costs one tiny comparison per second. And the
wait after each pass grows with how long recognition took, so a slow machine
backs off instead of saturating a core the game wants.
"""

from __future__ import annotations

import contextlib
import logging
import sys
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

from app.ocr_capture import Capture, CaptureUnavailable, OcrRegion, create_capture
from app.ocr_engine import OcrEngine, create_engine, prepare
from app.ocr_parse import ChatDiffer, Entry, boxes_to_lines, frame_from_lines

logger = logging.getLogger(__name__)

# How different two frames must be before recognition runs again, on a 0-255
# scale. Two tests, because a global average cannot see a small change in a big
# area: one short line of text in an otherwise quiet chat moves the average by a
# fraction of a level but changes the blocks it sits in by tens. A block that
# moves by `_BLOCK_THRESHOLD` counts; so does the whole picture drifting by
# `_MEAN_THRESHOLD` (a moving game world behind a translucent chat).
_BLOCK_THRESHOLD = 10.0
_MEAN_THRESHOLD = 0.6
# Recognition also runs at least this often whatever the comparison says. The
# comparison only exists to save work; it must never be the reason a message is
# not delivered, so anything it cannot see is caught within this many seconds.
_MAX_SECONDS_WITHOUT_READING = 4.0
# Blocks the region is divided into for the comparison.
_GRID_COLUMNS = 64
_GRID_ROWS = 24
# Consecutive all-black frames before saying so. A game in exclusive fullscreen
# is invisible to a screen grab, and silence would look like "no chat".
_BLACK_FRAMES_BEFORE_WARNING = 5

#: How long to wait before trying again to start a capture or an engine.
_RETRY_SECONDS = 5.0

#: Recognition passes in a row that read several lines and found no chat message
#: among them before saying so. A user who pointed the box at the wrong thing, or
#: whose chat does not show a channel or a speaker, would otherwise see nothing
#: happen and have no way to tell why.
_BLIND_PASSES_BEFORE_WARNING = 3
_BLIND_MIN_LINES = 3


@dataclass
class ReadReport:
    """What one read of the chat area produced, for showing the user."""

    lines: list[str]
    entries: list[Entry]


@dataclass
class OcrSettings:
    region: OcrRegion | None = None
    script: str = "default"
    interval: float = 1.0
    engine: str = "auto"
    restore_token: str = ""
    strict_screen: bool = False


def _pause_after_read(interval: float, took: float) -> float:
    """How long to wait after a read that took `took` seconds.

    The interval is a promise to the player — "check the screen every N
    seconds" — about when the next read STARTS. Waiting a further `interval`
    after a read that already took most of one made the period twice what the
    setting says, and doubling the read's own length made it three times.

    The read still never fills its whole period: a slow machine keeps a pause of
    at least half the read, so recognising takes up to two thirds of the time
    and the core gets the rest.
    """
    return max(0.05, interval - took, took * 0.5)


def _signature(frame: np.ndarray) -> np.ndarray:
    """The region as a coarse grid of average brightness.

    Each cell is the AVERAGE of the pixels it covers, not a sample of one of them:
    text is thin, and a grid that picks single pixels walks straight past it.
    """
    grey = frame.astype(np.float32).mean(axis=2)
    height, width = grey.shape
    rows = max(1, min(_GRID_ROWS, height))
    columns = max(1, min(_GRID_COLUMNS, width))
    # Distribute the remainder across cells. The newest line often sits
    # against the bottom edge, where trimming to a multiple lost it entirely.
    y = np.arange(rows + 1) * height // rows
    x = np.arange(columns + 1) * width // columns
    strips = np.add.reduceat(grey, y[:-1], axis=0)
    sums = np.add.reduceat(strips, x[:-1], axis=1)
    return sums / np.outer(np.diff(y), np.diff(x)).astype(np.float32)


def _changed(a: np.ndarray, b: np.ndarray) -> bool:
    if a.shape != b.shape:
        return True
    difference = np.abs(a - b)
    return bool(difference.max() > _BLOCK_THRESHOLD or difference.mean() > _MEAN_THRESHOLD)


class OcrChatWatcher:
    """Pipeline source that reads chat from the screen."""

    def __init__(
        self,
        on_new_line: Callable[..., None],
        settings: OcrSettings | None = None,
        on_token: Callable[[str], None] | None = None,
        on_history: Callable[[list[str]], None] | None = None,
        on_problem: Callable[[str], None] | None = None,
    ) -> None:
        self._on_new_line = on_new_line
        self._settings = settings or OcrSettings()
        self._on_token = on_token
        # Called once, with the chat lines that were already on screen when reading
        # began, so the overlay can show what the user can see instead of looking
        # empty until somebody speaks. They are not translated.
        self._on_history = on_history
        # Called from the reading thread with the name of the current problem each
        # time it changes, "" once none is left. The pipeline uses it to let the
        # chat log file stand in while the screen source cannot read at all.
        self._on_problem = on_problem
        self._stop = threading.Event()
        self._wake = threading.Event()
        self._thread: threading.Thread | None = None

        self._problem = ""
        self._attached = False
        self._last_lines: list[str] = []

    # ── source interface ─────────────────────────

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, name="ocr-reader", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        self._wake.set()
        if self._thread is not None:
            self._thread.join(timeout=5)
            self._thread = None

    @property
    def is_attached(self) -> bool:
        return self._attached

    @property
    def problem(self) -> str:
        """Name of what is wrong, or "". Doubles as the overlay's status key."""
        return self._problem

    @property
    def player_name(self) -> str:
        # The screen does not say whose character this is. Skip-own-messages
        # falls back to the configured character name instead.
        return ""

    # ── extras for the settings UI ───────────────────────────────────────────

    @property
    def last_lines(self) -> list[str]:
        """What the last pass read, for the "test" preview."""
        return list(self._last_lines)

    def configure(self, settings: OcrSettings) -> None:
        """Swap settings live; the loop picks them up on its next pass."""
        self._settings = settings
        self._wake.set()

    # ── loop ─────────────────────────────────────────────────────────────────

    def _set_problem(self, name: str) -> None:
        if name != self._problem:
            self._problem = name
            logger.warning("OCR source: %s", name)
            self._report_problem()

    def _clear_problem(self, name: str) -> None:
        """Clear `name` if it is the current problem. Each problem is lifted by its
        own cure, so one condition recovering cannot hide another that is still true.
        """
        if self._problem == name:
            self._problem = ""
            self._report_problem()

    def _report_problem(self) -> None:
        """Tell the owner what is wrong now, unless this reader is on its way out.

        A reader that has been stopped or replaced must not reach out: the
        pipeline it reported to may already be running another source.
        """
        if self._on_problem is None or self._stop.is_set():
            return
        try:
            self._on_problem(self._problem)
        except Exception:  # noqa: BLE001
            logger.exception("reporting an OCR problem failed")

    def _send_history(self, differ: ChatDiffer) -> None:
        if self._on_history is None:
            return
        lines = [line for message in differ.baseline() if (line := message.to_log_line())]
        if not lines:
            return
        try:
            self._on_history(lines)
        except Exception:  # noqa: BLE001
            logger.exception("showing the chat already on screen failed")

    def _run(self) -> None:
        capture: Capture | None = None
        engine: OcrEngine | None = None
        differ = ChatDiffer()
        last_sig: np.ndarray | None = None
        black_run = 0
        blind_passes = 0
        history_sent = False
        first_read_logged = False
        last_read = 0.0
        region_seen: OcrRegion | None = None

        def pause(seconds: float) -> None:
            self._wake.wait(seconds)
            self._wake.clear()

        try:
            while not self._stop.is_set():
                settings = self._settings
                region = settings.region

                if region is None:
                    self._attached = False
                    self._set_problem("ocr_no_region")
                    pause(0.5)
                    continue

                self._clear_problem("ocr_no_region")

                # A different region means a different chat window: the old
                # frame is no longer the baseline for the new one.
                if region != region_seen:
                    region_seen = region
                    differ.reset()
                    last_sig = None
                    blind_passes = 0

                if capture is None:
                    try:
                        capture = create_capture(settings.restore_token, self._on_token)
                        capture.start()
                        self._clear_problem("ocr_capture")
                    except Exception as exc:  # noqa: BLE001 - a lost display must not kill the thread
                        # Not only CaptureUnavailable: the Wayland portal raises
                        # GLib.Error from inside start(), and letting one of
                        # those out ended the thread, and the source with it.
                        logger.warning("OCR capture unavailable (%s: %s)", type(exc).__name__, exc)
                        logger.debug("capture start failed", exc_info=True)
                        self._attached = False
                        self._set_problem("ocr_capture")
                        capture = None
                        pause(_RETRY_SECONDS)
                        continue

                if engine is None or getattr(engine, "script", None) != settings.script:
                    try:
                        engine = create_engine(settings.script, settings.engine)
                        self._clear_problem("ocr_no_engine")
                    except Exception as exc:  # noqa: BLE001 - see the capture above
                        # A model that fails to load raises its runtime's own error.
                        logger.warning("OCR engine unavailable (%s: %s)", type(exc).__name__, exc)
                        logger.debug("engine start failed", exc_info=True)
                        self._attached = False
                        self._set_problem("ocr_no_engine")
                        engine = None
                        pause(_RETRY_SECONDS)
                        continue
                    differ.reset()
                    last_sig = None

                started = time.monotonic()
                try:
                    if settings.strict_screen and sys.platform == "win32":
                        frame = capture.grab(region, guarded=True)
                    else:
                        frame = capture.grab(region)
                    self._clear_problem("ocr_paused")
                except PermissionError:
                    self._attached = False
                    self._set_problem("ocr_paused")
                    self._last_lines = []
                    last_sig = None
                    pause(settings.interval)
                    continue
                except Exception:  # noqa: BLE001 - a lost display must not kill the thread
                    self._set_problem("ocr_capture")
                    logger.exception("OCR capture failed; will retry")
                    frame = None
                    with contextlib.suppress(Exception):
                        capture.stop()
                    capture = None

                if frame is None or frame.size == 0:
                    self._attached = False  # still waiting for the first frame
                    pause(settings.interval)
                    continue

                self._attached = True
                self._clear_problem("ocr_capture")
                sig = _signature(frame)

                if float(sig.max()) < 3.0:
                    black_run += 1
                    if black_run >= _BLACK_FRAMES_BEFORE_WARNING:
                        self._set_problem("ocr_black")
                    pause(settings.interval)
                    continue
                black_run = 0
                self._clear_problem("ocr_black")

                unchanged = last_sig is not None and not _changed(sig, last_sig)
                overdue = time.monotonic() - last_read >= _MAX_SECONDS_WITHOUT_READING
                if unchanged and not overdue:
                    pause(settings.interval)
                    continue
                last_sig = sig
                last_read = time.monotonic()

                try:
                    boxes = engine.recognise(prepare(frame))
                except Exception:  # noqa: BLE001
                    logger.exception("OCR recognition failed on this frame")
                    pause(settings.interval)
                    continue

                if settings is not self._settings or self._stop.is_set():
                    last_sig = None
                    continue
                lines = boxes_to_lines(boxes)
                self._last_lines = lines
                entries = frame_from_lines(lines, join_wrapped=not settings.strict_screen)
                if not first_read_logged:
                    # Counts only: the console is where a report gets pasted from,
                    # and the chat itself stays out of it (see debug_log).
                    first_read_logged = True
                    logger.info(
                        "OCR source: first read, %d lines, %d recognised as chat",
                        len(lines),
                        sum(1 for e in entries if e.msg is not None),
                    )

                # Several lines of text and none of them chat: say so, rather than
                # leaving a working reader that never produces anything.
                if any(e.msg is not None for e in entries):
                    blind_passes = 0
                    self._clear_problem("ocr_unrecognised")
                elif len(lines) >= _BLIND_MIN_LINES:
                    blind_passes += 1
                    if blind_passes >= _BLIND_PASSES_BEFORE_WARNING:
                        self._set_problem("ocr_unrecognised")

                was_primed = differ.primed
                new_messages = differ.update(entries)
                if not was_primed and not history_sent:
                    history_sent = True
                    self._send_history(differ)
                if new_messages:
                    logger.debug("OCR source: %d new message(s) from the screen", len(new_messages))
                for message in new_messages:
                    log_line = message.to_log_line()
                    if log_line:
                        try:
                            self._on_new_line(log_line, screen_clock=message.clock)
                        except Exception:  # noqa: BLE001
                            logger.exception("pipeline rejected an OCR line")

                took = time.monotonic() - started
                pause(_pause_after_read(settings.interval, took))
        finally:
            if capture is not None:
                try:
                    capture.stop()
                except Exception:  # noqa: BLE001
                    logger.debug("capture stop failed", exc_info=True)
            self._attached = False


def read_region_once(
    settings: OcrSettings,
    wait_for_frame: float = 6.0,
    on_token: Callable[[str], None] | None = None,
) -> list[str]:
    """The text lines one read of the region produced."""
    return read_region_report(settings, wait_for_frame, on_token).lines


def read_region_report(
    settings: OcrSettings,
    wait_for_frame: float = 6.0,
    on_token: Callable[[str], None] | None = None,
) -> ReadReport:
    """One read of the configured region, for the "test this area" button.

    Raises CaptureUnavailable / OcrUnavailable with a message fit to show.
    """
    if settings.region is None:
        raise CaptureUnavailable("no area selected")
    capture = create_capture(settings.restore_token, on_token)
    capture.start()
    try:
        deadline = time.monotonic() + wait_for_frame
        frame = capture.grab(settings.region)
        while frame is None and time.monotonic() < deadline:
            time.sleep(0.2)
            frame = capture.grab(settings.region)
        if frame is None:
            raise CaptureUnavailable("no picture arrived from the screen")
        engine = create_engine(settings.script, settings.engine)
        lines = boxes_to_lines(engine.recognise(prepare(frame)))
        return ReadReport(lines=lines, entries=frame_from_lines(lines))
    finally:
        capture.stop()


__all__ = ["OcrChatWatcher", "OcrSettings", "ReadReport", "read_region_once", "read_region_report"]
