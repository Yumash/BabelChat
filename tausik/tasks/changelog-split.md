---
slug: changelog-split
title: "Разделить changelog на английский и русский файлы"
status: done
epic: null
story: null
complexity: medium
role: tech-writer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - ".github/workflows/ci.yml"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "tests/test_changelog.py"
scope_paths:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "README*.md"
  - "tests/*"
  - ".github/workflows/ci.yml"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T14:18:42Z"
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

Две истории изменений вместо одной трёхъязычной каши: CHANGELOG.md целиком по-английски, CHANGELOG_ru.md целиком по-русски, испанский убран

## Acceptance Criteria

1. CHANGELOG.md не содержит ни русского, ни испанского текста, ни тройных заголовков вида 'Added / Добавлено / Añadido'. 2. CHANGELOG_ru.md содержит те же версии и разделы по-русски, ни одна версия не потеряна. 3. Файлы ссылаются друг на друга, как это делают README.md и README_ru.md. 4. Ошибка при расхождении: если в одном файле появится версия, которой нет в другом, тест обязан упасть. 5. Дубль заголовка и осиротевшие блоки внутри 3.2.0 убраны.

## Plan

[{"step": "\u0421\u043e\u0431\u0440\u0430\u0442\u044c \u0430\u043d\u0433\u043b\u0438\u0439\u0441\u043a\u0443\u044e \u0432\u0435\u0440\u0441\u0438\u044e: \u0441\u043d\u044f\u0442\u044c \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u044b \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u043e\u0432, \u0443\u0431\u0440\u0430\u0442\u044c \u0434\u0443\u0431\u043b\u044c \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u0430 \u0438 \u043e\u0441\u0438\u0440\u043e\u0442\u0435\u0432\u0448\u0438\u0435 \u0431\u043b\u043e\u043a\u0438", "done": true}, {"step": "\u041d\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u0440\u0443\u0441\u0441\u043a\u0443\u044e \u0432\u0435\u0440\u0441\u0438\u044e \u0446\u0435\u043b\u0438\u043a\u043e\u043c", "done": true}, {"step": "\u0421\u0432\u044f\u0437\u0430\u0442\u044c \u0444\u0430\u0439\u043b\u044b \u0438 \u043e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0438 \u0432 README", "done": true}, {"step": "\u0422\u0435\u0441\u0442 \u043d\u0430 \u0441\u043e\u0432\u043f\u0430\u0434\u0435\u043d\u0438\u0435 \u0432\u0435\u0440\u0441\u0438\u0439", "done": true}]

## Rollback

git revert коммита; оба файла — документация, кода не касаются

## Journal

- 2026-08-21T14:17:52Z [implementation] — AC-1: ✓ tests/test_changelog.py::test_the_english_changelog_is_written_in_english и ::test_no_heading_carries_more_than_one_language — русской прозы и тройных заголовков в CHANGELOG.md нет; цитаты вида "Спс" и "Объявление рейду" остаются, потому что это данные, о которых идёт речь, а не текст.
