---
slug: docs-tests-without-claude-md
title: "Тесты документации падают в CI: CLAUDE.md не в репозитории"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "tests/test_documentation_facts.py"
scope_paths:
  - "tests/*"
  - CLAUDE.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T18:36:50Z"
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

Проверки документации проходят и там, где CLAUDE.md есть, и там, где его нет, а пропуск виден, а не молчалив

## Acceptance Criteria

1. Прогон без CLAUDE.md зелёный, пропуски видны с причиной. 2. Проверки README выполняются в обоих случаях, потому что README в репозитории есть. 3. Ошибка при отсутствии файла больше не роняет прогон, что проверяется запуском без него.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T18:36:49Z [implementation] — AC-1: ✓ Прогон без файла проверен: удалил CLAUDE.md, запустил с -rs — 7 passed, 4 skipped, причина напечатана в каждом пропуске. AC-2: ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces и оба параметризованных ::test_no_readme_* выполняются в обоих случаях, README в репозитории есть. AC-3: ✓ Ошибка при отсутствии файла больше не роняет прогон — до правки CI дал 5 failed с FileNotFoundError на D:\a\BabelChat\BabelChat\CLAUDE.md, после правки те же пять стали четырьмя пропусками и одной выполняемой проверкой README. Domain: CLAUDE.md перечислен в .gitignore рядом с .claude/ и .tausik/ — это локальный файл инструментов, а не забытый add.
