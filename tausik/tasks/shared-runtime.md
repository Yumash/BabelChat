---
slug: shared-runtime
title: "β1 Общие настройки и состояние двух интерфейсов"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: null
defect_of: null
scope: "app,tests,docs"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on:
  - live-provider-switch
completed_at: "2026-12-26T22:26:10Z"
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

Вынести общую логику настроек, состояния и диагностики, инвентаризировать старые пути

## Acceptance Criteria

Сценарии включения и смены настроек совпадают Qt и GTK. Общий слой не импортирует GUI. Для watcher и старых конфигов документировать решение и исключить скрытый запуск.

## Plan

[{"step": "\u0412\u044b\u043d\u0435\u0441\u0442\u0438 \u043e\u0431\u0449\u0443\u044e \u043b\u043e\u0433\u0438\u043a\u0443 \u043d\u0430\u0441\u0442\u0440\u043e\u0435\u043a, \u0441\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u044f \u0438 \u0434\u0438\u0430\u0433\u043d\u043e\u0441\u0442\u0438\u043a\u0438, \u0438\u043d\u0432\u0435\u043d\u0442\u0430\u0440\u0438\u0437\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0441\u0442\u0430\u0440\u044b\u0435 \u043f\u0443\u0442\u0438", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u0421\u0446\u0435\u043d\u0430\u0440\u0438\u0438 \u0432\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f \u0438 \u0441\u043c\u0435\u043d\u044b \u043d\u0430\u0441\u0442\u0440\u043e\u0435\u043a \u0441\u043e\u0432\u043f\u0430\u0434\u0430\u044e\u0442 Qt \u0438 GTK. \u041e\u0431\u0449\u0438\u0439 \u0441\u043b\u043e\u0439 \u043d\u0435 \u0438\u043c\u043f\u043e\u0440\u0442\u0438\u0440\u0443\u0435\u0442 GUI. \u0414\u043b\u044f watcher \u0438 \u0441\u0442\u0430\u0440\u044b\u0445 \u043a\u043e\u043d\u0444\u0438\u0433\u043e\u0432 \u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0440\u0435\u0448\u0435\u043d\u0438\u0435 \u0438 \u0438\u0441\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u0441\u043a\u0440\u044b\u0442\u044b\u0439 \u0437\u0430\u043f\u0443\u0441\u043a.", "done": false}]

## Rollback

## Journal
