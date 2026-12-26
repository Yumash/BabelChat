---
slug: session-history
title: "3.6 История и повторный перевод"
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
depends_on:
  - quick-replies
completed_at: "2026-12-26T22:26:06Z"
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

Дать доступ к оригиналу, копированию, термину, ответу и явному выбору другого провайдера

## Acceptance Criteria

Повторный перевод обходит старый кэш по запросу. История ограничена и не сохраняется на диск. Проверить очистку и ошибку сети.

## Plan

[{"step": "\u0414\u0430\u0442\u044c \u0434\u043e\u0441\u0442\u0443\u043f \u043a \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u0443, \u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044e, \u0442\u0435\u0440\u043c\u0438\u043d\u0443, \u043e\u0442\u0432\u0435\u0442\u0443 \u0438 \u044f\u0432\u043d\u043e\u043c\u0443 \u0432\u044b\u0431\u043e\u0440\u0443 \u0434\u0440\u0443\u0433\u043e\u0433\u043e \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u041f\u043e\u0432\u0442\u043e\u0440\u043d\u044b\u0439 \u043f\u0435\u0440\u0435\u0432\u043e\u0434 \u043e\u0431\u0445\u043e\u0434\u0438\u0442 \u0441\u0442\u0430\u0440\u044b\u0439 \u043a\u044d\u0448 \u043f\u043e \u0437\u0430\u043f\u0440\u043e\u0441\u0443. \u0418\u0441\u0442\u043e\u0440\u0438\u044f \u043e\u0433\u0440\u0430\u043d\u0438\u0447\u0435\u043d\u0430 \u0438 \u043d\u0435 \u0441\u043e\u0445\u0440\u0430\u043d\u044f\u0435\u0442\u0441\u044f \u043d\u0430 \u0434\u0438\u0441\u043a. \u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043e\u0447\u0438\u0441\u0442\u043a\u0443 \u0438 \u043e\u0448\u0438\u0431\u043a\u0443 \u0441\u0435\u0442\u0438.", "done": false}]

## Rollback

## Journal
