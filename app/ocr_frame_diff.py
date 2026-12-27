"""Track new chat entries across overlapping OCR frames."""

from __future__ import annotations

import re
from collections import Counter, deque
from difflib import SequenceMatcher
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.ocr_parse import Entry, ScreenMessage

# Meaningful edits that look like OCR noise to a character matcher.
_COMMAND_TOKEN = re.compile(
    r"\b(?:[pg]\d+|\d+(?:ms|s|сек|с)?|no|not|never|don['’]?t|left|right|не|нет|влево|вправо|налево|направо)\b",
    re.I,
)


def _similar(a: str, b: str, threshold: float) -> bool:
    if a == b:
        return True
    if not a or not b:
        return False
    # Cheap length gate before the quadratic comparison.
    if min(len(a), len(b)) / max(len(a), len(b)) < threshold:
        return False
    return SequenceMatcher(None, a, b).ratio() >= threshold


def _same_entry(a: Entry, b: Entry, threshold: float) -> bool:
    if a.stamp and b.stamp and a.stamp != b.stamp:
        return False
    # Missing badges are common. Only explicit channels distinguish a
    # private line from a public one with the same author and text.
    if (
        a.msg
        and b.msg
        and a.msg.token != b.msg.token
        and "CHANNEL:0:OCR" not in (a.msg.token, b.msg.token)
        and (a.msg.token.startswith("WHISPER") or b.msg.token.startswith("WHISPER"))
    ):
        return False
    # Compare payloads only: clocks and player badges are OCR metadata.
    if (
        a.msg
        and b.msg
        and a.msg.text != b.msg.text
        and _COMMAND_TOKEN.findall(a.msg.text.casefold()) != _COMMAND_TOKEN.findall(b.msg.text.casefold())
    ):
        return False
    # A stable clock and player let us tolerate a few more OCR mistakes.
    if (
        a.stamp
        and a.stamp == b.stamp
        and a.compact
        and b.compact
        and a.msg
        and b.msg
        and a.msg.author.split("-", 1)[0].casefold() == b.msg.author.split("-", 1)[0].casefold()
    ):
        threshold = min(threshold, 0.78)
    return _similar(a.key, b.key, threshold)


def _occurrence_key(entry: Entry) -> str:
    if entry.msg and entry.msg.token.startswith("WHISPER"):
        return f"{entry.msg.token}:{entry.key}"
    return entry.key


