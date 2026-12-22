---
slug: rapidocr-reads-cyrillic-as-a-tag-only-line-at-high
title: "RapidOCR reads Cyrillic as a tag-only line at high confidence"
type: gotcha
tags:
  - cyrillic
  - ocr
  - rapidocr
task: ocr-cyrillic-not-glued
edges: []
---

With the default or latin recognition model, a Cyrillic chat line ('[Guild] Тест-Ярость: кто идёт в подземелье') comes back as its bracketed tag plus at most two letters ('[Gi] -:', '[     з', '[Party] : p') at confidence 0.81-0.93, so neither the confidence nor the vocabulary can tell it from real text; only its shape can (_RE_TAG_ONLY in app/ocr_parse.py). Verified with the real engine on an Arial render; the eslav model reads the same picture correctly. Downloaded per-script models land in ocr_models/ next to the repo unless app.ocr_engine.model_dir is redirected.
