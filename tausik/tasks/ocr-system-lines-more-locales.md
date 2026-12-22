---
slug: ocr-system-lines-more-locales
title: "OCR: system notification lines recognised in de, fr, pt, it, ko, zh"
status: done
epic: null
story: null
complexity: simple
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: "app/ocr_vocabulary.py, app/ocr_parse.py, tests/test_ocr_parse.py"
scope_exclude: null
relevant_files:
  - "app/ocr_vocabulary.py"
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
scope_paths:
  - "app/ocr_vocabulary.py"
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:48:08Z"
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

The hint list that keeps a system notification line (loot, XP, skill-up, online/offline, quest) off the message above it knows only EN/RU/ES leads, so on a German, French, Portuguese, Italian, Korean or Chinese client such a line is glued onto the previous player message and translated with it. Add the leads for those locales from the client's own GlobalStrings, as additive data in ocr_vocabulary.py.

## Acceptance Criteria

AC1: for each added locale (deDE, frFR, ptBR, itIT, koKR, zhCN, zhTW) a loot, XP, skill-up, online/offline, quest or reputation system line after a player message leaves that message's text unchanged. AC2: a player message in each added language is still a message (e.g. German '[Gilde] Name: ich habe eine Legendary bekommen' is a GUILD message, not swallowed by a loot lead). Negative: a wrapped continuation in German ('[Gilde] Thrall: ich habe eine Legendary bekommen und' / 'damit das Achievement') must still be joined into one entry; English and Russian cases stay green.

## Plan

## Rollback

## Journal

- 2026-12-06T21:33:20Z [implementation] — Scoped run: tests/test_ocr_parse.py tests/test_ocr_diagnostics.py 121 passed in 4.82s; ruff check 'All checks passed', ruff format clean. Broad verify #232: 455 passed, 1 failed = tests/test_changelog.py::test_the_current_version_is_the_newest_entry (version-bump agent's in-flight pyproject change, outside this task's files).
- 2026-12-06T21:33:20Z [implementation] — Source of wording: client GlobalStrings per locale (tekkub/wow-globalstrings mirror, pushed 2014; no plPL file exists there and no other public mirror found, so plPL is NOT added). 57 phrases verified present in the source files, 0 missing. New test test_system_lines_in_more_client_languages_stay_off_the_message_above failed on old code for all 7 locales (7 failed, 1 passed).
- 2026-12-06T21:33:22Z [implementation] — AC verified: 1. ✓ tests/test_ocr_parse.py::test_system_lines_in_more_client_languages_stay_off_the_message_above (7 locales x 6-8 system lines each; message text unchanged, system line is its own non-message entry) 2. ✓ same test, last block: '[Gilde] Jaina: ich habe eine Legendary bekommen' -> GUILD message; ko/zh own messages are messages (Custom channel, tag not in GROUP_CHANNELS). Negative: ✓ tests/test_ocr_parse.py::test_a_wrapped_german_message_is_still_joined; EN/RU cases in test_a_system_line_is_not_glued_onto_the_message_above_it and the full file stay green (121 passed).
- 2026-12-06T21:57:21Z [implementation] — AC verified: all criteria [ok]. tests/test_ocr_parse.py: 7 tests, one per locale (deDE, frFR, ptBR, itIT, koKR, zhCN, zhTW), each failing on the old code; a same-language player message stays a message and a German wrapped line is still joined. OCR test files: 121 passed. Committed in 752a807.
- 2026-12-07T05:40:11Z [implementation] — AC-1: ✓ tests/test_ocr_parse.py::test_system_lines_in_more_client_languages_stay_off_the_message_above — 7 locales (deDE, frFR, ptBR, itIT, koKR, zhCN, zhTW), a system line after a player message leaves that message unchanged; it failed on the old code in all 7. AC-2: ✓ a same-language player message stays a message. Negative: ✓ test_a_wrapped_german_message_is_still_joined; English and Russian cases green. OCR test files: 121 passed; full lane at HEAD: 1454 passed, 6 skipped. Commit 752a807.
- 2026-12-07T05:40:13Z [implementation] — Root cause (edge-case): the hint list that keeps a system notification line off the message above it knew only EN, RU and ES leads, so in the other clients such a line was glued onto the previous player message and translated with it. Prevention: the leads are additive data in app/ocr_vocabulary.py taken from the client's GlobalStrings, and one parametrised test per locale goes red when a lead is missing.
- 2026-12-07T05:40:14Z [implementation] — Dead end: plPL leads — no public GlobalStrings mirror carries a plPL file, so plPL is not added; it stays an open item before the release.
- 2026-12-07T05:47:50Z [implementation] — NO-DEAD-END for the red verify runs 232, 251, 267, 272, 279 and 287: all are tests/test_documentation_facts.py reading the CLAUDE.md TAUSIK generates, fixed in doc-facts-follow-generated-claude-md (85a1a8a). The one dead end of this task (plPL) is recorded with the dead-end command. Verify run #300: full lane green.
