---
slug: wizard-language-defaults
title: "Мастер перетирает выбор языков и оставляет английский непереведённым"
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
scope_exclude: addon
relevant_files:
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - "tests/test_ocr_qt.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-26T21:59:37Z"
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

Мастер навязывает «Мой язык = English, цель = Русский» и перезаписывает это при каждом заходе на страницу (app/setup_wizard.py:456-473); с «Мой язык = English» английские строки не переводятся. Определить смысл «Мой язык» и значения по умолчанию, убрать перезапись.

## Acceptance Criteria

1. Повторный заход на страницу языка не перезаписывает выбор пользователя. 2. Для русского интерфейса английский чат переводится. 3. НЕГАТИВНЫЙ СЛУЧАЙ: выбор, сделанный вручную, сохраняется после перезапуска мастера; страница не шире своего содержимого (test_settings_layout).

## Plan

[{"step": "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u043f\u0440\u043e\u043f\u0443\u0441\u043a EN \u0438 \u0432\u043e\u0437\u0432\u0440\u0430\u0442 \u043d\u0430\u0437\u0430\u0434", "done": true}, {"step": "\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c \u044f\u0437\u044b\u043a \u0442\u043e\u043b\u044c\u043a\u043e \u043d\u0430 \u043f\u0435\u0440\u0432\u043e\u043c \u0437\u0430\u043f\u0443\u0441\u043a\u0435 Qt \u0438 GTK", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0434\u0435\u0442\u0435\u043a\u0442\u043e\u0440, \u0441\u043e\u0445\u0440\u0430\u043d\u0451\u043d\u043d\u044b\u0439 \u0432\u044b\u0431\u043e\u0440 \u0438 \u0440\u0430\u0437\u043c\u0435\u0440\u044b", "done": true}]

## Rollback

## Journal

- 2026-12-26T21:52:58Z [implementation] — Воспроизведён пропуск EN при RU. Выявлен сброс при навигации и смене интерфейса. Проверены обе точки входа.
- 2026-12-26T21:53:55Z [implementation] — Красный тест: реальный детектор возвращает None для английского сообщения после RU-мастера. Добавлена проверка возврата и смены UI.
- 2026-12-26T21:53:56Z [implementation] — pytest tests/test_ocr_qt.py: воспроизведено
- 2026-12-26T21:54:22Z [implementation] — Qt и GTK выбирают язык при первом показе страницы нового профиля. При пересоздании Qt переносит текущую пару.
- 2026-12-26T21:54:41Z [implementation] — 79 passed: test_ocr_qt, test_ui_language_guess, test_settings_layout. Ruff clean. GTK runtime unavailable on Windows.
- 2026-12-26T21:59:32Z [implementation] — AC 1,3: test_language_choice_survives_back_and_interface_restart сохраняет DE/FR, test_settings_layout проходит. AC 2: test_russian_wizard_does_not_skip_english_chat определяет EN при RU. 79 passed, Qt offscreen.
