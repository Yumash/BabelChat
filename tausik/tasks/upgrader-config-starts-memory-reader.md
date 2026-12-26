---
slug: upgrader-config-starts-memory-reader
title: "Обновившийся с 3.4.0 получает чтение памяти игры до выбора источника: конфиг без capture_source читается как memory"
status: done
epic: null
story: null
complexity: medium
role: null
stack: null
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
completed_at: "2026-12-26T22:26:19Z"
resolution: obsolete
resolution_reason: "Устаревший сценарий возврата к удалённому reader противоречит принятому OCR-only. Миграцию в OCR проверяет tests/test_ocr_entrypoints.py."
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

AppConfig.load читает конфиг без ключа capture_source как "memory" (_migrate_capture_source: data.setdefault("capture_source", "memory")). Игрок, обновившийся с 3.4.0, при первом запуске 3.5.0 получает чтение памяти игры до того, как что-либо выбрал, — на клиенте Forever это единственный нежелательный путь (решение #18). Найдено при подготовке живого прогона prepare-350-beta-1-live-run. Решить, чем заменить молчаливую миграцию: спрашивать источник (как мастер) или начинать с экранного источника без области.

## Acceptance Criteria

1. Приложение, запущенное с конфигом, в котором нет ключа capture_source (так пишет 3.4.0), не запускает читатель памяти игры до явного выбора игрока. 2. Игроку показано, что источник нужно выбрать: мастер источника или сообщение в оверлее. 3. НЕГАТИВНЫЙ СЦЕНАРИЙ: конфиг с capture_source=memory, сохранённый в 3.5.0 явным выбором, по-прежнему стартует с читателя памяти; конфиг с capture_source=ocr — с экранного источника.

## Plan

## Rollback

git revert of the change in app/config.py and its tests

## Journal