class ChatDiffer:
    """Reports only the messages that appeared since the previous frame.

    Each capture shows the whole chat window again, scrolled by however many
    lines arrived. Which end the new lines enter from depends on the chat: the
    game's default is the bottom, with everything above shifting up, but a chat
    can be set to insert at the top and push the rest down. The differ does not
    ask which; it tries both alignments and locks on the one that finds the
    overlap, so a chat in either order works without a setting.

    Comparison is fuzzy because the same line is rarely read identically twice.
    """

    #: Frames in a row that match neither order before the direction is forgotten.
    _FORGET_AFTER = 3

    def __init__(self, match_threshold: float = 0.82, memory: int = 300) -> None:
        self._threshold = match_threshold
        self._prev: list[Entry] = []
        self._seen: deque[Entry] = deque(maxlen=memory)
        self._recent_counts: deque[Counter[str]] = deque(maxlen=8)
        self._primed = False
        self._direction: str | None = None  # "bottom" | "top" once known
        self._misses = 0

    @property
    def primed(self) -> bool:
        """True once the first frame has been taken as the baseline."""
        return self._primed

    @property
    def direction(self) -> str | None:
        """Where new lines enter the chat, once it has been seen: "bottom" or "top"."""
        return self._direction

    def reset(self) -> None:
        self._prev = []
        self._seen.clear()
        self._recent_counts.clear()
        self._primed = False
        self._direction = None
        self._misses = 0

    def baseline(self) -> list[ScreenMessage]:
        """The messages that were already on screen when the first frame was taken.

        They are not reported as new (translating the scrollback the user had
        before starting would be noise), but the caller may want to show them.
        """
        return [e.msg for e in self._prev if e.msg is not None] if self._primed else []

    def update(self, frame: list[Entry]) -> list[ScreenMessage]:
        # Keep a previously recognised whisper private when OCR loses its
        # badge. Restore the original identity before alignment and counting,
        # so a later explicit party message is still a separate row.
        private = [old for old in reversed(self._seen) if old.msg and old.msg.token.startswith("WHISPER")]
        if private:
            frame = [
                next((old for old in private if _same_entry(entry, old, self._threshold)), entry)
                if entry.msg and entry.msg.token == "CHANNEL:0:OCR"
                else entry
                for entry in frame
            ]
        counts = Counter(_occurrence_key(entry) for entry in frame if entry.compact and entry.msg is not None)
        if not self._primed:
            self._prime(frame)
            self._recent_counts.append(counts)
            return []
        if not frame:
            return []

        fresh = self._new_entries(frame)
        self._prev = frame
        out: list[ScreenMessage] = []
        released: Counter[str] = Counter()
        for entry in fresh:
            if any(entry is old for old in private):
                continue  # restored metadata is never a new message
            # Alignment can place an intermittently missing old row in the
            # newly exposed tail. A timestamped identity still belongs to it.
            if entry.stamp and any(old.stamp == entry.stamp and _same_entry(entry, old, 0.9) for old in self._seen):
                continue
            if entry.compact and not entry.stamp:
                # With no timestamp a new copy needs positional evidence:
                # more occurrences on screen than during recent reads.
                key = _occurrence_key(entry)
                previous = max((old[key] for old in self._recent_counts), default=0)
                if counts[key] <= previous + released[key]:
                    continue
                released[key] += 1
            self._seen.append(entry)
            if entry.msg is not None:
                out.append(entry.msg)
        self._recent_counts.append(counts)
        return out

    # internals -------------------------------------------------------------

    def _prime(self, frame: list[Entry]) -> None:
        self._prev = frame
        self._seen.extend(frame)
        self._primed = True

    def _was_seen(self, entry: Entry) -> bool:
        return any(_same_entry(entry, old, 0.9) for old in self._seen)

    def _new_entries(self, frame: list[Entry]) -> list[Entry]:
        """The entries of `frame` that are new, oldest first."""
        counts: dict[str, int] = {}
        for direction in (self._direction,) if self._direction else ("bottom", "top"):
            found = self._new_count(frame, direction)
            if found is not None:
                counts[direction] = found

        if counts:
            self._misses = 0
            direction = self._choose(counts)
            # Lock only on evidence: this order explains new lines and the other
            # either found no overlap at all or found nothing new.
            others = [c for d, c in counts.items() if d != direction]
            if self._direction is None and counts[direction] > 0 and all(c == 0 for c in others):
                self._direction = direction
            return self._take(frame, direction, counts[direction])

        # Neither order lines up with the last frame: a burst longer than the
        # window, a cleared chat, or a misread frame. Filter what was already
        # delivered, so a bad read cannot replay old lines.
        self._misses += 1
        if self._misses >= self._FORGET_AFTER:
            self._direction = None
        fresh = [e for e in frame if not self._was_seen(e)]
        return fresh[::-1] if self._direction == "top" else fresh

    @staticmethod
    def _choose(counts: dict[str, int]) -> str:
        if len(counts) == 1:
            return next(iter(counts))
        # Both orders found an overlap. With a window that is not full yet, the
        # wrong order can "match" trivially by finding nothing new, so a result
        # that does report new lines beats one that reports none; otherwise the
        # smaller number of new lines wins, and the game's own order breaks a tie.
        bottom, top = counts["bottom"], counts["top"]
        if bottom == top:
            return "bottom"
        if bottom == 0:
            return "top"
        if top == 0:
            return "bottom"
        return "bottom" if bottom < top else "top"

    @staticmethod
    def _take(frame: list[Entry], direction: str, count: int) -> list[Entry]:
        if count <= 0:
            return []
        if direction == "bottom":
            return frame[len(frame) - count :]
        return frame[:count][::-1]  # newest is first on screen; deliver oldest first

    def _new_count(self, frame: list[Entry], direction: str) -> int | None:
        """How many entries are new if new lines enter from `direction`, else None."""
        prev = self._prev
        if not prev:
            return len(frame)
        if direction == "bottom":
            # The previous tail is the new head, shifted by however many arrived.
            for shift in range(0, len(prev)):
                overlap = len(prev) - shift
                if overlap > len(frame):
                    continue
                if self._lines_match(prev[shift:], frame[:overlap]):
                    return len(frame) - overlap
            return None
        # "top": the previous head is the new tail, pushed down by the new lines.
        for pushed in range(0, len(frame)):
            overlap = min(len(prev), len(frame) - pushed)
            if overlap <= 0:
                break
            if self._lines_match(prev[:overlap], frame[pushed : pushed + overlap]):
                return pushed
        return None

    def _lines_match(self, old: list[Entry], new: list[Entry]) -> bool:
        matched = sum(1 for a, b in zip(old, new, strict=True) if _same_entry(a, b, self._threshold))
        # One misread line in an otherwise matching overlap must not break the
        # alignment, but a one- or two-line overlap has to match outright.
        needed = len(old) if len(old) <= 2 else len(old) - 1
        return matched >= needed
