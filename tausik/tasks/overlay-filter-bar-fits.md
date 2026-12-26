---
slug: overlay-filter-bar-fits
title: "Панель фильтра оверлея не влезает в экранном режиме"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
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
completed_at: "2026-12-26T22:26:17Z"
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

В режиме экрана показываются все 13 вкладок фильтра: панели нужно 708px при 436px, подписи обрезаны до «хупг / дейд / льд» (app/config.py:315-316). Сделать горизонтальную прокрутку как в GTK или показывать только включённые каналы.

## Acceptance Criteria

1. При ширине оверлея по умолчанию (460px) все вкладки фильтра читаются целиком в Qt. 2. НЕГАТИВНЫЙ СЛУЧАЙ: при узком окне ни одна подпись не обрезается до нечитаемого вида.

## Plan

## Rollback

## Journal
