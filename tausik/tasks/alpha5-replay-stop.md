---
slug: alpha5-replay-stop
title: "Починить завершение офлайн-прогона alpha.5"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: alpha5
scope: "tools/replay_chat.py,docs/ocr-replay.md,tests/test_alpha_chat.py"
scope_exclude: "app,addon"
relevant_files:
  - "docs/ocr-replay.md"
  - "tests/test_alpha_chat.py"
  - "tools/replay_chat.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:32:56Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: sonnet
started_model_version: null
done_model_id: sonnet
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

Воспроизводить кадры с тем же закрытием сервиса, что в приложении, без обращения к сети

## Acceptance Criteria

1. Прогон завершается с кодом 0 во всех четырех вариантах. 2. Запрос перехватывается, утечка маркера или потеря сообщения не даёт ложного успешного результата.

## Plan

[{"step": "\u0418\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u043f\u0435\u0440\u0435\u0445\u0432\u0430\u0442 \u0438 \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043d\u0430 \u0441\u0438\u043d\u0442\u0435\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0445 \u043a\u0430\u0434\u0440\u0430\u0445", "done": true}]

## Rollback

## Journal

- 2026-12-26T22:28:59Z [implementation] — Оставлен настоящий жизненный цикл TranslatorService. Перехватывается только translate. Добавлена проверка незапланированного запроса и содержимого маркера.
- 2026-12-26T22:32:47Z [implementation] — Проверены 20 кадров в командном запуске через прямой путь. Конфликт имени tools с внешним пакетом исключён. Повторный verify #373 8/8.
- 2026-12-26T22:32:48Z [implementation] — AC verified: 1. ✓ Оба профиля и оба размера, 12/12 без повторов и утечек, exit=0. 2. ✓ test_replay_closes_real_pipeline_and_reports_an_unexpected_provider_request обнаруживает ошибочный запрос и маркер. 1361 passed, 6 skipped.
