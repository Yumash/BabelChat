---
slug: ocr-script-in-wizard-and-cyrillic
title: "Экранный источник: письменность в мастере, кириллица и системные строки"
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

Три средних дефекта экранного источника: письменность модели есть только в настройках и следует за «Мой язык» (по умолчанию английская модель); кириллица моделями default/latin читается как мусор и приклеивается к прошлому сообщению (ocr_parse.py frame_from_lines); системные строки распознаются только на EN/RU/ES (ocr_vocabulary.py).

## Acceptance Criteria

1. Письменность чата выбирается в мастере на странице источника. 2. Кириллица читается корректной моделью и не приклеивается к предыдущему сообщению. 3. НЕГАТИВНЫЙ СЛУЧАЙ: латинский чат читается как раньше; строка-мусор не меняет предыдущее сообщение (тест на обоих моделях).

## Plan

## Rollback

## Journal
