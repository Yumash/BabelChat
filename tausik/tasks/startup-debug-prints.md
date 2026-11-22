---
slug: startup-debug-prints
title: "Убрать отладочные print из точки входа"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: trivial
call_budget: 10
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/main.py"
  - "tests/test_no_debug_prints.py"
scope_paths:
  - "app/main.py"
  - "tests/test_no_debug_prints.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T19:02:01Z"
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

В релизной точке входа нет строк print("DEBUG: ..."); то, что стоило записывать, пишется в журнал

## Acceptance Criteria

1. В app/ не осталось ни одного print с префиксом DEBUG — проверяется тестом, который читает исходники. 2. Негативный случай: тест падает, если такой print вернуть в любой модуль app/. 3. Прогон и линтер зелёные.

## Plan

[{"step": "\u0422\u0435\u0441\u0442 \u043d\u0430 \u043e\u0442\u0441\u0443\u0442\u0441\u0442\u0432\u0438\u0435 \u043e\u0442\u043b\u0430\u0434\u043e\u0447\u043d\u044b\u0445 print", "done": true}, {"step": "\u0423\u0431\u0440\u0430\u0442\u044c print \u0438\u0437 main", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-23T19:01:58Z [implementation] — AC-1: ✓ tests/test_no_debug_prints.py параметризован по всем модулям app/ (63 файла) и зелёный — print с DEBUG не осталось. AC-2: ✓ негативный случай проверен вживую: до правки тест падал именно на main.py со строками 371 и 382; test_the_scan_can_actually_see_a_print держит сам парсер честным. AC-3: ✓ 1082 passed, 3 skipped; ruff чист.
- 2026-08-23T19:02:01Z [implementation] — Root cause: other: отладочные строки остались в релизной точке входа, потому что их отсутствие ничем не проверялось. AC verified: 1. Тест по всем модулям app/ зелёный. 2. До правки тест падал на main.py:371,382 — негативный случай наблюдался. 3. 1082 passed, ruff чист.
