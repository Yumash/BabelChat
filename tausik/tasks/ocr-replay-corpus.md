---
slug: ocr-replay-corpus
title: "Живая проверка на обезличенных кадрах Retail и Forever"
status: planning
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: deep
call_budget: null
defect_of: null
scope: "tests,scripts,docs"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on:
  - ocr-distinct-commands
  - ocr-full-grid
  - ocr-privacy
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

Воспроизводить обезличенные Retail и Forever кадры через модель поставки до локального перехвата запроса

## Acceptance Criteria

Отчёт по масштабам, языкам, прокрутке, фону и повторам. Цели доставки >=99%, дублей <=0.5%, P95 оригинала <=1.5 с. Не отправлять в сеть. Ноль потерь чисел и утечек в контрольных случаях.

## Plan

[{"step": "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u044c \u043e\u0431\u0435\u0437\u043b\u0438\u0447\u0435\u043d\u043d\u044b\u0435 Retail \u0438 Forever \u043a\u0430\u0434\u0440\u044b \u0447\u0435\u0440\u0435\u0437 \u043c\u043e\u0434\u0435\u043b\u044c \u043f\u043e\u0441\u0442\u0430\u0432\u043a\u0438 \u0434\u043e \u043b\u043e\u043a\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u043f\u0435\u0440\u0435\u0445\u0432\u0430\u0442\u0430 \u0437\u0430\u043f\u0440\u043e\u0441\u0430", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u041e\u0442\u0447\u0451\u0442 \u043f\u043e \u043c\u0430\u0441\u0448\u0442\u0430\u0431\u0430\u043c, \u044f\u0437\u044b\u043a\u0430\u043c, \u043f\u0440\u043e\u043a\u0440\u0443\u0442\u043a\u0435, \u0444\u043e\u043d\u0443 \u0438 \u043f\u043e\u0432\u0442\u043e\u0440\u0430\u043c. \u0426\u0435\u043b\u0438 \u0434\u043e\u0441\u0442\u0430\u0432\u043a\u0438 >=99%, \u0434\u0443\u0431\u043b\u0435\u0439 <=0.5%, P95 \u043e\u0440\u0438\u0433\u0438\u043d\u0430\u043b\u0430 <=1.5 \u0441. \u041d\u0435 \u043e\u0442\u043f\u0440\u0430\u0432\u043b\u044f\u0442\u044c \u0432 \u0441\u0435\u0442\u044c. \u041d\u043e\u043b\u044c \u043f\u043e\u0442\u0435\u0440\u044c \u0447\u0438\u0441\u0435\u043b \u0438 \u0443\u0442\u0435\u0447\u0435\u043a \u0432 \u043a\u043e\u043d\u0442\u0440\u043e\u043b\u044c\u043d\u044b\u0445 \u0441\u043b\u0443\u0447\u0430\u044f\u0445.", "done": false}]

## Rollback

## Journal
