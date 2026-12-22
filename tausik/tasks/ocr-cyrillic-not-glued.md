---
slug: ocr-cyrillic-not-glued
title: "OCR: a misread non-Latin line is not glued onto the message above it"
status: done
epic: null
story: null
complexity: simple
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: "app/ocr_parse.py, tests/test_ocr_parse.py"
scope_exclude: null
relevant_files:
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
scope_paths:
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T21:26:02Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: glm-5.4
started_model_version: null
done_model_id: glm-5.4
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

With the default or latin recognition model, a Cyrillic chat line is read as Latin garbage; frame_from_lines appends it to the player message above, which is then translated with the garbage inside. A line that cannot be a continuation of the message above must not change that message's text, while a genuinely wrapped line is still joined and English chat is read exactly as before.

## Acceptance Criteria

AC1: a Cyrillic line read by the latin model as garbage does not change the text of the English message above it. AC2: a genuinely wrapped continuation line is still joined to its message (existing wrapped-line tests stay green). AC3: English chat lines are read exactly as before (existing classification tests stay green). Negative: a wrapped continuation such as 'had to wrap onto a second line' after '[Guild] Thrall: this is a long message that the chat frame' must still produce one entry; the fix must not drop it.

## Plan

## Rollback

## Journal

- 2026-12-06T21:25:20Z [implementation] — Reproduced with the real engine (RapidOCR, Arial 14px render): default model read '[Guild] Тест-Ярость: кто идёт в подземелье' as '[Gi] -:' conf 0.89, latin as '[ з' conf 0.84; frame_from_lines produced text='wts crest [Gi] -:'. 16/16 garbage samples start with '[' and have <=2 letters after it, conf 0.81-0.93 (confidence unusable).
- 2026-12-06T21:25:21Z [implementation] — New test (5 parametrised cases with the exact model output) failed on old code: 5 failed, 2 passed. After adding _RE_TAG_ONLY to _starts_new_entry: tests/test_ocr_parse.py tests/test_ocr_diagnostics.py 113 passed in 4.91s (was 107). Real-engine control: English wrapped chat + bracket-leading link join identically on default/latin/eslav; Cyrillic garbage is now its own non-message entry.
- 2026-12-06T21:26:00Z [implementation] — AC verified: 1. ✓ garbage line does not change the message above (5 real-model strings, test_a_cyrillic_line_the_model_cannot_read_is_not_glued_onto_the_message_above_it, failed on old code) 2. ✓ wrapped continuation still joined (test_a_wrapped_message_is_one_entry, link-leading continuation test, real-engine English control on 3 models) 3. ✓ English chat unchanged (113 passed, was 107; real-engine control identical output default/latin/eslav). Negative: wrapped line after '[Guild] Thrall: this is a long message that the chat frame' still one entry.
