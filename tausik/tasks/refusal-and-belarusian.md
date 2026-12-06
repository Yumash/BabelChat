---
slug: refusal-and-belarusian
title: "Отказ модели показывается как перевод, и белорусский принят за чужой язык"
status: done
epic: null
story: null
complexity: medium
role: developer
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
  - "app/detector.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/memory_reader_windows.py"
  - "app/overlay.py"
  - "app/parser.py"
  - "app/translators/gigachat_provider.py"
  - "babelchat_scanner_win/src/lib.rs"
  - "tests/test_refusal_and_stall.py"
scope_paths:
  - "app/*.py"
  - "app/translators/*"
  - "app/locales/*"
  - "tests/*"
  - ".github/workflows/ci.yml"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "babelchat_scanner_win/*"
  - "app/babelchat_scanner_win.dll"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T12:37:32Z"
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

Отказ переводчика не выдаётся за перевод, а называется коротко и уходит следующему провайдеру; короткий кириллический текст, принятый за белорусский, считается своим и не переводится

## Acceptance Criteria

1. Ответ GigaChat, являющийся отказом, не попадает в оверлей как перевод. 2. При отказе пробуется следующий провайдер, а если их нет — показывается короткая понятная строка вместо лекции. 3. Белорусский приравнен к русскому там же, где болгарский и украинский: слово «сука» больше не уходит на перевод. 4. Ошибка при ложном срабатывании: настоящий перевод, случайно содержащий слово «модель» или «не могу», отказом не считается; тест на это падает, если распознавание сделать грубее.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T12:36:44Z [implementation] — AC-1 и AC-2: ✓ tests/test_refusal_and_stall.py::test_the_provider_reports_a_refusal_rather_than_passing_it_on, ::test_the_paragraph_the_overlay_showed_is_recognised, ::test_the_overlay_has_something_short_to_say_instead. Отказ уходит как неудача, ход переходит следующему сервису, а если не справился никто — короткая пометка вместо абзаца. AC-3: ✓ ::test_short_cyrillic_read_as_belarusian_is_left_alone[сука|прывітанне|дзякуй|як справы] и ::test_an_actually_foreign_language_is_still_translated. AC-4: ✓ Ошибка при ложном срабатывании: ::test_a_real_translation_about_language_models_is_not_a_refusal, ::test_a_terse_phrase_rendered_at_length_is_not_a_refusal, ::test_an_ordinary_translation_of_a_long_message_survives. Negative: девять мутаций, все пойманы. Domain: сверх задачи найдены и исправлены ещё две вещи из того же прогона — застревающий кэш адреса в нативном сканере (замерено: четыре сообщения гильдии 15:24:45-15:25:05 дошли вместе в 15:29:06) и неснимаемый цветовой код |cnIQ4:, который оверлей показывал как есть.
