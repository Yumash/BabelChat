---
slug: qt-overlay-live-language
title: "Qt-оверлей не переподписывается при смене языка — то, что apply_language уже чинит на GTK"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 40
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_widgets.py"
  - "app/overlay_reply.py"
  - "app/tray.py"
  - "app/main.py"
  - "app/single_instance.py"
  - "app/setup_wizard_gtk.py"
  - "tests/test_overlay_language_refresh.py"
  - "tests/test_single_instance.py"
scope_paths:
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_widgets.py"
  - "app/main.py"
  - "app/setup_wizard_gtk.py"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T12:39:17Z"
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

app/settings_dialog.py зовёт tr.set_language(), но ни один виджет Qt-оверлея об этом не узнаёт: строки построены в конструкторе и остаются на прежнем языке до перезапуска. Ровно тот дефект, который PR #15 закрыл на GTK методом ChatOverlayGtk.apply_language(). Нужен эквивалент в app/overlay.py (и его вызов из main.py по сохранению настроек), чтобы обе платформы вели себя одинаково.

## Acceptance Criteria

1. ChatOverlay.apply_language() переподписывает всё, что построено при создании окна: значок ВКЛ/ВЫКЛ, кнопку настроек, подпись прозрачности, подсказку поля ответа, кнопку копирования и вкладки фильтров. 2. app/main.py зовёт её при сохранении настроек, рядом с apply_settings. 3. Список языков мастера GTK (_UI_LANGS) выводится из UI_LANGUAGES, а не дублирует его четвёртой копией. 4. Утверждение чейнджлога о смене языка в уже открытых окнах становится правдой на обеих платформах. 5. Negative: тест, падающий на текущем коде — apply_language отсутствует у Qt-оверлея, и ни один переводимый виджет панели не перерисовывается; плюс тест, что четвёртый язык в UI_LANGUAGES доходит до списка мастера, а не зажимается в первый пункт. 6. pytest и ruff зелёные, порог CI не падает.

## Plan

## Rollback

git revert коммита; оверлей возвращается к перерисовке только при перезапуске

## Journal

