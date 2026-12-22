---
slug: overlay-translation-on-its-own-line
title: "Overlay translation on its own line"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Translation layout in both overlay frontends and Qt behavioral test"
scope_exclude: "Translation providers and user settings schema"
relevant_files:
  - "app/overlay.py"
  - "app/overlay_gtk.py"
  - "tests/test_overlay_behaviour.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T19:36:00Z"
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

Make the original and translation easy to scan in the chat overlay and bundle with the local Retail OCR fix.

## Acceptance Criteria

1. Original line keeps time, channel and author; a successful different translation starts on the next line, marked and highlighted, with no repeated header. 2. Streaming updates replace their own message, including late updates with other messages visible. 3. Negative: missing, unchanged and refused translations retain previous behavior without any empty translation line.

## Plan

## Rollback

## Journal

- 2026-12-22T19:28:51Z [implementation] — Updated Qt/GTK layout. Qt holds original and translation in one document block and updates the matching message ID without replacing newer messages. OCR regression task now also recognizes the two-row overlay pattern.
- 2026-12-22T19:32:50Z [implementation] — Final code verification #333 passed: full Windows test lane, 1462 passed and 6 skipped. Owner asked for no further screen capture. Any final packaged check must be offline or with a separate profile with no OCR region.
- 2026-12-22T19:35:45Z [implementation] — Verified packaged modules and Cyrillic OCR model; installed local companion at C:\Users\ayumashev\AppData\Local\BabelChat\BabelChat.exe with rollback binary at C:\Users\ayumashev\AppData\Local\BabelChat-backups\alpha.2-20261222-223543\BabelChat.exe. Existing config hash unchanged. No screen capture or application launch during deployment.
- 2026-12-22T19:35:58Z [implementation] — AC verified: 1. Qt behavioral test sees header/original then an indented translation; GTK markup has the same line break. 2. Qt test sends a late update twice to an older message and checks that the newer message and its translation remain distinct. 3. Existing no-translation and refusal tests pass; equal or blank translations do not render a second line. Verify 333: 1462 passed, 6 skipped. Clean isolated build, 191 focused tests, archived code verified and local binary installed. GTK runtime and game capture after install were not exercised.
