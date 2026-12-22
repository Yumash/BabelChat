---
slug: overlay-names-the-screen-problem
title: "Оверлей называет проблему экранного источника текстом"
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

Оверлей показывает все проблемы экранного источника одним значком «WoW: ?» 9px, пояснение только в подсказке (app/overlay.py:383-407, overlay_chrome.py:70-72). Вывести проблему текстом в пустой области чата и называть по источнику.

## Acceptance Criteria

1. При проблеме экранного источника в оверлее читается строка с названием проблемы по источнику (не «WoW: ?»), в Qt и GTK. 2. НЕГАТИВНЫЙ СЛУЧАЙ: когда источник исправен, строки проблемы нет; проверка параметризована по обоим модулям.

## Plan

## Rollback

## Journal
