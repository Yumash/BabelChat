---
slug: funding-links
title: "Ссылки на донат: только свои, без OpenCollective"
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
  - ".github/FUNDING.yml"
  - README.md
  - README_ru.md
  - README_es.md
scope_paths:
  - ".github/FUNDING.yml"
  - README.md
  - README_ru.md
  - README_es.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T19:46:34Z"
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

FUNDING.yml перечисляет только два собственных адреса, и ни один документ не обещает донат там, где его нет

## Acceptance Criteria

1. .github/FUNDING.yml содержит только ключ custom с двумя адресами: yumatech.ru/donate и pay.cloudtips.ru/p/ea5537e6. 2. Негативный случай: ни в одном отслеживаемом файле не осталось строки OpenCollective — проверено поиском по дереву после правки. 3. Значок в трёх README называет то, что за ссылкой есть на самом деле.

## Plan

[{"step": "\u041f\u0435\u0440\u0435\u043f\u0438\u0441\u0430\u0442\u044c FUNDING.yml", "done": true}, {"step": "\u041f\u043e\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u0437\u043d\u0430\u0447\u043e\u043a \u0432 \u0442\u0440\u0451\u0445 README", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-23T19:46:24Z [implementation] — AC-1: ✓ .github/FUNDING.yml разобран yaml.safe_load — единственный ключ custom, в нём ровно два адреса: yumatech.ru/donate и pay.cloudtips.ru/p/ea5537e6. AC-2: ✓ негативная проверка: grep -rin 'opencollective|open_collective' по .md и .yml всего дерева даёт пусто. AC-3: ✓ значок во всех трёх README теперь 'Donate-USDT | Card' вместо 'USDT | OpenCollective' — за ссылкой yumatech.ru/donate и карта через cloudtips, обещание совпадает с содержимым. Прогон 1088 passed, ruff чист.
- 2026-08-23T19:46:34Z [implementation] — Root cause: documentation: значок и файл финансирования называли площадку, где донат не настроен. AC verified: 1. ✓ yaml.safe_load даёт {'custom': [два адреса]}. 2. ✓ grep по всему дереву: OpenCollective не встречается. 3. ✓ значок 'USDT | Card' в трёх README. Domain: обе ссылки ведут на действующие страницы приёма — yumatech.ru/donate и cloudtips, тот же адрес, что зашит в панель «О дополнении» и в приложение.
