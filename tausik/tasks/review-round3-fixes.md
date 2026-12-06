---
slug: review-round3-fixes
title: "Регрессия глоссария на слэшах и мёртвые галочки каналов"
status: done
epic: midnight-prep
story: companion-defects
complexity: complex
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - ".github/workflows/ci.yml"
  - ".gitignore"
  - README.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/Libs/LibBabble-Class-3.0/LibBabble-Class-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-CreatureType-3.0/LibBabble-CreatureType-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-CreatureType-3.0/lib.xml"
  - "addon/BabelChat/Libs/LibBabble-ItemSet-3.0/LibBabble-ItemSet-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-Race-3.0/LibBabble-Race-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-Race-3.0/lib.xml"
  - "addon/BabelChat/Libs/LibBabble-SubZone-3.0/LibBabble-SubZone-3.0.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/img/icon.tga"
  - "addon/BabelChat/img/logo_wt.tga"
  - "app/about_dialog.py"
  - "app/about_tab_qt.py"
  - "app/addon_protocol.py"
  - "app/cache.py"
  - "app/config.py"
  - "app/debug_log.py"
  - "app/glossary.py"
  - "app/hotkey_edit.py"
  - "app/i18n.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/memory_reader.py"
  - "app/memory_reader_linux.py"
  - "app/memory_reader_windows.py"
  - "app/native_scanner.py"
  - "app/overlay.py"
  - "app/parser.py"
  - "app/pipeline.py"
  - "app/provider_settings_qt.py"
  - "app/qt_theme.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - "app/translator.py"
  - "app/translators/__init__.py"
  - "app/translators/base.py"
  - "app/translators/deepl_provider.py"
  - "app/translators/gigachat_provider.py"
  - "app/translators/microsoft_provider.py"
  - "app/translators/mymemory_provider.py"
  - "app/translators/service.py"
  - "app/wizard_pages_qt.py"
  - "app/wizard_style.py"
  - "babelchat_scanner_linux/README.md"
  - "babelchat_scanner_linux/memory_reader_linux.py"
  - build.spec
  - "docs/tech/addon.md"
  - "docs/tech/architecture.md"
  - "docs/tech/memory-reader.md"
  - requirements.txt
  - "tausik/gates.json"
  - "tests/lua_harness.py"
  - "tests/test_addon_companion_buffer.py"
  - "tests/test_addon_companion_contract.py"
  - "tests/test_addon_config_settings.py"
  - "tests/test_addon_dict_corpus.py"
  - "tests/test_addon_dict_engine.py"
  - "tests/test_addon_toc_and_libs.py"
  - "tests/test_channel_classification.py"
  - "tests/test_config_upgrade.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_i18n_completeness.py"
  - "tests/test_native_scanner.py"
  - "tests/test_parser.py"
  - "tests/test_pipeline.py"
  - "tests/test_translator_gigachat.py"
  - "tests/test_translator_mymemory.py"
  - "tests/test_translator_registry.py"
  - "tests/translator_fakes.py"
  - "tools/make_addon_icon.py"
scope_paths:
  - "addon/BabelChat/*.lua"
  - "addon/BabelChat/BabelChat.toc"
  - "app/config.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/overlay.py"
  - "app/overlay_gtk.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard.py"
  - "app/i18n.py"
  - "app/parser.py"
  - "app/about_dialog.py"
  - "app/translators/*"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T01:53:01Z"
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

Глоссарий перестаёт терять термины, склеенные внутренней пунктуацией (dps/heal, gg,wp), каналы Крик/Свои/Эмоции либо работают, либо не показываются, и оверлей умеет отличать новые каналы

## Acceptance Criteria

1. БЛОКИРУЮЩЕЕ: строка "lfm dps/heal m+10" глоссирует все три термина, как это делал main. Сейчас токенайзер режет только по пробелу и |, обрезка снимает пунктуацию лишь с краёв, поэтому dps/heal уходит в словарь одним ключом и не находится. Проверено на реальном словаре: 9 из 20 типичных строк потеряли подсказку целиком. 2. Тест гоняет корпус реальных чат-строк со слэшами, запятыми и дефисами против настоящего словаря аддона, а не синтетического из двух слов. 3. channels_yell либо влияет на enabled_channels, либо исчезает из CHANNEL_TOGGLES и AppConfig — сейчас галочка есть на обеих платформах и не читается никем, а рядом стоит вторая с тем же смыслом. 4. Тест проверяет достижимость канала через _build_pipeline_config, а не через сравнение двух списков имён — прежний сравнивал CHANNEL_TOGGLES с полями AppConfig и потому остался зелёным. 5. GTK: Channel.CUSTOM и Channel.EMOTE попадают в enabled_channels, иначе миграция эмоутов на Linux бессмысленна. 6. Оверлей различает Custom и Emote: есть цвет, префикс и вкладка фильтра, иначе они неотличимы от Say. 7. Порядок в InitialiseSavedVariables закреплён тестом: перестановка ApplyDefaults и MigrateSettingKeys роняет тест. 8. TOC закреплён тестом: удаление SavedVariables или файла движка роняет тест. 9. Негативный: каждый пункт подтверждён мутацией исходника до и после — мутация ловится тестом.

