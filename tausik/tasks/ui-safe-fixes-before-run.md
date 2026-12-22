---
slug: ui-safe-fixes-before-run
title: "UI fixes before the live run: report box, localised capture method, wizard copy"
status: done
epic: null
story: null
complexity: medium
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/capture_method.py"
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "app/setup_wizard_gtk.py"
  - "tests/test_capture_source_controls.py"
scope_paths:
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/capture_method.py"
  - "app/setup_wizard_gtk.py"
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "tests/test_capture_source_controls.py"
  - "app/wizard_widgets_gtk.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:48:02Z"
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

Behaviour-neutral UI fixes before tomorrow's live run: the Test report in the capture-source control becomes a read-only multi-line box (Qt), the capture method is shown through locale keys in both front ends, the wizard welcome text describes the screen source, the wizard step and page are named 'Translation services' like Settings, and the GTK wizard summary stops hard-coding English.

## Acceptance Criteria

1. app/capture_source_qt.py shows the Test report in a read-only QTextEdit (min 96px, max about 170px) and existing report-text tests stay green. 2. Both app/capture_source_qt.py and app/capture_source_gtk.py render describe_backend() through ocr.method.* keys; a test parameterised over both modules goes red when the English literal reaches the widget (negative scenario: RU interface showing 'direct screen capture'). 3. wizard.welcome.desc in en/ru/es describes the screen source with no Blizzard or safety claims. 4. wizard.steps and wizard.api.title equal the Settings 'Translation services' wording in all three locales. 5. app/setup_wizard_gtk.py summary uses tr() keys without growing the file. 6. test_i18n_completeness, test_settings_layout, test_ocr_qt, test_ui_language_guess and the new test pass; full suite has only the 6 known failures.

## Plan

## Rollback

git revert of the one commit that carries these edits; no data or config shape changes

## Journal

- 2026-12-06T21:28:15Z [implementation] — Edits in place: capture_source_qt.py report is a read-only QTextEdit (min 116, max 170; reviewer's none-chat report measures 104px of document so 96 scrolled); app/capture_method.py maps describe_backend() through ocr.method.* (new keys in en/ru/es); GTK control uses it; wizard.welcome.desc, wizard.steps, wizard.api.title updated in three locales; setup_wizard_gtk._refresh_summary uses tr() keys, file 512 lines (was 515). Writing the parameterised Qt/GTK test next.
- 2026-12-06T21:32:13Z [implementation] — Report box is now _ReportBox(QTextEdit): read-only, hidden until a report, height follows its text within 96-170px (a plain min/max box stood 170px tall empty and pushed the memory option below the fold). New tests/test_capture_source_controls.py: 13 tests (method line parameterised over qt/gtk via a stand-in gi, three sessions x three languages, report box on wizard and settings). Scoped run: 175 passed, 1 failed = test_i18n_completeness[settings] on 'BabelChat 3.5.0-beta.1' from the other agent's version bump (the _NOT_LANGUAGE regex allows numeric versions only). Ruff check/format clean; after-shots in d:/tmp/babelchat-ux-shots/after/.
- 2026-12-06T21:33:06Z [implementation] — Full suite: 7 failed, 1449 passed, 3 skipped. Failures: 5 test_documentation_facts (known), test_changelog::test_the_current_version_is_the_newest_entry and test_i18n_completeness[settings] ('BabelChat 3.5.0-beta.1'), both from the concurrent version bump. Nothing from this task. Not committed; GTK edits are code-only (py_compile + stand-in test), not rendered.
- 2026-12-06T21:57:14Z [implementation] — AC verified: all criteria [ok]. tests/test_capture_source_controls.py (13 tests): the capture method is translated in Qt and GTK over three sessions and three languages, the report box shows a five-row report whole (screenshots in d:/tmp/babelchat-ux-shots/after/), stays hidden until a report exists and clears on repick. test_i18n_completeness, test_settings_layout, test_ocr_qt green. GTK changes are code-only. Committed in 4d5b39b.
- 2026-12-06T22:05:04Z [implementation] — Filesize: moved the four stateless widget builders (_title, _body, _dropdown, _dd_code) from setup_wizard_gtk.py into app/wizard_widgets_gtk.py as title_label, body_label, dropdown, dropdown_code; 30 call sites renamed. setup_wizard_gtk.py is now 483 lines (was 512). ruff check/format clean, py_compile ok; test_capture_source_controls + test_i18n_completeness: 51 passed.
- 2026-12-07T05:40:04Z [implementation] — AC-1: ✓ app/capture_source_qt.py shows the report in a read-only QTextEdit (_ReportBox, 96 to 170 px, hidden until a report). AC-2: ✓ negative: both app/capture_source_qt.py and app/capture_source_gtk.py render describe_backend() through ocr.method.* keys (app/capture_method.py); tests/test_capture_source_controls.py goes red when the English literal reaches the widget, parameterised over both modules. AC-3: ✓ wizard.welcome.desc in en, ru, es describes the screen source with no Blizzard or safety claims. AC-4: ✓ wizard.steps and wizard.api.title equal the Settings wording in the three locales. AC-5: ✓ app/setup_wizard_gtk.py summary uses tr() keys; the file is 483 lines with the widget builders in app/wizard_widgets_gtk.py. AC-6: ✓ test_i18n_completeness, test_settings_layout, test_ocr_qt, test_ui_language_guess green; full lane at HEAD: 1454 passed, 6 skipped, 0 failed. Commits 4d5b39b and 51f53be. GTK changes are code-only, not rendered at run time.
- 2026-12-07T05:40:06Z [implementation] — Root cause (missing-validation): the report went into a one-line label, the capture method reached the widget as an English literal from describe_backend(), and the GTK summary held English strings, with no test reading the text of either front end. Prevention: tests/test_capture_source_controls.py reads the method line in Qt and GTK through one parameterised test, and test_i18n_completeness covers the new keys.
- 2026-12-07T05:40:08Z [implementation] — Dead end: a plain min/max report box stood 170 px tall while empty and pushed the memory option below the fold; replaced by _ReportBox, which stays hidden until a report and sizes to its text.
- 2026-12-07T05:47:50Z [implementation] — NO-DEAD-END for the red verify runs 266 and 286: both are tests/test_documentation_facts.py reading the CLAUDE.md TAUSIK generates, fixed in doc-facts-follow-generated-claude-md (85a1a8a). The one dead end of this task is recorded with the dead-end command. Verify run #299: full lane green.
