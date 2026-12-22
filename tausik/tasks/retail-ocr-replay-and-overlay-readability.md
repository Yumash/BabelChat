---
slug: retail-ocr-replay-and-overlay-readability
title: "Retail OCR replay and overlay readability"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Retail header recovery and replay tracking; Windows native layout and controls; regression tests"
scope_exclude: "Translation providers, GTK layout, game configuration and publishing"
relevant_files:
  - "app/ocr_parse.py"
  - "app/ocr_frame_diff.py"
  - "app/addon_protocol.py"
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_widgets.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_overlay_behaviour.py"
scope_paths:
  - "app/addon_protocol.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T19:48:11Z"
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

Make Windows Retail chat readable and stop OCR from replaying the same visible messages as fresh translations.

## Acceptance Criteria

1. Recover malformed clock/speaker headers from the provided screenshot and avoid joining distinct messages. 2. Compare recovered messages with recent identities before translating old rows while allowing real repeats. 3. Windows overlay prioritises readable translations, compact filters and an optional composer; channel filtering, typing, copy and window controls work at compact sizes. 4. Negative: legitimate wrap and times in player texts remain intact, and no new capture is needed to validate.

## Plan

## Rollback

## Journal

- 2026-12-22T19:39:04Z [implementation] — Second owner screenshot shows missing timestamps and brackets, dots in clocks, extra 1 where ] belonged, repeated raid icons, and old lines replaying after one temporarily disappeared while frame alignment still found overlap. Live app log confirms new events from OCR; no new screen capture used.
- 2026-12-22T19:43:18Z [implementation] — Implemented resilient compact header scan and guarded visible-row replay using stamped identity and recent multiplicity. For valid OCR clocks the synthetic log uses source time. Scoped Qt reading layout has a single channel selector, optional composer and spacing. Verified parser/UI/minimize tests before packaging.
- 2026-12-22T19:45:50Z [implementation] — Final verification run 337: 1468 passed, 6 skipped, all 8 gates passed. Inspected native Qt offscreen renders at 350/760px with Russian test translations and Windows Segoe UI; confirmed readable glyphs and full controls. No desktop capture was used for this review.
- 2026-12-22T19:47:00Z [implementation] — Verified and installed native UI/OCR candidate at C:\Users\ayumashev\AppData\Local\BabelChat\BabelChat.exe; rollback at C:\Users\ayumashev\AppData\Local\BabelChat-backups\before-readability-20261222-224658\BabelChat.exe. Existing config hash unchanged.
- 2026-12-22T19:48:08Z [implementation] — Installed build launched with SW_SHOWNOACTIVATE; app log reports four chat entries on first read. With owner permission, compared both parsers on 18 in-memory reads of only the WoW crop while WoW was foreground. Four static rows in each frame, no additional deliveries or merged headers, no chat text saved or reported. New-message live traffic did not occur in this interval.
- 2026-12-22T19:48:09Z [implementation] — AC verified: 1. Screenshot-derived test recovers malformed clock/headers, visible timestamps, without merging adjacent messages. 2. Disappearing and reappearing rows, lost stamps, realm abbreviations and real repeated messages covered; installed app reads Retail and static live chat caused zero replays in 18 frames. 3. Qt real-widget tests and visual inspection at 350/760px verify translation-first typography, filters, compact composer and window controls. 4. Wrapping, clock inside body and distinct repeated messages covered. Verify 337: 1468 passed, 6 skipped. No mouse or keyboard control used. Live arrival during capture was not observed.
