---
slug: wizard-and-tray-language-gaps
title: "Qt-мастер теряет введённое при смене языка, а трей на Linux вовсе не переводится"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 45
defect_of: qt-overlay-live-language
scope: null
scope_exclude: null
relevant_files:
  - "app/setup_wizard.py"
  - "app/main_gtk.py"
  - "tests/test_overlay_language_refresh.py"
scope_paths:
  - "app/setup_wizard.py"
  - "app/main_gtk.py"
  - "tests/*"
  - ".github/workflows/ci.yml"
  - README.md
  - README_ru.md
  - README_es.md
  - CLAUDE.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T13:04:35Z"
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

Две асимметрии, найденные финальным ревью перед релизом 3.4.1. (1) Qt-мастер на смене языка зовёт done(2) без apply_to/wow_path, поэтому введённые ключи и путь к WoW стираются — GTK-мастер в этом же PR получил snapshot/restore, и чейнджлог обещает перенос введённого без оговорок. (2) Пункты трея на GTK захардкожены по-английски и через tr() никогда не проходили, хотя ключи tray.* существуют и используются Qt-треем.

## Acceptance Criteria

1. Qt-мастер перед перезапуском по смене языка сохраняет введённое в конфиг теми же вызовами, что и _finish: _provider_group.apply_to и wow_path. 2. Пункты меню трея на GTK берутся из tr(), а не из английских литералов, и используют существующие ключи tray.*. 3. GTK-трей переподписывается при сохранении настроек, как это уже делает Qt-трей. 4. Утверждение чейнджлога о переносе введённого верно для обоих мастеров. 5. Negative: тест, падающий на текущем коде — _on_ui_lang_changed не трогает ни apply_to, ни wow_path, и тест на английские литералы в меню main_gtk. 6. pytest и ruff зелёные, порог CI сходится с junit.

## Plan

## Rollback

git revert коммита; поведение возвращается к состоянию 9d31c1b

## Journal

- 2026-08-26T13:04:33Z [implementation] — AC verified. Коммит 26cfc30 в ветке AhegaoZKun:main. CI зелёный, «OK: 1146 tests collected (floor 1146)», ruff чистый, локально 1143 passed / 3 skipped. Чейнджлог не менялся: обе правки делают правдой уже написанное в записи 3.4.1. AC-1 (Qt-мастер сохраняет введённое перед перезапуском): ✓ tests/test_overlay_language_refresh.py::test_the_qt_wizard_keeps_what_was_typed_across_a_language_change AC-2 (пункты меню трея на GTK берутся из tr()): ✓ tests/test_overlay_language_refresh.py::test_the_gtk_tray_menu_is_translated_at_all AC-3 (GTK-трей переподписывается при сохранении настроек): ✓ tests/test_overlay_language_refresh.py::test_the_gtk_tray_is_refreshed_when_settings_are_saved ✓ tests/test_overlay_language_refresh.py::test_the_gtk_tray_overlay_item_is_written_from_state AC-4 (утверждение чейнджлога верно для обоих мастеров): ✓ tests/test_overlay_language_refresh.py::test_the_qt_wizard_keeps_what_was_typed_across_a_language_change ✓ tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves AC-5 (негативный сценарий): ✓ tests/test_overlay_language_refresh.py::test_the_gtk_tray_menu_is_translated_at_all ✓ tests/test_overlay_language_refresh.py::test_the_qt_wizard_keeps_what_was_typed_across_a_language_change AC-6 (pytest, ruff, порог CI сходится с junit): ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces Negative: на коде до 26cfc30 оба падали бы. test_the_qt_wizard_keeps_what_was_typed_across_a_language_change — _on_ui_lang_changed звал done(2) и не трогал ни _provider_group.apply_to, ни _wow_path_input, так что в теле метода не было ни apply_to, ни wow_path. test_the_gtk_tray_menu_is_translated_at_all — регулярное выражение вытаскивает второй аргумент каждого MenuItem с ключом, и на прошлом коде это были литералы "Hide overlay", "Translation", "Settings…", "Quit", ни одного вызова tr(); проверено, что разделитель MenuItem() без аргументов под шаблон не попадает и ложного срабатывания не даёт. Domain: обе поломки проверяются руками и обе про одно и то же — одну половину починили, о второй написали в чейнджлоге. Мастер: поставить BabelChat начисто, дойти до второй страницы, вставить ключ провайдера, вернуться на первую и переключить язык — ключ исчезал, и вернуть его было неоткуда, потому что мастер строится заново из конфига, куда его не записали. Теперь записывается теми же двумя вызовами, что делает _finish. Трей на Linux: пункты меню оставались английскими при любом выбранном языке, потому что через tr() не проходили никогда — и это единственное окно, которое пользователь не может закрыть и открыть заново, оно строится один раз за запуск. Пункт «Скрыть/Показать оверлей» пишется из состояния, а не из таблицы, иначе после смены языка он предлагал бы скрыть уже скрытое окно.
- 2026-08-26T13:04:45Z [done] — Root cause (integration-mismatch): у приложения два фронтенда с независимыми реализациями одного интерфейса, и починка неизменно делалась на одном из них, после чего чейнджлог описывал её без указания платформы. За один релиз это повторилось четырежды: язык применялся на Qt и не на GTK, живая перерисовка — на GTK и не на Qt, перенос введённого в мастере — на GTK и не на Qt, перевод трея — на Qt и не на GTK. Prevention: правило, а не привычка — каждое поведение, которое есть у обоих фронтендов, закрывается тестом, параметризованным по обоим модулям (ast по исходнику, раз GTK не импортируется на CI). Такие тесты живут в tests/test_overlay_language_refresh.py и tests/test_ui_language_guess.py; они и ловили каждую следующую половину.
