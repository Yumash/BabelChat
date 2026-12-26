"""Run from the repository root with python tools/replay_chat.py [manifest.json]."""

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from lingua import Language
from PIL import Image, ImageDraw, ImageFont

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ocr_engine import RapidOcrEngine, prepare
from app.ocr_parse import ChatDiffer, boxes_to_lines, frame_from_lines
from app.pipeline import PipelineConfig, TranslationPipeline
from app.translators.base import FAILURE, failed


def synthetic(script, font, size):
    rows = ["[Guild] Alice: ready", "[Guild] Alice: pull boss 1", "[Guild] Alice: pull boss 2"]
    final = "Ждем лекаря" if script == "eslav" else "Please wait for our healer before starting"
    rows += ["[Guild] Boris: " + final, "private notification"]
    for end, expected in [(1, []), (2, ["pull boss 1"]), (3, ["pull boss 2"]), (3, []), (5, [final])]:
        image = Image.new("RGB", (850, 220), "#181818")
        for i, line in enumerate(rows[:end][-4:]):
            ImageDraw.Draw(image).text((15, 10 + 46 * i), line, "white", font=ImageFont.truetype(font, size))
        yield np.asarray(image), expected


class Intercept:
    def __init__(self):
        self.requests = []

    def translate(self, text, target_lang, source_lang=None, context=None):
        self.requests.append(text)
        return failed(text, target_lang, source_lang, FAILURE.NO_BACKEND)


def replay(engine, frames, forbidden):
    differ = ChatDiffer()
    output = []
    probe = Intercept()
    pipeline = TranslationPipeline(
        PipelineConfig(
            db_path=":memory:",
            target_lang="RU",
            own_language=Language.RUSSIAN,
            strict_screen=True,
            share_whispers=False,
        ),
        lambda row: output.append(row.original.text) if not row.is_update else None,
    )
    pipeline._translator.translate = probe.translate
    expected = Counter()
    timings = []
    mismatches = []
    try:
        for index, (image, truth) in enumerate(frames):
            start = time.monotonic()
            lines = boxes_to_lines(engine.recognise(prepare(image)))
            rows = frame_from_lines(lines, join_wrapped=False)
            before = len(output)
            for msg in differ.update(rows):
                if line := msg.to_log_line():
                    pipeline._on_screen_line(line, screen_clock=msg.clock)
            timings.append((time.monotonic() - start) * 1000)
            expected.update(truth)
            if output[before:] != truth:
                mismatches.append(index)
    finally:
        pipeline.stop()
    actual = Counter(output)
    matched = sum((expected & actual).values())
    return dict(
        expected=expected.total(),
        delivered=matched,
        extra=sum((actual - expected).values()),
        duplicates=sum(max(0, actual[k] - expected[k]) for k in expected),
        frames_with_mismatch=mismatches,
        requests=len(probe.requests),
        forbidden=sum(any(v.casefold() in req.casefold() for v in forbidden) for req in probe.requests),
        processing_p95_ms=round(np.percentile(timings, 95)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, nargs="?")
    parser.add_argument("--font", default="arial.ttf")
    args = parser.parse_args()
    reports = {}
    if args.manifest:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        frames = (
            (np.asarray(Image.open(args.manifest.parent / f["image"]).convert("RGB")), f["new"]) for f in data["frames"]
        )
        reports[data["script"]] = replay(RapidOcrEngine(data["script"]), frames, data["forbidden"])
    else:
        for script in ("eslav", "latin"):
            engine = RapidOcrEngine(script)
            for size in (20, 26):
                reports[f"{script}-{size}"] = replay(
                    engine, synthetic(script, args.font, size), ["private notification"]
                )
    print(json.dumps(reports, indent=2))
    return int(any(r["frames_with_mismatch"] or r["forbidden"] for r in reports.values()))


if __name__ == "__main__":
    raise SystemExit(main())