- 2026-08-26T12:30:44Z [implementation] — AC verified. Коммиты 6883962 и 514fe28 в ветке AhegaoZKun:main. CI run 32968658061 зелёный, «OK: 1141 tests collected (floor 1141)», ruff чистый, локально 1138 passed / 3 skipped. Чейнджлог не менялся: запись 3.4.1 уже обещала починку на обеих платформах, эта задача сделала обещание правдой. AC-1 (ChatOverlay.apply_language переподписывает всю постоянную обвязку): ✓ tests/test_overlay_language_refresh.py::test_every_label_the_qt_chrome_builds_is_refreshed ✓ tests/test_overlay_language_refresh.py::test_the_qt_refresh_reaches_the_filter_tabs ✓ tests/test_overlay_language_refresh.py::test_the_widgets_the_qt_refresh_touches_are_kept_somewhere ✓ tests/test_overlay_language_refresh.py::test_the_badge_is_refreshed_from_its_state_not_from_the_table_alone AC-2 (app/main.py зовёт её при сохранении настроек): ✓ tests/test_overlay_language_refresh.py::test_both_entry_points_call_it_when_settings_are_saved ✓ tests/test_overlay_language_refresh.py::test_the_tray_menu_is_refreshed_too AC-3 (_UI_LANGS мастера GTK выведен из UI_LANGUAGES): ✓ tests/test_overlay_language_refresh.py::test_the_gtk_wizard_offers_every_language_the_app_has ✓ tests/test_overlay_language_refresh.py::test_the_language_table_has_the_shape_that_call_produces AC-4 (утверждение чейнджлога стало правдой на обеих платформах): ✓ tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves ✓ tests/test_overlay_language_refresh.py::test_the_clipboard_dialog_is_refreshed_too AC-5 (негативный сценарий): ✓ tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves ✓ tests/test_overlay_language_refresh.py::test_every_label_the_qt_chrome_builds_is_refreshed AC-6 (pytest, ruff, порог CI): ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces Negative: на коде до 6883962 падали бы сразу четыре — test_both_overlays_can_relabel_themselves (у app/overlay.py не было метода apply_language вовсе), test_both_entry_points_call_it_when_settings_are_saved (main.py звал только apply_settings, то есть прозрачность), test_the_widgets_the_qt_refresh_touches_are_kept_somewhere (settings_btn и opacity_label были локальными переменными билдера и до них было не дотянуться — попытка дала бы AttributeError на каждом сохранении настроек), test_the_gtk_wizard_offers_every_language_the_app_has (_UI_LANGS был жёстко зашитым списком). После первого коммита ревью нашло ещё два непокрытых окна, и на нём падали бы test_the_clipboard_dialog_is_refreshed_too и test_the_tray_menu_is_refreshed_too. Отдельно: test_every_label_the_qt_chrome_builds_is_refreshed — сторож на будущее, он падает не на прошлом коде, а на любой новой подписи в обвязке, забытой в apply_language. Domain: проверено руками на живых виджетах, вне pytest (в pytest конструирование ChatOverlay убивает интерпретатор без трассировки — поэтому его не инстанцирует ни один тест в наборе, и это записано в докстроке файла). Прогон под QT_QPA_PLATFORM=offscreen со сменой EN -> RU: пять подписей обвязки перешли на русский ('TR: ON' -> 'ПЕР: ВКЛ', '⚙ Settings' -> '⚙ Настройки', 'Opacity:' -> 'Прозрачность:', подсказка поля ответа, 'Copy' -> 'Копировать'), 13 из 13 вкладок фильтров, обе подписи диалога буфера обмена и все пять пунктов трея; значок перевода сохранил состояние, пункт трея остался «Скрыть оверлей», а не превратился в «Показать» при видимом окне. Смысл прямой: до этого пользователь Windows менял язык в настройках и не видел никаких изменений до перезапуска, а трей нельзя закрыть и открыть заново вовсе — он строится один раз за запуск.
- 2026-08-26T12:39:08Z [implementation] — AC verified. Коммиты 6883962, 514fe28, 9d31c1b в ветке AhegaoZKun:main. CI зелёный, «OK: 1142 tests collected (floor 1142)», ruff чистый, локально 1139 passed / 3 skipped. Чейнджлог не менялся: запись 3.4.1 уже обещала починку на обеих платформах, задача сделала обещание правдой. AC-1 (ChatOverlay.apply_language переподписывает всю постоянную обвязку): ✓ tests/test_overlay_language_refresh.py::test_every_label_the_qt_chrome_builds_is_refreshed ✓ tests/test_overlay_language_refresh.py::test_the_qt_refresh_reaches_the_filter_tabs ✓ tests/test_overlay_language_refresh.py::test_the_widgets_the_qt_refresh_touches_are_kept_somewhere ✓ tests/test_overlay_language_refresh.py::test_the_badge_is_refreshed_from_its_state_not_from_the_table_alone AC-2 (app/main.py зовёт её при сохранении настроек): ✓ tests/test_overlay_language_refresh.py::test_both_entry_points_call_it_when_settings_are_saved ✓ tests/test_overlay_language_refresh.py::test_the_tray_menu_is_refreshed_too AC-3 (_UI_LANGS мастера GTK выведен из UI_LANGUAGES): ✓ tests/test_overlay_language_refresh.py::test_the_gtk_wizard_offers_every_language_the_app_has ✓ tests/test_overlay_language_refresh.py::test_the_language_table_has_the_shape_that_call_produces AC-4 (утверждение чейнджлога стало правдой на обеих платформах): ✓ tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves ✓ tests/test_overlay_language_refresh.py::test_the_clipboard_dialog_is_refreshed_too AC-5 (негативный сценарий): ✓ tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves ✓ tests/test_overlay_language_refresh.py::test_every_label_the_qt_chrome_builds_is_refreshed AC-6 (pytest, ruff, порог CI не падает): ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces ✓ tests/test_single_instance.py::test_a_reused_pid_is_left_alone Negative: на коде до 6883962 падали бы четыре теста сразу — test_both_overlays_can_relabel_themselves (у app/overlay.py не было метода apply_language вовсе), test_both_entry_points_call_it_when_settings_are_saved (main.py звал только apply_settings, то есть прозрачность), test_the_widgets_the_qt_refresh_touches_are_kept_somewhere (settings_btn и opacity_label были локальными переменными билдера, до них было не дотянуться, попытка дала бы AttributeError на каждом сохранении настроек), test_the_gtk_wizard_offers_every_language_the_app_has (_UI_LANGS был жёстко зашитым списком). После первого коммита ревью нашло ещё два непокрытых окна: на нём падали бы test_the_clipboard_dialog_is_refreshed_too и test_the_tray_menu_is_refreshed_too. Отдельно test_every_label_the_qt_chrome_builds_is_refreshed — сторож на будущее: он падает не на прошлом коде, а на любой новой подписи в обвязке, забытой в apply_language. Domain: проверено руками на живых виджетах, вне pytest — под pytest конструирование ChatOverlay убивает интерпретатор без трассировки, поэтому его не инстанцирует ни один тест в наборе, и это записано в докстроке файла. Прогон под QT_QPA_PLATFORM=offscreen со сменой EN -> RU: пять подписей обвязки ('TR: ON' -> 'ПЕР: ВКЛ', '⚙ Settings' -> '⚙ Настройки', 'Opacity:' -> 'Прозрачность:', подсказка поля ответа, 'Copy' -> 'Копировать'), 13 из 13 вкладок фильтров, обе подписи диалога буфера обмена, все пять пунктов трея. Значок перевода сохранил состояние; пункт трея остался «Скрыть оверлей» при видимом окне, а не превратился в «Показать». Смысл прямой: до этого пользователь Windows менял язык в настройках и не видел ничего до перезапуска, а трей нельзя закрыть и открыть заново вовсе — он строится один раз за запуск. Побочно закрыт гейт размера файла: app/main.py 504 -> 370 строк, охрана единственного экземпляра вынесена в app/single_instance.py вместе со своими тестами, которым теперь не нужен PyQt6.
