---
slug: wizard-language-defaults
title: "Мастер перетирает выбор языков и оставляет английский непереведённым"
status: planning
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: null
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

Мастер навязывает «Мой язык = English, цель = Русский» и перезаписывает это при каждом заходе на страницу (app/setup_wizard.py:456-473); с «Мой язык = English» английские строки не переводятся. Определить смысл «Мой язык» и значения по умолчанию, убрать перезапись.

## Acceptance Criteria

1. Повторный заход на страницу языка не перезаписывает выбор пользователя. 2. Для русского интерфейса английский чат переводится. 3. НЕГАТИВНЫЙ СЛУЧАЙ: выбор, сделанный вручную, сохраняется после перезапуска мастера; страница не шире своего содержимого (test_settings_layout).

## Plan

## Rollback

## Journal
