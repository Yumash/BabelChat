---
slug: release-3-4-1
title: "Перевыпустить работу как 3.4.1 и подготовить публикацию"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 50
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/i18n.py"
  - "app/main_gtk.py"
  - "app/settings_gtk.py"
  - pyproject.toml
  - "app/about_dialog.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "tests/test_ui_language_guess.py"
scope_paths:
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/Config.lua"
  - "app/about_dialog.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - CLAUDE.md
  - README.md
  - README_ru.md
  - README_es.md
  - "app/*"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T11:49:10Z"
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

Версия 3.5.0 выбрана неверно: содержание ветки — починка сломанного, а не новая функциональность, и по семантическому версионированию это патч. Переименовать во всех пяти местах и в обоих чейнджлогах, привести разделы записи в соответствие патч-релизу, прогнать ревью по итоговому состоянию ветки и подготовить всё, что нужно для публикации 3.4.1 (сверка версий, гейты CI, порядок тегирования).

## Acceptance Criteria

1. Версия 3.4.1 во всех пяти местах, которые сверяет test_every_file_that_states_the_version_states_the_same_one: pyproject.toml, addon/BabelChat/BabelChat.toc, addon/BabelChat/Config.lua, app/about_dialog.py, CHANGELOG.md. 2. Оба чейнджлога согласованы — одинаковый список версий, одинаковые даты, каждый на своём языке. 3. Запись 3.4.1 не содержит раздела Added: патч по семантическому версионированию ничего не добавляет, а угадывание языка подано как починка утверждения о трёх языках интерфейса. 4. Строки 3.5.0 не остались нигде в дереве. 5. Negative: тест-сверка версий падал бы при рассогласовании хотя бы одного из пяти файлов, и test_both_files_list_the_same_versions_in_the_same_order — при правке одного чейнджлога из двух. 6. pytest и ruff зелёные, CI по ветке зелёный, порог тестов не падает.

## Plan

## Rollback

git revert коммита переименования; ветка возвращается к 3.5.0, тег не ставился

## Journal

- 2026-08-26T11:49:02Z [implementation] — AC verified. Коммит 3a82c82 в ветке AhegaoZKun:main. CI run 32964906402 зелёный, «OK: 1131 tests collected (floor 1131)», ruff чистый. Локально 1128 passed, 3 skipped. AC-1 (версия 3.4.1 во всех пяти сверяемых местах): ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one ✓ tests/test_addon_toc_and_libs.py::test_the_toc_version_matches_the_app AC-2 (оба чейнджлога согласованы — версии, порядок, даты, язык каждого): ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order ✓ tests/test_changelog.py::test_the_dates_agree ✓ tests/test_changelog.py::test_every_version_appears_exactly_once AC-3 (запись 3.4.1 без раздела Added; угадывание языка подано как починка): ✓ Проверено извлечением, которым пользуется релизный workflow: awk '/^## \[/{if(found) exit; found=1; next} found{print}' CHANGELOG.md отдаёт только «### Fixed» и два пункта. Разделы Added в записи нет. AC-4 (строк 3.5.0 в дереве не осталось): ✓ Grep по всему дереву: совпадений нет. AC-5 (негативный сценарий): ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order AC-6 (pytest, ruff, CI зелёные, порог не падает): ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces Negative: сверка версий падала бы при рассогласовании любого одного из пяти файлов — проверено на практике в этой же сессии: при бампе 3.4.0 -> 3.5.0 тест упал именно на CLAUDE.md, пока её не обновили, с сообщением «CLAUDE.md does not say 3.5.0». test_both_files_list_the_same_versions_in_the_same_order падал бы при правке одного чейнджлога из двух: он сравнивает списки (версия, дата) целиком, поэтому запись, добавленная только в английский файл, даёт разные списки. Третий негативный, из ревью: test_setting_a_language_accepts_every_language_the_guess_can_return падал бы на коде до этого коммита — tr.set_language сверялся с кортежем ("RU","EN","ES"), а не с UI_LANGUAGES, так что четвёртый язык в таблице был бы найден угадыванием и молча зажат обратно в RU. Domain: смысл вне тестов двоякий. Первое — семантическое версионирование: в ветке нет ничего нового, приложение заявляло три языка интерфейса задолго до неё и всё равно открывалось на одном; это патч, и раздел Added в патче — противоречие, которое читатель чейнджлога заметит раньше, чем мы. Второе — чейнджлог перестал описывать дефекты, существовавшие только внутри ветки (перезапись языка повторно открытым мастером, неработающее угадывание на Windows, конфиг из .bak): для пользователя 3.4.0 таких багов не было, и рассказ о их починке — это шум, выдающий внутреннюю кухню за историю продукта. Проверяется чтением: релизные заметки собираются из этой же секции awk-ом и уходят и в GitHub Release, и в CurseForge с Wago.
