---
slug: companion-3-5-0-ships-as-one-exe-with-hard-ocr-for-both
task: null
date: "2026-12-17"
edges:
  - relation: supersedes
    target_type: decision
    target: forever-podderzhivaetsya-tolko-cherez-ocr-chtenie-ekrana
---

## Decision

Companion 3.5.0 ships as one exe with hard OCR for both retail and Forever; memory reader is disabled as an experiment (code kept, path closed in UI/migration/pipeline). Addon ships one zip with dual TOC (BabelChat.toc + BabelChat_Camelot.toc).

## Rationale

Owner: memory layout changes per client version and Forever must not carry the scanner; one OCR path for both clients. Supersedes Forever-only OCR with retail memory opt-in. AhegaoZKun beta (dea679a) already in ocr-forever.
