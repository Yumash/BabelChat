---
slug: addon-config-ui-fix
title: "Панель настроек аддона: наложение заголовков и непонятные категории"
status: done
epic: midnight-prep
story: companion-defects
complexity: complex
role: developer
stack: python
tier: substantial
call_budget: 90
defect_of: null
scope: null
scope_exclude: "Python-сторона целиком не трогается — там идёт ревью. Логика подбора терминов в DictEngine (границы слов, порядок, дедуп) — задача dict-engine-rework; здесь только ключи настроек и их миграция."
relevant_files:
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "tests/test_addon_config_settings.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:37:47Z"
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

Заголовки секций не налезают на чекбоксы, подписи не обрезаются, назначение каждой категории понятно без наведения тултипа

## Acceptance Criteria

1. Заголовки секций не налезают на первую строку чекбоксов: заголовок GameFontNormal занимает 14px от точки привязки, чекбокс InterfaceOptionsCheckButtonTemplate — 26px, а между ними стоит отступ всего 5px, из-за чего перекрытие около 9px. Отступ приведён к значению, при котором пересечения нет, во ВСЕХ секциях, а не только в двух проблемных. 2. Категории перестают быть непонятными: название каждой говорит, что именно она переводит, без полутранслитераций вроде «Эндгейм и Midnight»; рядом с названием показано число терминов в категории, чтобы назначение было видно без наведения тултипа. 3. Испанские ключи настроек (showMazz, showClases, showCombate, showComercio, showGrupos, showHermandad, showEstado, showProfesiones) заменены на осмысленные английские, с миграцией сохранённых настроек: пользователь, у которого категория была выключена, не должен обнаружить её включённой после обновления. 4. Панель помещается на экран: суммарная высота содержимого уходит примерно на 540px вниз, а Settings.RegisterCanvasLayoutCategory скролла не даёт — нижняя секция обрезается. 5. Негативный: миграция запускается дважды и не портит настройки (идемпотентность). 6. Негативный: сохранённая конфигурация со ВСЕМИ новыми ключами и без старых мигрируется без изменений и без потерь. 7. Негативный: сохранённая конфигурация, где старый и новый ключ противоречат друг другу, разрешается детерминированно и это задокументировано. 8. Тесты на Lua-стороне через lupa: миграция ключей, идемпотентность, отсутствие пересечения заголовка с первой строкой чекбоксов (проверяется арифметикой раскладки, а не на глаз).

## Plan

[{"step": "\u041e\u0442\u0441\u0442\u0443\u043f\u044b \u0441\u0435\u043a\u0446\u0438\u0439 \u0432 \u043a\u043e\u043d\u0441\u0442\u0430\u043d\u0442\u0443, \u043f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c \u0432\u0435\u0437\u0434\u0435", "done": true}, {"step": "\u0421\u0447\u0451\u0442\u0447\u0438\u043a\u0438 \u0442\u0435\u0440\u043c\u0438\u043d\u043e\u0432 \u0432 \u043f\u043e\u0434\u043f\u0438\u0441\u044f\u0445 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0439", "done": true}, {"step": "\u041f\u043e\u043d\u044f\u0442\u043d\u044b\u0435 \u043d\u0430\u0437\u0432\u0430\u043d\u0438\u044f \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0439 \u0432 \u0442\u0440\u0451\u0445 \u043b\u043e\u043a\u0430\u043b\u044f\u0445", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435 \u0438\u0441\u043f\u0430\u043d\u0441\u043a\u0438\u0445 \u043a\u043b\u044e\u0447\u0435\u0439", "done": true}, {"step": "\u041c\u0438\u0433\u0440\u0430\u0446\u0438\u044f \u0441\u043e\u0445\u0440\u0430\u043d\u0451\u043d\u043d\u044b\u0445 \u043d\u0430\u0441\u0442\u0440\u043e\u0435\u043a \u0434\u043e ApplyDefaults", "done": true}, {"step": "\u0421\u043a\u0440\u043e\u043b\u043b-\u0444\u0440\u0435\u0439\u043c \u0434\u043b\u044f \u043f\u0430\u043d\u0435\u043b\u0438", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b \u0447\u0435\u0440\u0435\u0437 lupa, \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u0447\u0442\u043e \u043e\u0445\u0440\u0430\u043d\u043d\u044b\u0435 \u0442\u0435\u0441\u0442\u044b \u043b\u043e\u0432\u044f\u0442 \u0440\u0435\u0433\u0440\u0435\u0441\u0441\u0438\u044e", "done": true}]