## Plan

## Rollback

git revert коммитов задачи; ветка ещё не слита, MR не открыт

## Journal

- 2026-08-21T01:50:21Z [implementation] — AC verified: 1. "lfm dps/heal m+10" глоссирует все три термина ✓ токенайзер в DictEngine.lua идёт по максимальным пробегам словесных символов вместо разреза по пробелу с обрезкой краёв; прогон на реальном словаре: было 1 из 3 терминов, стало 3 из 3, и 9 ранее пустых строк из 20 снова дают подсказку. 2. Тест на корпусе реальных строк ✓ tests/test_addon_dict_corpus.py, 16 тестов против настоящих Data/*.lua с targetLocale=ruRU. 3. channels_yell влияет на enabled_channels ✓ подтверждено исполнением: yell ON/say OFF -> YELL включён, yell OFF/say ON -> выключен; подпись settings.ch.say больше не заявляет "Сказать / Крик". 4. Тест проверяет достижимость через реальный сборщик ✓ test_every_toggle_the_user_sees_changes_what_the_app_listens_to гоняет enabled_channels(); мутация "yell не подключён" ловится. 5. GTK получает CUSTOM и EMOTE ✓ обе точки входа зовут один app.config.enabled_channels; test_both_entry_points_build_the_same_channel_set. 6. Оверлей различает Custom и Emote ✓ цвет, префикс и вкладка; _FILTER_CHANNELS строится из CHANNEL_TOGGLES; мутация "вкладка потеряна" ловится. 7. Порядок в InitialiseSavedVariables закреплён ✓ test_the_rename_runs_before_the_defaults_are_filled_in; перестановка ApplyDefaults и MigrateSettingKeys ловится. 8. TOC закреплён ✓ SavedVariables, полнота списка файлов и порядок загрузки данных перед движком; мутации "SavedVariables переименован" и "движок убран из TOC" ловятся. 9. Negative: каждый пункт подтверждён мутацией — слова кончаются на пробеле вместо пунктуации CAUGHT, yell не подключён CAUGHT, say снова забирает yell CAUGHT, миграция эмоутов убрана CAUGHT, вкладка фильтра потеряна CAUGHT, SavedVariables переименован CAUGHT, движок убран из TOC CAUGHT, дефолты применены до переименования CAUGHT, язык глоссария снова прибит к испанскому CAUGHT, коррекция старого дефолта убрана CAUGHT, длина без проверки типа CAUGHT, нечитаемый id отправлен нулём CAUGHT, заголовок GTK обратно на английском CAUGHT, кнопка мастера GTK обратно на английском CAUGHT, GTK показывает сырой ключ CAUGHT. Domain: подсказка проверена на настоящем словаре аддона в 20 типичных чат-строках WoW, включая канонические LFG-строки со слэшами; язык глоссария теперь совпадает с локалью клиента, а не с испанской по наследству.
- 2026-08-21T01:50:21Z [implementation] — Root cause (regression): переписанный токенайзер словаря резал сообщение только по пробелу и снимал пунктуацию с краёв токена, поэтому пунктуация МЕЖДУ двумя терминами склеивала их в один ключ — dps/heal, gg,wp, brb/afk. Все существующие тесты движка строили словарь из двух-трёх синтетических слов, где такая склейка невозможна, поэтому регрессия была невидима. Второй корень тот же по форме: одно и то же отображение каналов было написано руками в пяти местах — два диалога, две точки входа и оверлей — и разошлось во все стороны сразу. Prevention: для движка, чей вход — реальный текст, держать корпус реальных строк против настоящих данных, а не только синтетические правила; любое отображение, которое нужно больше чем в одном месте, объявлять один раз записью с именованными полями, чтобы добавление строки физически не могло обойти потребителя.
