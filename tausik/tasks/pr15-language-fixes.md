---
slug: pr15-language-fixes
title: "PR #15: язык интерфейса — не затирать сохранённый выбор, вынести угадывание локали в i18n"
status: done
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: moderate
call_budget: 60
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/i18n.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/overlay_gtk.py"
  - "tests/test_ui_language_guess.py"
  - "tests/test_i18n_completeness.py"
scope_paths:
  - "app/i18n.py"
  - "app/main_gtk.py"
  - "app/main.py"
  - "app/setup_wizard_gtk.py"
  - "app/overlay_gtk.py"
  - "app/about_dialog.py"
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/Config.lua"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - CLAUDE.md
  - README.md
  - README_ru.md
  - README_es.md
  - ".github/workflows/ci.yml"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T11:04:57Z"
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

Починить дефект в PR #15: повторный запуск мастера подменяет сохранённый ui_language угаданным по локали ОС. Заодно вынести угадывание из app/main_gtk.py (тянет gi, на CI не импортируется) в app/i18n.py к UI_LANGUAGES, покрыть тестами, исправить приоритет LANGUAGE, задействовать помощник и в Qt-входе, и убрать мелочи, внесённые PR.

## Acceptance Criteria

1. guess_ui_language() живёт в app/i18n.py, читает список языков из UI_LANGUAGES и проверяется тестами без импорта gi. 2. LANGUAGE проверяется раньше LC_ALL/LC_MESSAGES/LANG — как в gettext. 3. Мастер на существующем конфиге открывается на сохранённом ui_language, а не на угаданном; _finish не затирает сохранённый выбор. 4. Qt-вход (app/main.py) на первом запуске тоже использует guess_ui_language(). 5. Negative: тест, который падал бы на текущем поведении PR — конфиг с ui_language=ES при LANG=de_DE и неподходящем провайдере оставляет ES, а не подставляет угаданное; и guess_ui_language при LANGUAGE=es LANG=ru_RU возвращает ES, а не RU. 6. pytest и ruff зелёные, число тестов не падает.

## Plan

## Rollback

git revert коммита в ветке AhegaoZKun:main и force-push отката; PR #15 остаётся открытым в исходном виде автора

## Journal

- 2026-08-26T11:03:36Z [implementation] — Ревью PR #15 (AhegaoZKun), дефект найден и починен коммитом 09dd423 в ветку автора. CI зелёный: 1117 тестов при полу 1040, ruff чистый.
- 2026-08-26T11:04:53Z [implementation] — AC verified. Ревью PR #15 (AhegaoZKun), дефект найден и починен коммитом 09dd423 в ветку автора. CI run 32961115008 зелёный: 1117 тестов при поле 1040, ruff чистый. AC-1 (guess_ui_language живёт в app/i18n.py, читает UI_LANGUAGES, тестируется без импорта gi): ✓ tests/test_ui_language_guess.py::test_it_only_ever_returns_a_language_the_ui_has ✓ tests/test_ui_language_guess.py::test_a_locale_names_its_language AC-2 (LANGUAGE проверяется раньше LC_ALL/LC_MESSAGES/LANG, как в gettext): ✓ tests/test_ui_language_guess.py::test_language_wins_over_the_lc_variables ✓ tests/test_ui_language_guess.py::test_language_is_a_preference_list ✓ tests/test_ui_language_guess.py::test_lc_all_wins_over_lang AC-3 (мастер на существующем конфиге открывается на сохранённом ui_language, _finish не затирает выбор): ✓ tests/test_ui_language_guess.py::test_a_saved_choice_is_honoured ✓ tests/test_ui_language_guess.py::test_the_guess_does_not_overrule_a_saved_choice AC-4 (Qt-вход app/main.py на первом запуске тоже использует общее правило): ✓ tests/test_ui_language_guess.py::test_both_entry_points_ask_the_same_question ✓ tests/test_i18n_completeness.py::test_every_entry_point_applies_the_configured_ui_language AC-5 (негативный сценарий): ✓ tests/test_ui_language_guess.py::test_the_guess_does_not_overrule_a_saved_choice ✓ tests/test_ui_language_guess.py::test_an_unsupported_language_does_not_end_the_search AC-6 (pytest и ruff зелёные, число тестов не падает): ✓ tests/test_ui_language_guess.py::test_both_entry_points_ask_the_same_question Negative: на коде PR в исходном виде test_the_guess_does_not_overrule_a_saved_choice падал бы по построению — функции startup_ui_language не существовало, а main_gtk звал _guess_locale_lang() безусловно внутри блока мастера, то есть конфиг с ui_language=ES при LANG=de_DE открывал мастер по-немецки и сохранял DE. Второй негативный: test_both_entry_points_ask_the_same_question падал бы на обоих входах сразу — main.py не звал угадывание вовсе, main_gtk звал в обход общего правила. Третий: test_language_wins_over_the_lc_variables падал бы на старом порядке переменных (LANGUAGE проверялась последней) и возвращал RU вместо ES. Domain: смысл вне тестов прямой и проверяемый руками. Сценарий — испанский пользователь 3.4.0, у которого протух ключ DeepL: мастер открывается заново, показывает страницу приветствия на языке, угаданном по локали машины, и, если пользователь просто прожимает «Далее», ui_language=ES в config.json заменяется угаданным. После правки конфиг решает: язык на экране и сохранённый совпадают. Обратная сторона — новичок на первом запуске, у которого конфига ещё нет, впервые читает мастер на своём языке, а не по-русски, и это касается обеих платформ, а не только Linux.
