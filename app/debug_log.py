"""Opt-in capture diagnostics. OCR passes channel and length only.

The legacy raw recorder accepts full messages. Never attach raw OCR input to it.
"""

from __future__ import annotations

import logging
import pathlib
import sys
import time

logger = logging.getLogger(__name__)

FILENAME = "babelchat_raw.log"

_HEADER = (
    "# BabelChat capture trace. OCR rows include channel and length only.\n"
    "# Legacy RAW rows can include whispers and guild chat.\n"
    "# Turn it off in Settings when you are done, and delete this file.\n"
)

_enabled = False
_path: pathlib.Path | None = None


def default_path() -> pathlib.Path:
    """Home directory when frozen, in the working directory otherwise."""
    if getattr(sys, "frozen", False):
        return pathlib.Path.home() / FILENAME
    return pathlib.Path(FILENAME)


def configure(enabled: bool, path: str | pathlib.Path | None = None) -> None:
    """Turn the trace on or off. Off is the default and needs no call.

    Turning it on truncates the file and writes a header explaining what is in
    it. Turning it off leaves the file alone — the user may still want to read
    it — but nothing further is appended.
    """
    global _enabled, _path
    # Turning OFF first, and turning ON only after the file is ready: `record`
    # runs on the reader thread while this runs on the UI thread, and a line
    # appended between "enabled" and "header written" would be truncated away.
    _enabled = False
    target = pathlib.Path(path) if path else default_path()
    _path = target
    if not enabled:
        return
    try:
        target.write_text(_HEADER, encoding="utf-8")
    except OSError as e:
        logger.warning("Could not start the capture trace at %s: %s", target, e)
        return
    _enabled = True
    logger.info("Capture trace enabled: %s", target)


def is_enabled() -> bool:
    return _enabled


def record(seq: int, kind: str, event: str, author: str, text: str) -> None:
    """Append one captured line. A no-op unless the trace was switched on."""
    if not _enabled or _path is None:
        return
    t = time.localtime()
    stamp = f"{t.tm_mon}/{t.tm_mday} {t.tm_hour:02d}:{t.tm_min:02d}:{t.tm_sec:02d}"
    try:
        with open(_path, "a", encoding="utf-8") as handle:
            handle.write(f"[{stamp}] #{seq} [{kind}] {event}|{author}|{text}\n")
    except OSError:
        # A trace that cannot be written is not a reason to lose the message.
        pass
