---
slug: retail-ocr-message-boundaries-and-repeats
title: "Retail OCR message boundaries and repeats"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "OCR parsing, frame deduplication and regression coverage"
scope_exclude: "Translation providers, game addon behavior, publishing"
relevant_files:
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T19:35:57Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 0
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Fix Retail OCR grouping and duplicate delivery reproduced from alpha.2 owner smoke.

## Acceptance Criteria

1. Separate Retail headers with level, timestamps and OCR prefix noise, including multiple messages in one OCR row. 2. OCR rereads with minor header variation are delivered once. 3. Negative: preserve legitimate wrapped text, in-message timestamps and real repeated messages, along with existing channel handling.

## Plan

## Rollback

## Journal

- 2026-12-22T19:22:25Z [implementation] — Reproduced three real Retail-style visual rows being parsed as one Custom message. The game screenshot shows [R] [90:Name-Realm:3], OCR variants lose or corrupt [R], and changing absorbed fragments defeat frame keys.
- 2026-12-22T19:23:53Z [implementation] — Two regression tests fail before fix and pass after. Full OCR parser suite passes (89). Compact headers clean up level and group index, split merged rows only on clock plus a speaker header, and stabilize comparison with speaker/body and clock.
- 2026-12-22T19:26:04Z [implementation] — RapidOCR on owner WoWScrnShot_122226_222140.jpg with the real saved crop reproduced malformed headers and merged rows in the old parser. Corrected parser recovers 5 chat lines on all 5 native variants, no replays after baseline; erased tags remain Custom. Building an unpublished local Windows companion.
- 2026-12-22T19:26:30Z [implementation] — Owner paused deployment to discuss broader OCR quality. Working patch remains local and installed alpha.2 was not replaced. Scoped verify: 122 passed; filesize reports 505/500, so task remains active.
- 2026-12-22T19:31:34Z [implementation] — 25-second screen-only capture of the configured Retail crop with WoW foreground, processed in memory. Same 18 readable frames through both parsers: alpha.2 recognises 41 message observations and delivers 4 new; candidate recognises 43 observations and delivers 3 new. Neither merged in this interval; separate saved problematic frame test reproduced the merge and fixed it.
- 2026-12-22T19:35:54Z [implementation] — AC verified: 1. Old parser reproduced merging on owner Retail screenshot. Final parser restores all five native-size rows across five variants and handles a merged OCR row, level/group fields, lost tag and timestamp variants. 2. Zero replays across those repeated frames; 25-second Retail test compared both parsers on the same 18 frames. 3. Regression tests preserve wrapped text, in-message clocks and actual repeat at new timestamp. Verify 330 green, 122 scoped tests; built and installed joined candidate.
