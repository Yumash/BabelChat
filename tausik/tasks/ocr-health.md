---
slug: ocr-health
title: "β1 Диагностика доставки"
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
  - ocr-replay-corpus
  - overlay-names-the-screen-problem
  - shared-runtime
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

Показать состояние захвата, OCR, провайдера, задержки и счётчики за пять минут

## Acceptance Criteria

Различить пустой кадр, свой язык, дубль, ошибку и перегрузку с подсказками. Не сохранять текст в статистике. Сверить счётчики с повтором кадров.

## Plan

[{"step": "\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0441\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u0437\u0430\u0445\u0432\u0430\u0442\u0430, OCR, \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430, \u0437\u0430\u0434\u0435\u0440\u0436\u043a\u0438 \u0438 \u0441\u0447\u0451\u0442\u0447\u0438\u043a\u0438 \u0437\u0430 \u043f\u044f\u0442\u044c \u043c\u0438\u043d\u0443\u0442", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u0420\u0430\u0437\u043b\u0438\u0447\u0438\u0442\u044c \u043f\u0443\u0441\u0442\u043e\u0439 \u043a\u0430\u0434\u0440, \u0441\u0432\u043e\u0439 \u044f\u0437\u044b\u043a, \u0434\u0443\u0431\u043b\u044c, \u043e\u0448\u0438\u0431\u043a\u0443 \u0438 \u043f\u0435\u0440\u0435\u0433\u0440\u0443\u0437\u043a\u0443 \u0441 \u043f\u043e\u0434\u0441\u043a\u0430\u0437\u043a\u0430\u043c\u0438. \u041d\u0435 \u0441\u043e\u0445\u0440\u0430\u043d\u044f\u0442\u044c \u0442\u0435\u043a\u0441\u0442 \u0432 \u0441\u0442\u0430\u0442\u0438\u0441\u0442\u0438\u043a\u0435. \u0421\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0447\u0451\u0442\u0447\u0438\u043a\u0438 \u0441 \u043f\u043e\u0432\u0442\u043e\u0440\u043e\u043c \u043a\u0430\u0434\u0440\u043e\u0432.", "done": false}]

## Rollback

## Journal
