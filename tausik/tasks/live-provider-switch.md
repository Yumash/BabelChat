---
slug: live-provider-switch
title: "α5 Обновлять переводчики и язык ответа"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: null
defect_of: translator-provider-registry
scope: "app,tests"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:26:13Z"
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

Применять провайдера и ключ сразу для входящих и ответов в Qt и GTK

## Acceptance Criteria

После сохранения новые запросы идут через новый клиент. Не запускать отложенные старые запросы и не отображать устаревшие ответы. Проверить удаление ключа и смену языка.

## Plan

[{"step": "\u041f\u0440\u0438\u043c\u0435\u043d\u044f\u0442\u044c \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430 \u0438 \u043a\u043b\u044e\u0447 \u0441\u0440\u0430\u0437\u0443 \u0434\u043b\u044f \u0432\u0445\u043e\u0434\u044f\u0449\u0438\u0445 \u0438 \u043e\u0442\u0432\u0435\u0442\u043e\u0432 \u0432 Qt \u0438 GTK", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u041f\u043e\u0441\u043b\u0435 \u0441\u043e\u0445\u0440\u0430\u043d\u0435\u043d\u0438\u044f \u043d\u043e\u0432\u044b\u0435 \u0437\u0430\u043f\u0440\u043e\u0441\u044b \u0438\u0434\u0443\u0442 \u0447\u0435\u0440\u0435\u0437 \u043d\u043e\u0432\u044b\u0439 \u043a\u043b\u0438\u0435\u043d\u0442. \u041d\u0435 \u0437\u0430\u043f\u0443\u0441\u043a\u0430\u0442\u044c \u043e\u0442\u043b\u043e\u0436\u0435\u043d\u043d\u044b\u0435 \u0441\u0442\u0430\u0440\u044b\u0435 \u0437\u0430\u043f\u0440\u043e\u0441\u044b \u0438 \u043d\u0435 \u043e\u0442\u043e\u0431\u0440\u0430\u0436\u0430\u0442\u044c \u0443\u0441\u0442\u0430\u0440\u0435\u0432\u0448\u0438\u0435 \u043e\u0442\u0432\u0435\u0442\u044b. \u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0443\u0434\u0430\u043b\u0435\u043d\u0438\u0435 \u043a\u043b\u044e\u0447\u0430 \u0438 \u0441\u043c\u0435\u043d\u0443 \u044f\u0437\u044b\u043a\u0430.", "done": false}]

## Rollback

## Journal
