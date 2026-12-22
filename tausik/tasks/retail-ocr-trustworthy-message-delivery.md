---
slug: retail-ocr-trustworthy-message-delivery
title: "Retail OCR trustworthy message delivery"
status: done
epic: null
story: null
complexity: null
role: architect
stack: python
tier: null
call_budget: null
defect_of: null
scope: "OCR validation and delivery, translation lifecycle, original Qt visual baseline, replay verification"
scope_exclude: "Memory sources, addons, provider selection, remote release"
relevant_files:
  - "app/ocr_parse.py"
  - "app/ocr_frame_diff.py"
  - "app/ocr_reader.py"
  - "app/pipeline.py"
  - "app/translation_stage.py"
  - "app/translation_delivery.py"
  - "app/overlay.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_source.py"
  - "tests/test_overlay_behaviour.py"
  - README.md
  - README_ru.md
  - README_es.md
  - "addon/BabelChat/README.md"
  - "docs/tech/addon.md"
  - store-description.md
scope_paths:
  - "app/translation_delivery.py"
  - README.md
  - README_ru.md
  - README_es.md
  - "addon/BabelChat/README.md"
  - "docs/tech/addon.md"
  - store-description.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:16:47Z"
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

Deliver one validated player utterance per OCR event, keep observation independent of provider latency, and restore the original Windows overlay identity with the requested second-line translation.

## Acceptance Criteria

1. Replay supplied failure shapes and changing Retail frames through watcher, parser and pipeline using a recording provider. Only bodies are sent, with no junk headers or duplicate events; real repeats and wraps are retained. 2. A deliberately blocked provider cannot stall screen reads. Original is shown immediately; translation updates the same ID. 3. Restore original Windows chrome/palette while keeping safe inline updates and next-line translation. 4. Negative: uncertain headers, clock fragments and stale completions cannot become translated chat. No live replacement until dynamic acceptance is green.

## Plan

## Rollback

## Journal

- 2026-12-22T19:52:48Z [implementation] — Agent architecture review: previous live log confirms 21 emitted OCR lines, 15 successful provider results, 6 language/skip-phrase skips. OCR callback calls blocking network on capture thread. Introduce stronger header/body validation, replay the user examples, keep reader independent of network. User prefers initial visuals.
- 2026-12-22T19:57:48Z [implementation] — Moved provider execution off the capture path and made the original render before network delivery. Dynamic regression drove the real watcher while deliberately blocking the provider, exposing another bug: queued repeat missed the cache before the earlier request finished. Worker now rechecks and uses the same key for auto detection. Restored original Windows chrome and palette while retaining next-line output.
- 2026-12-22T20:01:09Z [implementation] — Pixel-level replay reconstructed scrolling from the owner-provided Retail screenshot. Initial version failed with merged tall badges and lost delimiters, so acceptance held. Final three offsets, 18 OCR passes: expected three new clocks delivered once per run and no replays in repeated final frames. Old initial chrome restored via original builders; translated line and robust Qt update retained.
- 2026-12-22T20:03:18Z [implementation] — Verify 342 all gates green: 1472 passed, 6 skipped. Independent live foreground crop sample: 42 captures, 16 with OCR text, 34 chat observations, 3 new deliveries, 0 embedded recognized headers in emitted bodies. No chat image or content saved. Original-look synthetic Qt render visually checked.
- 2026-12-22T20:04:19Z [implementation] — Installed final packaged candidate with original palette and new translation worker. Hash 4784B6692E2F5A1A7719DA40B4F2BF9D230449C63166595BD6CA81BFBA7592E8, rollback C:\Users\ayumashev\AppData\Local\BabelChat-backups\before-ocr-delivery-20261222-230417\BabelChat.exe. Started without activating the window.
- 2026-12-22T20:06:40Z [implementation] — Verified dynamically at three pixel offsets on moving real screenshot strips: exactly three new events per run and no repeated deliveries in unchanged final frames. OCR watcher -> pipeline blocked-provider regression preserved originals, correct repeated bodies, unique IDs and one provider call per cached body; stopped source cannot publish a late result. Verify 342: 1472 passed, 6 skipped. Original Windows look restored and checked offscreen. Packaged candidate replaced local binary with rollback, then launched without activating. Live crop: 42 captures, 3 new deliveries and zero embedded recognized headers. Installed runtime log: 20 OCR events, 12 successful provider calls, 3 skipped by language or short-phrase policy, 0 provider failures.
- 2026-12-22T20:07:28Z [implementation] — AC verified: 1. Pixel replay of real cropped Retail screenshot with three offsets gave exactly three new events in each run and no replay in unchanged final frames. The pipeline test recording provider received bodies only. 2. A deliberately blocked provider no longer stalls screenshot reads; original is visible during wait, update retains ID, repeated body uses cached translation. 3. Restored original Windows gold/black palette, controls and typography; rendered a synthetic sample with translation underneath. 4. Damaged headers and stopped-source completions covered. Verify 342: 1472 passed and 6 skipped. Live crop had 3 new deliveries and no embedded recognized headers. Installed candidate runtime yielded 20 OCR events, 12 provider successes and no provider failure in the sampled log.
