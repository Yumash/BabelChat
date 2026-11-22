---
slug: store-ru-gender
title: "Согласование рода после замены слова в русском тексте"
status: done
epic: null
story: null
complexity: simple
role: tech-writer
stack: python
tier: trivial
call_budget: 6
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - store-description.md
scope_paths:
  - store-description.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-24T07:32:02Z"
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

В русской половине store-description нет рассогласования рода, внесённого заменой «приложение» на «компаньон»

## Acceptance Criteria

1. «Компаньон лежит на GitHub. Оно читает» исправлено на согласованное. 2. Негативный случай: поиск по всей русской половине не находит других мест, где рядом со словом «компаньон» стоит форма среднего рода. 3. Прогон зелёный.

## Plan

[{"step": "\u041d\u0430\u0439\u0442\u0438 \u0438 \u0438\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-24T07:32:01Z [implementation] — AC-1: ✓ «Оно читает» → «Он читает» после слова «Компаньон». AC-2: ✓ негативная проверка регулярным выражением по всей русской половине: форм среднего рода рядом со словом «компаньон» больше нет. AC-3: ✓ 1089 passed, 3 skipped.
- 2026-08-24T07:32:02Z [implementation] — Root cause: other: замена существительного по всему тексту не тронула зависимое местоимение. AC verified: 1. ✓ строка исправлена. 2. ✓ поиск по регулярному выражению не находит других случаев. 3. ✓ 1089 passed. Domain: текст читается вслух без спотыкания на первой же фразе абзаца.
