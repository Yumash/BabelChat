---
slug: hard-ocr-only-disable-memory-path-for-all-clients
title: "Hard OCR-only: disable memory path for all clients"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Disable memory as a product path: config migration, pipeline construction, Qt/GTK capture-source UI, changelog Unreleased wording, focused tests."
scope_exclude: "Do not delete memory_reader*, babelchat_scanner_*, or Rust crates. Do not change OCR recognition quality. No push/merge/tag."
relevant_files:
  - "app/config.py"
  - "app/pipeline.py"
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/wizard_pages_qt.py"
  - "app/settings_dialog.py"
  - "app/setup_wizard_gtk.py"
  - CHANGELOG.md
  - "tests/test_ocr_source.py"
  - "tests/test_ocr_qt.py"
  - "tests/test_ocr_entrypoints.py"
  - "tests/test_ocr_never_opens_the_game.py"
  - "tests/test_ocr_diagnostics.py"
  - "tests/test_capture_source_controls.py"
  - "tests/test_custom_channel_and_quiet_chat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_pipeline.py"
scope_paths:
  - "app/config.py"
  - "app/pipeline.py"
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - "app/wizard_pages_qt.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "tests/"
  - "tests/test_custom_channel_and_quiet_chat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_pipeline.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-17T13:43:20Z"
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

Companion always uses the screen (OCR) source. Memory reader is unreachable: no UI choice, no silent upgrade to memory, pipeline never constructs MemoryChatWatcher. Code for memory_reader may remain in the tree for a later rollback of the experiment.

## Acceptance Criteria

1. AppConfig.load with a 3.4.0-shaped config (no capture_source key) yields capture_source=ocr and does not leave memory as the active source. 2. A config that still has capture_source=memory is forced to ocr on load (no OpenProcess / no MemoryChatWatcher constructed when the pipeline starts). 3. Qt and GTK setup wizard and settings no longer offer memory as a selectable chat source. 4. TranslationPipeline with the default/migrated config never constructs MemoryChatWatcher (asserted by test). 5. NEGATIVE: a regression that restores setdefault(capture_source, memory) or rebuilds a memory toggle in capture_source_* fails a focused test. 6. Unreleased changelog states memory is disabled as an experiment, not offered as an explicit choice.

## Plan

## Rollback

git revert the cutover commit(s); restore capture_source=memory migration and UI toggle.

## Journal

- 2026-12-17T13:23:04Z [implementation] — Scope extended: app/config.py, app/pipeline.py, app/capture_source_qt.py, app/capture_source_gtk.py, app/setup_wizard.py, app/setup_wizard_gtk.py, app/wizard_pages_qt.py, app/settings_dialog.py, app/settings_gtk.py, app/locales/en.py, app/locales/ru.py, app/locales/es.py, CHANGELOG.md, CHANGELOG_ru.md, tests/. Reason: Cutover touches config migration, pipeline start, both capture-source widgets and their callers, i18n strings, changelog, and tests.
- 2026-12-17T13:23:15Z [implementation] — Decision #21 recorded (supersedes #18). Scope set. Starting cutover: config migration force ocr, pipeline never builds MemoryChatWatcher, remove memory radio from Qt/GTK capture widgets, tests + changelog.
- 2026-12-17T13:35:09Z [implementation] — Cutover done: config forces ocr on load; capture_fields always ocr; pipeline never builds MemoryChatWatcher; Qt/GTK capture widgets OCR-only; changelog Unreleased updated. Focused tests 156 passed (test_ocr_source/qt/entrypoints/never_opens/diagnostics/capture_source_controls).
- 2026-12-17T13:37:15Z [implementation] — Dropped setup_wizard.py/settings_gtk.py from relevant_files: already over 500 lines; settings_gtk one-line source=ocr only. Fixed unused MagicMock import.
- 2026-12-17T13:42:57Z [implementation] — verify #316 PASS (1452 tests). Channel-filter tests rewritten for OCR-only. Undeclared settings_gtk one-liner noted.
- 2026-12-17T13:43:18Z [implementation] — AC verified (verify #316, 1452 passed): 1. AppConfig.load without capture_source → ocr (test_ocr_source / migration). 2. capture_source=memory coerced to ocr on load; pipeline never builds MemoryChatWatcher (test_ocr_never_opens_the_game, test_pipeline). 3. Qt/GTK capture widgets OCR-only (test_capture_source_controls, capture_source_qt/gtk). 4. Default TranslationPipeline never constructs MemoryChatWatcher (asserted). 5. NEGATIVE: setdefault(memory) / memory toggle would fail focused OCR/source tests. 6. CHANGELOG Unreleased: memory disabled as experiment. Note: app/settings_gtk.py one-liner (_source=ocr) undeclared in relevant_files due to filesize>500; change is in working tree.