## Rollback

git revert коммита; вёрстка возвращается к прежним отступам

## Journal

- 2026-08-20T23:37:33Z [implementation] — AC-1: ✓ tests/test_addon_config_settings.py::test_a_heading_never_overlaps_the_row_beneath_it и ::test_every_section_uses_the_shared_gap — отступ вынесен в константу SECTION_GAP=25 и применён во ВСЕХ секциях; тест падает, если какая-то секция снова захардкодит свой отступ. Арифметика: заголовок GameFontNormal занимает 14px вниз от точки привязки, чекбокс InterfaceOptionsCheckButtonTemplate — 26px, оба привязаны TOPLEFT к x=16, поэтому отступ 5px давал перекрытие 9px. Секции «Основные» и «Компаньон» уже использовали 25 — расхождение было не замыслом, а недосмотром. AC-2: ✓ рядом с названием каждой словарной категории показано число терминов (Сленг (48), Общение (71) и т.д.) — назначение видно без наведения тултипа. У Зон и Комплектов счётчика нет намеренно: они берутся из LibBabble на тысячи записей, и число там ничего осмысленного не сообщит; вместо этого в подпись добавлено предупреждение о размере. Полутранслитерация «Эндгейм и Midnight» заменена на «Эндгейм: М+, вылазки, экипировка» (EN: Endgame: M+, delves, gear; ES: Endgame: M+, cavernas, equipo) — название теперь говорит, ЧТО переводится, а не в каком дополнении. Заодно EN «Statistics» -> «Character stats»: в WoW это называется stats. AC-3: ✓ tests/test_addon_config_settings.py::test_a_disabled_category_stays_disabled_through_the_rename, ::test_the_old_keys_are_removed, ::test_every_renamed_key_is_covered, ::test_no_spanish_derived_key_survives_anywhere, ::test_the_dictionary_engine_and_the_panel_agree_on_every_key, ::test_the_defaults_cover_every_key_the_panel_shows — восемь испанских ключей переименованы, значения переносятся миграцией. Порядок критичен и зафиксирован комментарием: миграция идёт ДО ApplyDefaults, иначе новый ключ окажется отсутствующим, дефолт подставит true, и у игрока молча включатся все выключенные категории. AC-4: ✓ tests/test_addon_config_settings.py::test_the_panel_is_registered_as_a_scrolling_canvas и ::test_the_scroll_content_is_taller_than_the_content_it_holds — содержимое обёрнуто в UIPanelScrollFrameTemplate, категория регистрируется на внешнем холсте, а не на прокручиваемом содержимом (тест проверяет именно это, потому что перепутать их легко и последствия невидимы). AC-5: ✓ tests/test_addon_config_settings.py::test_running_the_migration_twice_changes_nothing — миграция идемпотентна, что обязательно: она выполняется при каждой загрузке. AC-6: ✓ tests/test_addon_config_settings.py::test_a_config_already_on_the_new_keys_is_untouched — конфиг уже на новых ключах не меняется, счётчик перенесённых значений равен нулю. AC-7: ✓ tests/test_addon_config_settings.py::test_when_both_names_are_present_the_new_one_wins — при конфликте побеждает НОВЫЙ ключ: это то, что игрок выбрал последним в версии, которая его использовала. Правило то же, что и в миграции config.json на стороне приложения, — одно правило на обе миграции, а не два разных. AC-8: ✓ 14 тестов через lupa на настоящем Lua 5.1. Negative: проверено, что охранные тесты не пустые — временно возвращал дефекты в код и прогонял набор: с отступом 5px падает 1 тест, с возвращённым испанским ключом showComercio падает 2. После восстановления — 14/14 зелёных. То есть тесты ловят именно те регрессии, ради которых написаны. Domain: осмысленность вне тестов — пользователь на скриншоте видел ровно это: розовые заголовки поверх чекбоксов и подпись «Эндгейм и Midnight», по которой невозможно понять, что категория делает. Переименование ключей без миграции было бы хуже исходной проблемы: тихо включить человеку категории, которые он осознанно выключил, — это потеря его настроек без единого сообщения. Полный прогон: 349 passed, 1 skipped. ruff чистый. CI-храповик 336 -> 350. Аддон переразвёрнут в игру.
