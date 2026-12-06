---
slug: first-run-language-two-defects
title: "Угадывание языка не работает на Windows, а «первый запуск» определяется не тем вопросом"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 45
defect_of: pr15-language-fixes
scope: null
scope_exclude: null
relevant_files:
  - "app/i18n.py"
  - "app/config.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "tests/test_ui_language_guess.py"
scope_paths:
  - "app/i18n.py"
  - "app/config.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "tests/*"
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T11:24:01Z"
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

Два дефекта, найденных ревью в 3.5.0. (1) locale.getlocale() на Windows отдаёт имя CRT-локали ('Russian_Russia'), а не ISO-код, поэтому guess_ui_language там всегда возвращает RU — ровно тот баг, который релиз объявил починенным; спрашивать надо GetUserDefaultUILanguage через locale.windows_locale. (2) startup_ui_language получает config_exists=os.path.exists(CONFIG_FILE), а AppConfig.load читает ещё и config.json.bak: при живом только бэкапе сохранённый ui_language объявляется первым запуском и затирается угаданным — то самое, что докстрока функции обещает не допускать.

## Acceptance Criteria

1. guess_ui_language на Windows спрашивает язык интерфейса системы (GetUserDefaultUILanguage -> locale.windows_locale) и возвращает EN на англоязычной Windows, а не RU. 2. Имя CRT-локали вида Russian_Russia/English_United States больше не принимается за ISO-код и не даёт ложного ответа. 3. Признак первого запуска спрашивается у config.py (saved_config_exists), который перечисляет те же кандидаты, что AppConfig.load, включая config.json.bak. 4. Оба входа (app/main.py, app/main_gtk.py) используют его вместо os.path.exists. 5. Negative: тест, падающий на текущем коде — конфиг только в config.json.bak с ui_language=ES не считается первым запуском и не затирается угаданным; и англоязычная Windows без переменных окружения даёт EN, а не RU. 6. pytest и ruff зелёные, порог тестов CI не падает.

## Plan

## Rollback

git revert коммита в ветке AhegaoZKun:main; поведение возвращается к 3.5.0 как опубликовано

## Journal

- 2026-08-26T11:24:01Z [implementation] — AC verified. Оба дефекта найдены ревью собственного коммита 09dd423, починены коммитом 53a5aa0 в ветке AhegaoZKun:main. Ни один не был выпущен: тега v3.5.0 нет, поэтому чейнджлог не меняется — запись 3.5.0 просто стала правдой. CI run 32962881700 зелёный, «OK: 1129 tests collected (floor 1040)», ruff чистый. AC-1 (guess_ui_language на Windows спрашивает язык интерфейса системы и возвращает EN на англоязычной Windows): ✓ tests/test_ui_language_guess.py::test_windows_says_which_language_its_interface_is_in ✓ tests/test_ui_language_guess.py::test_the_environment_still_outranks_windows AC-2 (имя CRT-локали вида Russian_Russia не принимается за ISO-код): ✓ tests/test_ui_language_guess.py::test_the_c_runtime_locale_name_is_not_an_iso_code ✓ tests/test_ui_language_guess.py::test_an_lcid_python_has_no_name_for_says_nothing ✓ tests/test_ui_language_guess.py::test_the_windows_lookup_stays_on_windows AC-3 (признак первого запуска спрашивается у config.py, перечисляющего те же кандидаты, что load, включая .bak): ✓ tests/test_ui_language_guess.py::test_a_config_only_in_the_backup_still_counts ✓ tests/test_ui_language_guess.py::test_the_question_and_the_answer_read_the_same_files ✓ tests/test_ui_language_guess.py::test_a_corrupt_config_with_no_backup_is_a_first_run ✓ tests/test_ui_language_guess.py::test_asking_does_not_rewrite_anything AC-4 (оба входа используют его вместо os.path.exists): ✓ tests/test_ui_language_guess.py::test_both_entry_points_ask_the_same_question AC-5 (негативный сценарий): ✓ tests/test_ui_language_guess.py::test_a_config_only_in_the_backup_still_counts ✓ tests/test_ui_language_guess.py::test_the_c_runtime_locale_name_is_not_an_iso_code AC-6 (pytest и ruff зелёные, порог CI не падает): ✓ tests/test_ui_language_guess.py::test_both_entry_points_ask_the_same_question Negative: на коде 09dd423 test_the_c_runtime_locale_name_is_not_an_iso_code падал бы — замерено на этой машине, locale.getlocale() отдаёт ('Russian_Russia','1252'), _codes_in даёт RUSSIAN, совпадения с UI_LANGUAGES нет, возвращался бы RU вместо EN. test_a_config_only_in_the_backup_still_counts падал бы вместе с самой функцией saved_config_exists, которой не было: предикатом служил os.path.exists(CONFIG_FILE), дающий False при живом только config.json.bak, то есть сохранённый ES объявлялся первым запуском. test_both_entry_points_ask_the_same_question падал бы на обоих входах — оба звали os.path.exists(CONFIG_FILE). Отдельно: старый тест test_the_process_locale_answers_when_the_environment_is_silent проходил, хотя поведение было сломано, потому что мокал POSIX-форму ('es_ES','UTF-8'), которую Windows не выдаёт никогда — то есть зелёный тест и был маскировкой дефекта. Domain: обе поломки — про людей вне России, ради которых угадывание и делалось. Первая: любой пользователь Windows на первом запуске получал русский мастер независимо от языка системы, то есть релизная заметка была ложной ровно для основной платформы проекта. Проверяется руками за минуту: python -c "import locale; print(locale.getlocale())" на русской Windows 11 даёт ('Russian_Russia','1252'), а GetUserDefaultUILanguage — 1049 -> ru_RU. Вторая: пользователь, у которого config.json пропал или побился, а config.json.bak цел, теряет выбранный язык навсегда — мастер открывается, показывает угаданный, и завершение записывает его поверх восстановленного.
- 2026-08-26T11:24:09Z [done] — Root cause (edge-case): угадывание языка проверялось на POSIX-форме локали, а платформенное различие Windows не проверялось вовсе — locale.getlocale() там отдаёт имя CRT-локали, а не ISO-код, и зелёный мок ('es_ES','UTF-8') маскировал полную неработоспособность на основной платформе. Prevention: мок платформенного API должен воспроизводить форму, которую эта платформа реально выдаёт — замерять, а не предполагать; и раз функция кросс-платформенная, проверять обе формы.
