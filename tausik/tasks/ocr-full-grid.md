---
slug: ocr-full-grid
title: "α5 Учитывать края кадра"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: null
defect_of: ocr-cadence-honours-interval
scope: "app/ocr_reader.py,tests"
scope_exclude: "addon,release"
relevant_files:
  - "app/ocr_reader.py"
  - "tests/test_ocr_diagnostics.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:00:58Z"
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

Обнаружить изменение нижней и правой границ до таймера

## Acceptance Criteria

Распознать изменение краёв 500x215 сразу. Не запускать повторный OCR неизменного кадра и не падать на малом размере.

## Plan

[{"step": "\u041e\u0431\u043d\u0430\u0440\u0443\u0436\u0438\u0442\u044c \u0438\u0437\u043c\u0435\u043d\u0435\u043d\u0438\u0435 \u043d\u0438\u0436\u043d\u0435\u0439 \u0438 \u043f\u0440\u0430\u0432\u043e\u0439 \u0433\u0440\u0430\u043d\u0438\u0446 \u0434\u043e \u0442\u0430\u0439\u043c\u0435\u0440\u0430", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u0420\u0430\u0441\u043f\u043e\u0437\u043d\u0430\u0442\u044c \u0438\u0437\u043c\u0435\u043d\u0435\u043d\u0438\u0435 \u043a\u0440\u0430\u0451\u0432 500x215 \u0441\u0440\u0430\u0437\u0443. \u041d\u0435 \u0437\u0430\u043f\u0443\u0441\u043a\u0430\u0442\u044c \u043f\u043e\u0432\u0442\u043e\u0440\u043d\u044b\u0439 OCR \u043d\u0435\u0438\u0437\u043c\u0435\u043d\u043d\u043e\u0433\u043e \u043a\u0430\u0434\u0440\u0430 \u0438 \u043d\u0435 \u043f\u0430\u0434\u0430\u0442\u044c \u043d\u0430 \u043c\u0430\u043b\u043e\u043c \u0440\u0430\u0437\u043c\u0435\u0440\u0435.", "done": true}]

## Rollback

## Journal

- 2026-12-26T21:55:30Z [implementation] — Два красных теста: не замечен край по обеим осям 500x215
- 2026-12-26T21:55:50Z [implementation] — Вся область включена в ячейки с учётом их площади
- 2026-12-26T21:56:09Z [implementation] — 135 passed, включая проверку обоих направлений вставки, шума, краёв и 2x3.
- 2026-12-26T21:58:44Z [implementation] — Cohort e828d78a9b4c6eb5 green без общего подтверждения, проверяем отдельно.
- 2026-12-26T22:00:39Z [implementation] — AC: test_signature_includes_last_pixel_rows_and_columns распознаёт последнюю строку и столбец 500x215 и 2x3, не сигнализирует при повторе. 135 passed. Причина: отсечение остатка при делении на сетку.
- 2026-12-26T22:00:55Z [implementation] — AC verified: 1. ✓ AC: test_signature_includes_last_pixel_rows_and_columns распознаёт последнюю строку и столбец 500x215 и 2x3, не сигнализирует при повторе. 135 passed. Причина: отсечение остатка при делении на сетку.
