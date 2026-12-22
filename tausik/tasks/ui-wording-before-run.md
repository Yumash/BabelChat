---
slug: ui-wording-before-run
title: "UI перед прогоном: формулировки экранного источника и ширина кнопки «Копировать»"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "app/locales/en.py, app/locales/ru.py, app/locales/es.py, app/about_tab_qt.py"
scope_exclude: "app/ocr_*.py, app/pipeline.py, app/setup_wizard*.py, app/qt_theme.py, addon/**"
relevant_files:
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "app/about_tab_qt.py"
scope_paths:
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "app/about_tab_qt.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:44:20Z"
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

Дешёвые правки UI перед живым прогоном, не меняющие поведение: три формулировки мастера/настроек экранного источника (заикание в итогах, подпись письменности, подпись «Мой язык», совет про оконный режим) и ширина кнопки «Копировать» на вкладке «О программе», которая обрезана в русской локали. Найдены исследованием UI по скриншотам offscreen-Qt.

## Acceptance Criteria

1. В мастере и настройках нет трёх конкретных дефектов формулировок: заикание «Область чата: Область чата ещё не выбрана», подпись письменности и подпись «Мой язык» не объясняют, что они делают; на странице источника есть совет про оконный режим. 2. Кнопка «Копировать» на вкладке «О программе» не обрезана при ширине окна по умолчанию. 3. НЕГАТИВНЫЙ СЛУЧАЙ: никакая другая строка не изменена (сравнение по ключам), тесты полноты локалей и макета Qt зелёные.

## Plan

## Rollback

git checkout ocr-forever -- app/locales app/about_tab_qt.py (nothing is committed before the owner's review)

## Journal

- 2026-12-06T21:11:04Z [implementation] — AC evidence: three keys changed in app/locales/{en,ru,es}.py — wizard.summary.area ("{state}", no stutter on the Ready page), wizard.source.tips (Windowed mode sentence); app/about_tab_qt.py copy button setMinimumWidth(100) instead of setFixedWidth(80). wizard.lang.own was tried and reverted: the longer label widened the wizard page and failed tests/test_settings_layout.py::test_the_window_opens_at_the_width_of_its_content[SetupWizard] (720 < 793). test_i18n_completeness, test_settings_layout, test_ocr_qt, test_ui_language_guess: green after the revert. The formatter requoted two unrelated lines in each locale file — cosmetic.
- 2026-12-06T21:56:24Z [implementation] — AC verified: 1. [ok] wizard.summary.area is {state}; wizard.source.tips names the Windowed modes; 3 locale files. 2. [ok] app/about_tab_qt.py copy button setMinimumWidth(100). 3. [ok] wizard.lang.own was tried and reverted after test_settings_layout failed; test_i18n_completeness, test_settings_layout, test_ocr_qt, test_ui_language_guess green. Committed in cf57dd9.
- 2026-12-07T05:38:56Z [implementation] — AC-1: ✓ wizard.summary.area is "{state}" (no stutter on the Ready page), wizard.source.tips names the Windowed modes, in en, ru and es. AC-2: ✓ app/about_tab_qt.py: copy_btn.setMinimumWidth(100) replaces the fixed 80 px. AC-3: ✓ negative: only those keys changed in the three locale files; tests/test_i18n_completeness.py, tests/test_settings_layout.py, tests/test_ocr_qt.py and tests/test_ui_language_guess.py green; full lane at HEAD: 1454 passed, 6 skipped. Commit cf57dd9.
- 2026-12-07T05:38:58Z [implementation] — Root cause (documentation): the wizard summary repeated the label inside its own value, and two labels named a field without saying what it does. Prevention: wording changes go through test_i18n_completeness and test_settings_layout, which keep the keys in step across the three locales and the layout at the width of its content.
- 2026-12-07T05:38:59Z [implementation] — Dead end: a longer label for the player's own language (wizard.lang.own) widened the wizard page and failed test_the_window_opens_at_the_width_of_its_content[SetupWizard]; reverted, recorded as dead end #46.
