---
slug: detector-language-set
title: "Определитель языка грузит все 75 языков дважды"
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
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "app/detector.py"
  - "tests/test_detector_languages.py"
scope_paths:
  - "app/*.py"
  - "tests/*"
  - "CHANGELOG*.md"
  - ".github/workflows/ci.yml"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T14:32:49Z"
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

Компаньон занимает разумную память и стартует быстро: определитель строится по набору языков, который приложение реально умеет, а не по всем сразу

## Acceptance Criteria

1. Замер до и после: сколько памяти и секунд старта стоит полный набор языков против сокращённого. 2. Сокращение не ломает определение: языки, которые приложение умеет переводить, определяются по-прежнему. 3. Ошибка при неизвестном языке: текст на языке вне набора не выдаётся за свой и уходит на автоопределение переводчику, а не отбрасывается. 4. Тест падает, если набор снова заменят на все языки.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T14:32:37Z [implementation] — AC-1: ✓ Замер: все 75 языков — 862 МБ и 5,8 с на один детектор; двадцать — 305 МБ и 1,8 с. Приложение строит два, поэтому в работе было 1133 МБ, стало 517 МБ, а сборка обоих детекторов заняла 2,8 с вместо примерно двенадцати. AC-2: ✓ tests/test_detector_languages.py::test_every_language_the_app_translates_is_loaded, ::test_the_cyrillic_neighbours_are_loaded, ::test_the_languages_that_matter_are_still_recognised[english|german|french|spanish|russian_is_own]. AC-3: ✓ Ошибка при неизвестном языке: ::test_a_language_outside_the_list_is_handed_on_rather_than_guessed — финский не выдаётся за русский и не отбрасывается, а уходит на автоопределение. AC-4: ✓ ::test_nothing_builds_from_every_language проверяет отсутствие from_all_languages и что оба детектора берут один список. Domain: замерено на настоящем приложении, а не на тесте — процесс BabelChat.exe держит 517 МБ вместо 1133.
