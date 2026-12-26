---
slug: ocr-onboarding
title: "β1 Первый перевод в мастере"
status: done
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: deep
call_budget: null
defect_of: null
scope: "app,tests,docs,README.md,README_ru.md"
scope_exclude: "addon,release"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on:
  - ocr-privacy
  - ocr-script-in-wizard-and-cyrillic
  - shared-runtime
  - wizard-language-defaults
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

Провести от выбора языка через область и предпросмотр до перевода без ключа

## Acceptance Criteria

Доступен выбор алфавита, языка ответа и провайдера. Проверить первый перевод и актуальность инструкций RU/EN. Нет отправки без информирования и нет ложного успеха при пустом кадре.

## Plan

[{"step": "\u041f\u0440\u043e\u0432\u0435\u0441\u0442\u0438 \u043e\u0442 \u0432\u044b\u0431\u043e\u0440\u0430 \u044f\u0437\u044b\u043a\u0430 \u0447\u0435\u0440\u0435\u0437 \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0438 \u043f\u0440\u0435\u0434\u043f\u0440\u043e\u0441\u043c\u043e\u0442\u0440 \u0434\u043e \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u0430 \u0431\u0435\u0437 \u043a\u043b\u044e\u0447\u0430", "done": false}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u0414\u043e\u0441\u0442\u0443\u043f\u0435\u043d \u0432\u044b\u0431\u043e\u0440 \u0430\u043b\u0444\u0430\u0432\u0438\u0442\u0430, \u044f\u0437\u044b\u043a\u0430 \u043e\u0442\u0432\u0435\u0442\u0430 \u0438 \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430. \u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043f\u0435\u0440\u0432\u044b\u0439 \u043f\u0435\u0440\u0435\u0432\u043e\u0434 \u0438 \u0430\u043a\u0442\u0443\u0430\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0438\u043d\u0441\u0442\u0440\u0443\u043a\u0446\u0438\u0439 RU/EN. \u041d\u0435\u0442 \u043e\u0442\u043f\u0440\u0430\u0432\u043a\u0438 \u0431\u0435\u0437 \u0438\u043d\u0444\u043e\u0440\u043c\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044f \u0438 \u043d\u0435\u0442 \u043b\u043e\u0436\u043d\u043e\u0433\u043e \u0443\u0441\u043f\u0435\u0445\u0430 \u043f\u0440\u0438 \u043f\u0443\u0441\u0442\u043e\u043c \u043a\u0430\u0434\u0440\u0435.", "done": false}]

## Rollback

## Journal
