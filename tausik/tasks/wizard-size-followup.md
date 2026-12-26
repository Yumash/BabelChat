---
slug: wizard-size-followup
title: "α5 Уложить мастер в лимит файла и проверить чистый RU профиль"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: light
call_budget: null
defect_of: wizard-language-defaults
scope: "app/setup_wizard.py,tests/test_ocr_qt.py"
scope_exclude: addon
relevant_files:
  - "app/setup_wizard.py"
  - "tests/test_ocr_qt.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T22:00:54Z"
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

Устранить предупреждение filesize проверки 363 и проверить запуск с новым профилем

## Acceptance Criteria

Размер не превышает 500 строк. На новом RU профиле английский не отбрасывается, сохранённый выбор не теряется.

## Plan

[{"step": "\u0423\u0431\u0440\u0430\u0442\u044c \u0443\u0441\u0442\u0430\u0440\u0435\u0432\u0448\u0438\u0435 \u043a\u043e\u043c\u043c\u0435\u043d\u0442\u0430\u0440\u0438\u0438 \u0438 \u043f\u0440\u043e\u0433\u043d\u0430\u0442\u044c \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0438", "done": true}]

## Rollback

## Journal

- 2026-12-26T22:00:04Z [implementation] — Сокращены устаревшие комментарии. RU-тест теперь начинает с EN и проходит реальную ветку первого запуска.
- 2026-12-26T22:00:19Z [implementation] — AC: filesize <=500. test_russian_wizard_does_not_skip_english_chat стартует с EN в новом профиле RU. test_language_choice_survives_back_and_interface_restart сохраняет DE/FR.
- 2026-12-26T22:00:51Z [implementation] — AC verified: 1. ✓ AC: filesize <=500. test_russian_wizard_does_not_skip_english_chat стартует с EN в новом профиле RU. test_language_choice_survives_back_and_interface_restart сохраняет DE/FR.
