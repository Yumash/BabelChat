---
slug: raid-phrasebook
title: "3.6 Локальные команды боя"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: null
defect_of: null
scope: "app,tests"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:26:08Z"
resolution: obsolete
resolution_reason: "Объединено в alpha5 по решению владельца. Отдельный этап отменён. Реализация и проверки в alpha5, живые сценарии перенесены в stable-350-acceptance и ocr-replay-corpus."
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

Переводить команды групп и рейдов с числами, отрицаниями и контекстом

## Acceptance Criteria

Проверить pull и dont pull, kick next, stack, spread, wipe и числа. P95 локального этапа <=100 мс. Не обращаться в сеть для известных команд.

## Plan

[{"step": "\u041f\u0435\u0440\u0435\u0432\u043e\u0434\u0438\u0442\u044c \u043a\u043e\u043c\u0430\u043d\u0434\u044b \u0433\u0440\u0443\u043f\u043f \u0438 \u0440\u0435\u0439\u0434\u043e\u0432 \u0441 \u0447\u0438\u0441\u043b\u0430\u043c\u0438, \u043e\u0442\u0440\u0438\u0446\u0430\u043d\u0438\u044f\u043c\u0438 \u0438 \u043a\u043e\u043d\u0442\u0435\u043a\u0441\u0442\u043e\u043c", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c pull \u0438 dont pull, kick next, stack, spread, wipe \u0438 \u0447\u0438\u0441\u043b\u0430. P95 \u043b\u043e\u043a\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u044d\u0442\u0430\u043f\u0430 <=100 \u043c\u0441. \u041d\u0435 \u043e\u0431\u0440\u0430\u0449\u0430\u0442\u044c\u0441\u044f \u0432 \u0441\u0435\u0442\u044c \u0434\u043b\u044f \u0438\u0437\u0432\u0435\u0441\u0442\u043d\u044b\u0445 \u043a\u043e\u043c\u0430\u043d\u0434.", "done": false}]

## Rollback

## Journal
