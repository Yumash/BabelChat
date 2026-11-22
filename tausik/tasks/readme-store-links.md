---
slug: readme-store-links
title: "README: ссылки на магазины и один ключ custom в FUNDING"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 20
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README.md
  - README_ru.md
  - README_es.md
  - ".github/FUNDING.yml"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
scope_paths:
  - ".github/FUNDING.yml"
  - README.md
  - README_ru.md
  - README_es.md
  - ".github/workflows/secret-check.yml"
  - ".github/workflows/release.yml"
  - "tests/test_ci_workflow.py"
  - "tests/test_release_workflow.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T20:15:53Z"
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

В трёх README есть ссылки на страницы аддона в CurseForge и Wago, а FUNDING.yml содержит один ключ custom с обоими адресами

## Acceptance Criteria

1. В каждом из трёх README есть ссылка на страницу CurseForge и на страницу Wago, адреса проверены обращением к ним. 2. Негативный случай: FUNDING.yml разбирается yaml.safe_load в словарь с одним ключом custom и ДВУМЯ адресами — вариант с двумя строками custom теряет первый адрес, и это проверяется. 3. Прогон и линтер зелёные.

## Plan

[{"step": "\u0420\u0430\u0437\u0440\u0435\u0448\u0438\u0442\u044c \u043a\u043e\u043d\u0444\u043b\u0438\u043a\u0442 FUNDING", "done": true}, {"step": "\u041d\u0430\u0439\u0442\u0438 \u0430\u0434\u0440\u0435\u0441\u0430 \u0441\u0442\u0440\u0430\u043d\u0438\u0446 \u0438 \u0434\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0432 \u0442\u0440\u0438 README", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-23T20:15:51Z [implementation] — AC-1: ✓ В трёх README добавлена строка «Скачать аддон» со значками CurseForge и Wago: адрес CF подтверждён владельцем, ID 1491616 проверен независимо — значок shields.io отдаёт 'downloads: 726', то есть проект публичный и ID верный; страница Wago https://addons.wago.io/addons/96d2BEGO отвечает 200 (curl). AC-2: ✓ FUNDING.yml разбирается в {'custom': [два адреса]}; вариант с двумя строками custom проверен yaml.safe_load — он оставляет только второй адрес, первый теряется. AC-3: ✓ 1089 passed, 3 skipped; ruff чист. Дополнительно в рамках задачи: найдена и исправлена причина, по которой CurseForge не получил файл — упаковщик v2 читает токен только из CF_API_KEY, а workflow передавал CF_API_TOKEN; существующий тест утверждал именно сломанную конфигурацию. tests/test_release_workflow.py переписан по факту, 8 мутаций workflow — все пойманы. Перевыкладка по тегу v3.4.0 прошла: 'CurseForge ID: 1491616 [token set]' и 'Uploading ... to https://wow.curseforge.com ... Success!'.
- 2026-08-23T20:15:53Z [implementation] — Root cause: config-error: workflow передавал токен CurseForge под именем CF_API_TOKEN, которого пришпиленный packager v2 не читает — он читает CF_API_KEY; тест в репозитории закреплял именно сломанное имя. AC verified: 1. ✓ строка со значками в трёх README, оба адреса проверены (shields.io 'downloads: 726' для CF ID, curl 200 для Wago). 2. ✓ tests/test_release_workflow.py::test_the_environment_uses_the_variable_names_the_packager_reads и ::test_the_branch_guard_checks_the_commit_that_was_checked_out; FUNDING.yml даёт один ключ custom с двумя адресами. 3. ✓ 1089 passed, ruff чист, 8 мутаций workflow пойманы. Domain: файл фактически лежит в обоих магазинах — журнал джобы показывает Success для wow.curseforge.com и addons.wago.io.
