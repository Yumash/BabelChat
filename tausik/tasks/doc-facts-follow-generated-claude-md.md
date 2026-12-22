---
slug: doc-facts-follow-generated-claude-md
title: "Пять тестов tests/test_documentation_facts.py читают рукописный CLAUDE.md, а TAUSIK 1.17.0 файл генерирует"
status: done
epic: null
story: null
complexity: simple
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: "tests/test_documentation_facts.py"
scope_exclude: "CLAUDE.md, README*, app/, .tausik/"
relevant_files:
  - "tests/test_documentation_facts.py"
scope_paths:
  - "tests/test_documentation_facts.py"
  - "d:/tmp/docfacts-neg"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:33:50Z"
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

tests/test_documentation_facts.py проверяет факты рукописного CLAUDE.md (число тестов, раздел Module Map, число модулей, версия аддона, список тупиков). TAUSIK 1.17.0 перезаписывает файл своим шаблоном и хвостом памяти (маркер TAUSIK:GENERATED-SHA256 в первой строке), этих фактов в нём нет, поэтому 5 тестов падают локально и красят verify всех открытых задач. Подогнать тесты к сгенерированному формату: таблицу счётчиков строк искать по всему телу файла, когда раздела Module Map нет; факты рукописного файла проверять только там, где такой файл есть, иначе пропускать с причиной.

## Acceptance Criteria

1. pytest tests/test_documentation_facts.py локально, при сгенерированном CLAUDE.md: 0 failed; тесты числа модулей, версии аддона и списка тупиков пропущены с причиной, таблица счётчиков строк проверена по всему файлу. 2. Полный прогон tests -q в review-venv: 0 failed. 3. НЕГАТИВНЫЙ СЦЕНАРИЙ: в дереве с рукописным CLAUDE.md таблица счётчиков строк, неверное число модулей, отсутствующая версия аддона и отсутствие любого из трёх тупиков по-прежнему красят соответствующий тест; CLAUDE.md с числом тестов дальше 10% от MIN_TESTS красит первый тест. 4. На машине без CLAUDE.md все проверки файла пропускаются, как раньше (CI).

## Plan

## Rollback

git revert of the single commit; the file is the only change

## Journal

- 2026-12-07T05:32:25Z [implementation] — tests/test_documentation_facts.py: hand_written_claude_md() returns the text only when the first line carries no TAUSIK:GENERATED-SHA256 mark; module count, addon version and dead-end list use the hand_written skip; the line-count table is searched in the Module Map section when there is one and in the whole body otherwise; the test-count check reads CLAUDE.md only when hand-written. ruff check and format clean.
- 2026-12-07T05:33:37Z [implementation] — AC verified: 1. [ok] tests/test_documentation_facts.py on the generated CLAUDE.md: 14 passed, 3 skipped, 0 failed; skipped are the module count, the addon version and the dead-end list, the line-count check ran over the whole body. 2. [ok] full suite in the review venv: 1454 passed, 6 skipped, 0 failed in 54.31 s. 3. [ok] negative run in d:/tmp/docfacts-neg/tree (scripts/negative.py): 8 mutations fail exactly their own test — counts inside the Module Map section, counts with no such heading, module count 53 against 54 files, a stale addon version, each of the three dead ends removed, test count 500 against MIN_TESTS; a file with the generated mark and a counts table: counts caught, 3 facts skipped. 4. [ok] no CLAUDE.md: 13 passed, 4 skipped. Committed in 85a1a8a.
- 2026-12-07T05:33:39Z [implementation] — Root cause (stale assumption): the five tests read facts of the hand-written CLAUDE.md. TAUSIK 1.17.0 update-claudemd replaces the whole file with its template and the tail of the project ledger, so the file states none of those facts, and three tests looked for a heading the generated file does not have.
- 2026-12-07T05:33:40Z [implementation] — NO-DEAD-END: no approach failed. The first edit was refused by the scope gate until the file was declared with task update --add-scope-paths; that is the gate working as designed.
