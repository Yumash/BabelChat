"""Recover new chat messages from OCR boxes, without capture or OCR dependencies."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, replace
from difflib import get_close_matches

from app.addon_protocol import make_synthetic_log_line
from app.ocr_frame_diff import ChatDiffer as ChatDiffer
from app.ocr_vocabulary import (
    GROUP_CHANNELS,
    PUBLIC_CHANNELS,
    SAY_VERBS,
    SYSTEM_LINE_LEADS,
    WHISPER_FROM_VERBS,
    WHISPER_TO_LEADS,
    WHISPER_TO_LEADS_BRACKETED,
)

#: A recognised text box: (x0, y0, x1, y1, text, confidence).
Box = tuple[float, float, float, float, str, float]

# An optional leading clock, as printed when the user turns chat timestamps on:
# "[12:34]", "12:34:56", "[12:34 PM]".
_CLOCK_VALUE = r"\d{1,2}:\d{2}(?::\d{2})?(?:\s?[APap][Mm])?"
_CLOCK_END = r"(?:\]\s*|\s+)"
_CLOCK_STAMP = r"\[?(" + _CLOCK_VALUE + ")" + _CLOCK_END
_CLOCK = r"(?:\[?" + _CLOCK_VALUE + _CLOCK_END + ")?"

# Names: letters, digits, apostrophes, hyphen for the realm. No spaces, which is
# also what keeps NPC lines ("High King Anduin says: ...") out — the pipeline
# drops them anyway, so recognising them would only cost work.
_NAME = r"[^\W\d_][^\s:;\[\]()<>]*?"
_NAME_BRACKETED = r"\[?(?P<author>" + _NAME + r")(?:-(?P<realm>[^\s:;\[\]]+))?\]?"
# OCR reads a colon as a semicolon often enough to be worth accepting.
_COLON = r"\s*[:;]\s*"

# Compact Retail chat shows e.g. [R] [90:Name-Realm:3]. OCR sometimes
# turns the raid icon into repeated letters or drops it entirely.
_PRIVATE_TAGS = {
    "W": "WHISPER",
    "WHISPER": "WHISPER",
    "WHISPERS": "WHISPER",
    "WHISPER FROM": "WHISPER",
    "WHISPER TO": "WHISPER_INFORM",
    "BN WHISPER": "WHISPER",
    "BN WHISPER FROM": "WHISPER",
    "BN WHISPER TO": "WHISPER_INFORM",
    "W FROM": "WHISPER",
    "W TO": "WHISPER_INFORM",
    "ЛС": "WHISPER",
    "ШЕПОТ": "WHISPER",
    "ШЁПОТ": "WHISPER",
    "SUSURRO": "WHISPER",
    "ЛИЧНОЕ": "WHISPER",
    "PM": "WHISPER",
}
_PRIVATE_PATTERN = "(?i:" + "|".join(re.escape(k) for k in _PRIVATE_TAGS) + ")"
_COMPACT_TAG = r"\[(?:R[LJI]?|P|" + _PRIVATE_PATTERN + r")\]|\[R[ji]?\s*(?=\[)|RL?\]|R+|P{2,}"
_READ_CLOCK = r"\d{1,2}\s*[:.]\s*\d{2}(?:\s*[:.]\s*\d{2})?"
_COMPACT_CLOCK = r"(?:[\[(]?(?P<stamp>" + _READ_CLOCK + r")(?:1(?=\s)|[\])])?\s*)?"
_PLAYER_PART = r"[^\W\d_][^\s:;\[\]()-]*"
_COMPACT_HEADER = (
    r"(?:(?P<tag>" + _COMPACT_TAG + r")\s*)?"
    r"(?:[Ii1l]?(?P<bracket>\[)|[fF](?=\d{1,3}\s*:))?(?:(?P<level>\d{1,3})\s*:\s*)?"
    r"(?P<player>" + _PLAYER_PART + r"(?:\s+" + _PLAYER_PART + r")?"
    r"(?:\s*-\s*" + _PLAYER_PART + r"(?:\s+" + _PLAYER_PART + r"){0,2})?)"
    r"(?:\s*:\s*\d{1,3}(?=\]))?\]?(?:" + _COLON + r"|(?<=\])\s+)"
)
_RE_COMPACT = re.compile(r"(?<!\S)" + _COMPACT_CLOCK + _COMPACT_HEADER)
_RE_COMPACT_START = re.compile(r"(?<!\S)(?=(?P<header>" + _COMPACT_CLOCK + _COMPACT_HEADER + r"))")
_COMPACT_TOKENS = {"RL": "RAID_LEADER", "P": "PARTY", **_PRIVATE_TAGS}
# A clock followed by player metadata marks a distinct row even if the name
# cannot be recovered. An ordinary time mentioned in the text has no such tail.
_RE_DAMAGED_BOUNDARY = re.compile(
    r"(?<!\S)[\[(]?" + _READ_CLOCK + r"(?:1(?=\s)|[\])])?\s*"
    r"(?=(?:\[[RrPp][^\s\[]*\s*\[|\[\s*\d{1,3}\s*:|[^\s:\[\]]+-[^\s:\[\]]+\]?:))"
)
_RE_SECONDS_CLOCK = re.compile(r"^[\[(]?\d{1,2}\s*[:.]\s*\d{2}\s*[:.]\s*\d{2}(?:1(?=\s)|[\])])?(?:\s|$)")

_RE_CHANNEL = re.compile(r"^" + _CLOCK + r"\[(?P<chan>[^\[\]]+)\]\s*" + _NAME_BRACKETED + _COLON + r"(?P<text>\S.*)$")
_RE_WHISPER_FROM = re.compile(
    r"^" + _CLOCK + _NAME_BRACKETED + r"\s+(?:" + WHISPER_FROM_VERBS + r")" + _COLON + r"(?P<text>\S.*)$",
    re.IGNORECASE,
)
_RE_WHISPER_TO = re.compile(
    r"^" + _CLOCK + r"(?:" + WHISPER_TO_LEADS + r")\s+" + _NAME_BRACKETED + _COLON + r"(?P<text>\S.*)$"
)
_RE_WHISPER_TO_BRACKETED = re.compile(
    r"^" + _CLOCK + r"(?:" + WHISPER_TO_LEADS_BRACKETED + r")\s+"
    r"\[(?P<author>" + _NAME + r")(?:-(?P<realm>[^\s:;\[\]]+))?\]" + _COLON + r"(?P<text>\S.*)$"
)
_RE_SAY_YELL = re.compile(
    r"^" + _CLOCK + _NAME_BRACKETED + r"\s+(?P<verb>" + "|".join(SAY_VERBS) + r")" + _COLON + r"(?P<text>\S.*)$",
    re.IGNORECASE,
)

# Entries that are visibly their own line but not chat: the continuation rule
# below must not glue them onto the message above them.
_RE_NEW_ENTRY_HINT = re.compile(
    r"^" + _CLOCK + r"(?:"
    r"you\b|вы\b|ты\b|tú\b|usted\b|"
    r"loot\b|quest\b|reputation\b|experience\b|"
    r"[^\s]+ (?:has|have) (?:come online|gone offline|joined|left)|"
    r"[^\s]+ (?:присоединил|покинул|входит|выходит)|" + "|".join(SYSTEM_LINE_LEADS.values()) + r")",
    re.IGNORECASE,
)

# A channel tag with nothing after it but a couple of letters: what a message in
# a script the model does not know reads as. The Latin-script models read
# "[Guild] Тест-Ярость: кто идёт в подземелье" as "[Gi] -:" with a confidence as
# high as real text, so neither the confidence nor the vocabulary can tell it.
# Its shape can: a real continuation that opens with a bracket is an item or
# achievement link, and a link has a name.
_RE_TAG_ONLY = re.compile(r"^\[[^\]]*\]?\s*[:;,.\-–—]*\s*\w{0,2}\s*$")

# Ignore translated rows from an overlapping companion overlay. Its original
# has a bare minute-only clock, a channel badge and an unbracketed author.
_OWN_OVERLAY_MARK = "→"
_RE_OVERLAY_ORIGINAL = re.compile(r"^\d{2}:\d{2}\s+\[[^\]]+\]\s+[^\s:\[\]]+\s*:")


# ── data ─────────────────────────────────────────────────────────────────────


@dataclass(frozen=True, slots=True)
class ScreenMessage:
    """A chat message recovered from the screen."""

    token: str  # addon-style event token, e.g. "GUILD" or "CHANNEL:2. Trade - City"
    author: str
    text: str
    clock: str | None = None

    def to_log_line(self) -> str | None:
        return make_synthetic_log_line(self.token, self.author, self.text, clock=self.clock)


@dataclass(frozen=True, slots=True)
class Entry:
    """One logical line of the chat frame: a message, or something else."""

    text: str  # the joined text as read
    msg: ScreenMessage | None  # None for system lines, emotes, noise
    key: str  # normalised, for comparing frames
    stamp: str | None = None  # distinguishes equal messages sent at different times
    compact: bool = False


# ── classification ───────────────────────────────────────────────────────────

_RE_NON_WORD = re.compile(r"[\W_]+", re.UNICODE)
_RE_LEADING_CLOCK = re.compile("^" + _CLOCK_STAMP)
_RE_CLOCK_VALUE = re.compile(_CLOCK_VALUE)
_RE_LOG_CLOCK = re.compile(r"(?:[01]?\d|2[0-3]):[0-5]\d(?::[0-5]\d)?")
_RE_CHANNEL_NUMBER = re.compile(r"^\d+\s*[.)]\s*")


def normalise_key(text: str) -> str:
    """A form of `text` that survives the small errors OCR makes between frames."""
    return _RE_NON_WORD.sub("", _RE_LEADING_CLOCK.sub("", text.strip()).lower())


def _strip_latin_marks(text: str) -> str:
    """Drop stray diacritics OCR adds to Latin letters ("Ġuild" -> "Guild").

    Only marks on ASCII letters go: Cyrillic "й" is a base letter plus a mark,
    and removing that mark would turn "Общий" into a different word.
    """
    out: list[str] = []
    for ch in unicodedata.normalize("NFKD", text):
        if unicodedata.combining(ch) and out and out[-1].isascii() and out[-1].isalpha():
            continue
        out.append(ch)
    return unicodedata.normalize("NFC", "".join(out))


def _closest(name: str, vocabulary) -> str | None:
    """`name` itself if known, else its nearest known spelling, else None."""
    if name in vocabulary:
        return name
    if len(name) < 4:
        return None
    match = get_close_matches(name, list(vocabulary), n=1, cutoff=0.8)
    return match[0] if match else None


def _channel_token(raw_channel: str) -> str:
    """Event token for the text between the brackets of a channel line.

    OCR misreads tags often enough that the name is matched loosely: stray marks
    are stripped and a near-miss snaps to the nearest known name. A numbered name
    ("2. Trade - Orgrimmar") is a public channel; only the built-in ones are named
    as such. Every other numbered channel is the player's own, and is sent with
    id 0 so the shared classifier treats it as Custom instead of guessing from a
    word that happens to appear in its name.
    """
    name = _strip_latin_marks(raw_channel.strip())
    numbered = bool(_RE_CHANNEL_NUMBER.match(name))
    bare = _RE_CHANNEL_NUMBER.sub("", name).strip()
    base = bare.split(" - ")[0].strip().lower()

    if not numbered:
        if base.upper() in _PRIVATE_TAGS:
            return _PRIVATE_TAGS[base.upper()]
        group = _closest(base, GROUP_CHANNELS)
        if group:
            return GROUP_CHANNELS[group]

    public = _closest(base, PUBLIC_CHANNELS)
    if public:
        canonical, type_id = PUBLIC_CHANNELS[public]
        return f"CHANNEL:{type_id}:{bare}" if type_id is not None else f"CHANNEL:{canonical}"
    return f"CHANNEL:0:{bare}"


def _who(match: re.Match[str]) -> str:
    """Author as the addon path writes it: "Name" or "Name-Realm"."""
    realm = match.groupdict().get("realm")
    return f"{match['author']}-{realm}" if realm else match["author"]


def _is_compact(match: re.Match[str]) -> bool:
    stamp = match["stamp"]
    return bool(
        (match["tag"] and match["bracket"])
        or (match["level"] and (match["bracket"] or stamp))
        or (stamp and len(stamp) >= 7 and "-" in match["player"])
    )


def _compact_header(line: str) -> re.Match[str] | None:
    match = _RE_COMPACT.match(line)
    if match and _is_compact(match):
        return match
    return None


def classify_line(line: str) -> ScreenMessage | None:
    """Recognise a single logical line as a chat message, or return None."""
    line = line.strip()
    if not line or _OWN_OVERLAY_MARK in line:
        return None

    header = _compact_header(line)
    if header:
        tag = (header["tag"] or "").strip().strip("[]").upper()
        token = _COMPACT_TOKENS.get(tag, "RAID" if tag.startswith("R") else "CHANNEL:0:OCR")
        body = line[header.end() :].strip()
        return ScreenMessage(token, header["player"].replace(" ", ""), body) if body else None

    m = _RE_WHISPER_FROM.match(line)
    if m:
        return ScreenMessage("WHISPER", _who(m), m["text"].strip())

    m = _RE_SAY_YELL.match(line)
    if m:
        return ScreenMessage(SAY_VERBS[m["verb"].lower()], _who(m), m["text"].strip())

    m = _RE_WHISPER_TO.match(line) or _RE_WHISPER_TO_BRACKETED.match(line)
    if m:
        return ScreenMessage("WHISPER_INFORM", _who(m), m["text"].strip())

    m = _RE_CHANNEL.match(line)
    if m and any(ch.isalpha() for ch in m["chan"]) and not _RE_CLOCK_VALUE.fullmatch(m["chan"]):
        return ScreenMessage(_channel_token(m["chan"]), _who(m), m["text"].strip())

    return None


def _starts_new_entry(line: str) -> bool:
    stripped = line.strip()
    return (
        classify_line(line) is not None
        or _compact_header(stripped) is not None
        or _RE_DAMAGED_BOUNDARY.match(stripped) is not None
        or _RE_SECONDS_CLOCK.match(stripped) is not None
        or bool(_RE_NEW_ENTRY_HINT.match(stripped))
        or bool(_RE_TAG_ONLY.match(stripped))
    )


# ── boxes -> lines -> entries ────────────────────────────────────────────────


def boxes_to_lines(boxes: list[Box], min_confidence: float = 0.35) -> list[str]:
    """Group recognised boxes into visual lines, top to bottom, left to right.

    A coloured channel prefix, the name and the message body often come back as
    separate boxes on one line, so boxes are joined by vertical overlap rather
    than assumed to be one per line.
    """
    usable = [b for b in boxes if b[5] >= min_confidence and b[4].strip()]
    if not usable:
        return []

    heights = sorted(b[3] - b[1] for b in usable)
    median_h = heights[(len(heights) - 1) // 2] or 1.0
    usable.sort(key=lambda b: (b[1] + b[3]) / 2)

    rows: list[list[Box]] = []
    row_centre = 0.0
    for box in usable:
        width, height = box[2] - box[0], box[3] - box[1]
        # A narrow column of channel badges can come back as one vertical
        # box ("RRRRR"). It belongs to no individual row.
        if height > median_h * 1.65 and height > width * 1.5:
            continue
        centre = (box[1] + box[3]) / 2
        if rows and abs(centre - row_centre) <= median_h * 0.6:
            rows[-1].append(box)
            row_centre = sum((b[1] + b[3]) / 2 for b in rows[-1]) / len(rows[-1])
        else:
            rows.append([box])
            row_centre = centre

    return [" ".join(b[4].strip() for b in sorted(row, key=lambda b: b[0])) for row in rows]


def frame_from_lines(lines: list[str], *, join_wrapped: bool = True) -> list[Entry]:
    """Join wrapped visual lines into logical entries.

    The chat frame does not indent a wrapped line, so the only signal that a
    line continues the one above is that it does not begin a message of its own.
    """
    entries: list[tuple[list[str], bool]] = []  # (parts, previous_is_message)
    for raw in lines:
        raw = raw.strip()
        if raw.startswith(_OWN_OVERLAY_MARK) and entries and _RE_OVERLAY_ORIGINAL.match(entries[-1][0][0]):
            entries.pop()
        if not raw or _OWN_OVERLAY_MARK in raw:
            continue
        headers: list[tuple[int, int]] = []
        for match in _RE_COMPACT_START.finditer(raw):
            if (headers and match.start() < headers[-1][1]) or not _is_compact(match):
                continue
            headers.append((match.start(), match.end("header")))
        boundaries = [start for start, _ in headers if start]
        boundaries.extend(
            match.start()
            for match in _RE_DAMAGED_BOUNDARY.finditer(raw)
            if match.start() and not any(start <= match.start() < end for start, end in headers)
        )
        boundaries.sort()
        starts = [0, *boundaries]
        for start, end in zip(starts, [*boundaries, len(raw)], strict=True):
            line = raw[start:end].strip()
            if join_wrapped and entries and entries[-1][1] and not _starts_new_entry(line):
                entries[-1][0].append(line)
                continue
            entries.append(([line], classify_line(line) is not None))

    frame: list[Entry] = []
    for parts, _is_msg in entries:
        text = " ".join(parts)
        # A line that is neither a message nor a known system notification stays
        # in the frame but is not a message: it anchors the comparison with the
        # next frame and is listed in the test report as "not chat". Rendering in
        # the chat frame does not make text chat. Turning it into a Custom
        # message sent every loot, quest and combat line for translation, and
        # left the reader no way to say that the area is not on the chat.
        msg = classify_line(text)
        compact = _compact_header(text)
        clock = _RE_LEADING_CLOCK.match(text)
        stamp = (
            re.sub(r"\s+", "", compact["stamp"]).replace(".", ":")
            if compact and compact["stamp"]
            else clock[1]
            if clock
            else None
        )
        if msg and stamp and _RE_LOG_CLOCK.fullmatch(stamp):
            msg = replace(msg, clock=stamp if stamp.count(":") == 2 else stamp + ":00")
        # Confidence in the channel tag and optional metadata varies between
        # reads. The compact header's speaker and body identify the message.
        key = normalise_key(f"{msg.author.split('-', 1)[0]}: {msg.text}" if msg and compact else text)
        frame.append(Entry(text, msg, key, stamp, compact is not None))
    return frame
