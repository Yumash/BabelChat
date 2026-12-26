---
slug: ocr-privacy
title: "α5 Ограничить передачу захваченного текста"
status: done
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: deep
call_budget: null
defect_of: null
scope: "app,tests,README.md,README_ru.md,docs"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on:
  - live-provider-switch
completed_at: "2026-12-26T22:26:11Z"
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

Привязать захват к игре где возможно и явно управлять отправкой лички и резервным провайдером

## Acceptance Criteria

Предупреждать до отправки и исправить README. При потере окна или монитора не отправлять чужой текст. Проверить уведомление, шепот, перенос строки и безопасный режим при отсутствии API окна.

## Plan

[{"step": "\u041f\u0440\u0438\u0432\u044f\u0437\u0430\u0442\u044c \u0437\u0430\u0445\u0432\u0430\u0442 \u043a \u0438\u0433\u0440\u0435 \u0433\u0434\u0435 \u0432\u043e\u0437\u043c\u043e\u0436\u043d\u043e \u0438 \u044f\u0432\u043d\u043e \u0443\u043f\u0440\u0430\u0432\u043b\u044f\u0442\u044c \u043e\u0442\u043f\u0440\u0430\u0432\u043a\u043e\u0439 \u043b\u0438\u0447\u043a\u0438 \u0438 \u0440\u0435\u0437\u0435\u0440\u0432\u043d\u044b\u043c \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u043e\u043c", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u041f\u0440\u0435\u0434\u0443\u043f\u0440\u0435\u0436\u0434\u0430\u0442\u044c \u0434\u043e \u043e\u0442\u043f\u0440\u0430\u0432\u043a\u0438 \u0438 \u0438\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c README. \u041f\u0440\u0438 \u043f\u043e\u0442\u0435\u0440\u0435 \u043e\u043a\u043d\u0430 \u0438\u043b\u0438 \u043c\u043e\u043d\u0438\u0442\u043e\u0440\u0430 \u043d\u0435 \u043e\u0442\u043f\u0440\u0430\u0432\u043b\u044f\u0442\u044c \u0447\u0443\u0436\u043e\u0439 \u0442\u0435\u043a\u0441\u0442. \u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0443\u0432\u0435\u0434\u043e\u043c\u043b\u0435\u043d\u0438\u0435, \u0448\u0435\u043f\u043e\u0442, \u043f\u0435\u0440\u0435\u043d\u043e\u0441 \u0441\u0442\u0440\u043e\u043a\u0438 \u0438 \u0431\u0435\u0437\u043e\u043f\u0430\u0441\u043d\u044b\u0439 \u0440\u0435\u0436\u0438\u043c \u043f\u0440\u0438 \u043e\u0442\u0441\u0443\u0442\u0441\u0442\u0432\u0438\u0438 API \u043e\u043a\u043d\u0430.", "done": false}]

## Rollback

## Journal
