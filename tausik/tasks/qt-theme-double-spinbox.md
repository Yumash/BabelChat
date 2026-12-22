---
slug: qt-theme-double-spinbox
title: "Тёмная тема: поле интервала OCR (QDoubleSpinBox) рисуется светлой полосой"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: null
call_budget: null
defect_of: screen-transport-spike
scope: "app/qt_theme.py"
scope_exclude: "tests/test_qt_theme_paints.py, app/capture_source_qt.py"
relevant_files:
  - "app/qt_theme.py"
  - "tests/test_qt_theme_paints.py"
scope_paths:
  - "app/qt_theme.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T22:05:25Z"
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

tests/test_qt_theme_paints.py падает на вкладке Основные настроек: полоса 84 световых пикселя при лимите 60. Ветка добавила в CaptureSourceWidget счётчик интервала OCR на QDoubleSpinBox, а таблица стилей app/qt_theme.py красит только QLineEdit и QSpinBox. Счётчик берёт цвет из системной палитры и на светлой палитре рисуется световым пятном в тёмной теме. Дописать QDoubleSpinBox в правила темы, лимит теста не трогать.

## Acceptance Criteria

1. tests/test_qt_theme_paints.py::test_no_settings_tab_paints_a_light_page[general] зелёный: счётчик интервала на вкладке Основные не даёт горизонтальной полосы светлых пикселей длиннее 60. 2. НЕГАТИВНЫЙ СЦЕНАРИЙ: остальные вкладки и страницы мастера остаются без полос (файл теста целиком зелёный), а порог LIGHT и лимит BAR в тесте не менялись. 3. Правка в теме, а не в тесте: QDoubleSpinBox красится теми же цветами, что и QSpinBox, в обычном состоянии и при фокусе.

## Plan

[{"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c QDoubleSpinBox \u0432 \u043f\u0440\u0430\u0432\u0438\u043b\u0430 \u0442\u0435\u043c\u044b", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c tests/test_qt_theme_paints.py", "done": true}]

## Rollback

git checkout dea679a -- app/qt_theme.py

## Journal

- 2026-12-06T20:56:06Z [implementation] — Root cause: the branch added a QDoubleSpinBox (OCR read interval, app/capture_source_qt.py:112) and app/qt_theme.py styled only QLineEdit and QSpinBox, so the spin box painted from the light system palette. Fixed in app/qt_theme.py: QDoubleSpinBox added to both rules. tests/test_qt_theme_paints.py: 13 passed (was 1 failed on [general]); LIGHT and BAR untouched.
- 2026-12-06T21:55:02Z [implementation] — AC verified: 1. [ok] 2. [ok] 3. [ok] tests/test_qt_theme_paints.py 13 passed (was 1 failed on the general tab); LIGHT and BAR unchanged. Committed in ff28372.
- 2026-12-06T22:03:59Z [implementation] — NO-DEAD-END: the only red verify run was test_dedupe, which had no baseline on the branch until main was merged in 1f7e913; the fix itself worked the first time and its test went from red to green.
- 2026-12-06T22:05:17Z [implementation] — AC verified: 1. ✓ 2. ✓ 3. ✓ tests/test_qt_theme_paints.py 13 passed, was 1 failed on the general tab; LIGHT and BAR unchanged; verify run #271 green. NO-DEAD-END: the only red run was the test_dedupe baseline missing on the branch before main was merged.
