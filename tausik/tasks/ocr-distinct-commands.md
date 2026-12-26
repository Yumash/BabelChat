---
slug: ocr-distinct-commands
title: "α5 Сохранить разные команды одного автора"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: null
defect_of: retail-ocr-trustworthy-message-delivery
scope: "app/ocr_frame_diff.py,tests"
scope_exclude: "addon,release"
relevant_files:
  - "app/ocr_frame_diff.py"
  - "tests/test_ocr_parse.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:01:34Z"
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

Различать новые строки и ошибки повторного чтения

## Acceptance Criteria

Доставить pull boss 2 после pull boss 1 в одну минуту в обоих направлениях. Не повторять тот же кадр и шум OCR.

## Plan

[{"step": "\u0420\u0430\u0437\u043b\u0438\u0447\u0430\u0442\u044c \u043d\u043e\u0432\u044b\u0435 \u0441\u0442\u0440\u043e\u043a\u0438 \u0438 \u043e\u0448\u0438\u0431\u043a\u0438 \u043f\u043e\u0432\u0442\u043e\u0440\u043d\u043e\u0433\u043e \u0447\u0442\u0435\u043d\u0438\u044f", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438: \u0414\u043e\u0441\u0442\u0430\u0432\u0438\u0442\u044c pull boss 2 \u043f\u043e\u0441\u043b\u0435 pull boss 1 \u0432 \u043e\u0434\u043d\u0443 \u043c\u0438\u043d\u0443\u0442\u0443 \u0432 \u043e\u0431\u043e\u0438\u0445 \u043d\u0430\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f\u0445. \u041d\u0435 \u043f\u043e\u0432\u0442\u043e\u0440\u044f\u0442\u044c \u0442\u043e\u0442 \u0436\u0435 \u043a\u0430\u0434\u0440 \u0438 \u0448\u0443\u043c OCR.", "done": true}]

## Rollback

## Journal

- 2026-12-26T21:55:31Z [implementation] — Четыре красных теста: обычная и компактная строки, оба направления вставки.
- 2026-12-26T21:55:51Z [implementation] — Сопоставление учитывает самостоятельные числа в тексте вне метаданных
- 2026-12-26T21:56:11Z [implementation] — 135 passed, включая проверку обоих направлений вставки, шума, краёв и 2x3.
- 2026-12-26T21:58:44Z [implementation] — Cohort e828d78a9b4c6eb5 green без общего подтверждения, проверяем отдельно.
- 2026-12-26T22:01:26Z [implementation] — AC: test_changed_command_number_in_same_clock_tick доставляет pull boss 2 в обоих направлениях и форматах без повторов при шуме. 135 passed. Причина: нечёткое сравнение игнорировало смену цифры.
- 2026-12-26T22:01:31Z [implementation] — AC verified: 1. ✓ AC: test_changed_command_number_in_same_clock_tick доставляет pull boss 2 в обоих направлениях и форматах без повторов при шуме. 135 passed. Причина: нечёткое сравнение игнорировало смену цифры.
