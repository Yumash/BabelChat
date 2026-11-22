---
slug: gigachat-onboarding
title: "GigaChat: два поля вместо base64 и инструкция со ссылкой из приложения"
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
  - ".gitignore"
  - CHANGELOG.md
  - README.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/Data/Comercio.lua"
  - "addon/BabelChat/Data/Endgame.lua"
  - "addon/BabelChat/Data/Grupos.lua"
  - "addon/BabelChat/Data/Social.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/Libs/LibBabble-Class-3.0/LibBabble-Class-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-CreatureType-3.0/LibBabble-CreatureType-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-CreatureType-3.0/lib.xml"
  - "addon/BabelChat/Libs/LibBabble-ItemSet-3.0/LibBabble-ItemSet-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-Race-3.0/LibBabble-Race-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-Race-3.0/lib.xml"
  - "addon/BabelChat/Libs/LibBabble-SubZone-3.0/LibBabble-SubZone-3.0.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/README.md"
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
  - curseforge-description.md
  - "docs/publishing.md"
  - "docs/tech/addon.md"
  - "docs/tech/architecture.md"
  - "docs/tech/dictionary.md"
  - "docs/tech/memory-reader.md"
  - "docs/tech/pipeline.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "docs/user/gigachat.md"
  - "docs/user/gigachat_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
  - requirements.txt
  - store-description.md
  - "tausik/gates.json"
  - "tests/lua_harness.py"
  - "tests/test_addon_commands.py"
  - "tests/test_addon_companion_buffer.py"
  - "tests/test_addon_companion_contract.py"
  - "tests/test_addon_config_settings.py"
  - "tests/test_addon_dict_corpus.py"
  - "tests/test_addon_dict_engine.py"
  - "tests/test_addon_toc_and_libs.py"
  - "tests/test_channel_classification.py"
  - "tests/test_config_upgrade.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_gigachat_credential.py"
  - "tests/test_i18n_completeness.py"
  - "tests/test_native_scanner.py"
  - "tests/test_parser.py"
  - "tests/test_pipeline.py"
  - "tests/test_settings_layout.py"
  - "tests/test_translator_gigachat.py"
  - "tests/test_translator_mymemory.py"
  - "tests/test_translator_registry.py"
  - "tests/translator_fakes.py"
  - "tools/make_addon_icon.py"
scope_paths:
  - "app/translators/*"
  - "app/config.py"
  - "app/i18n.py"
  - "app/provider_settings_qt.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "docs/*"
  - "tests/*"
  - ".github/workflows/*"
  - store-description.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T08:56:48Z"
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

Обычный пользователь настраивает GigaChat, не зная, что такое base64: вводит Client ID и Client Secret как они показаны в Studio Sber. Есть инструкция на русском и английском и ссылка на неё прямо из настроек и мастера

## Acceptance Criteria

1. В настройках и мастере у GigaChat два поля: Client ID и Client Secret, ровно как названы в Studio Sber; base64 считает приложение. 2. Сохранённый конфиг со старым authorization_key продолжает работать и разбирается обратно на два поля, а не требует перенастройки. 3. Мусор в authorization_key, который не разбирается в пару, не роняет загрузку и не молча теряется. 4. Есть docs/user/gigachat.md и gigachat_ru.md с пошаговой инструкцией, ссылка на них видна в строке провайдера в настройках и в мастере. 5. Негативный: тест ловит, если сборка бэкенда перестанет принимать старый ключ или если ссылка на инструкцию исчезнет из UI.

## Plan

## Rollback

git revert; миграция конфига обратима — старое поле сохраняется

## Journal

- 2026-08-21T08:56:31Z [implementation] — AC-1: ✓ tests/test_gigachat_credential.py::test_the_two_fields_are_named_the_way_the_portal_names_them — в спеке client_id и client_secret, authorization_key убран с экрана; base64 считает authorization_key(). AC-2: ✓ ::test_a_saved_key_is_decoded_back_into_the_two_fields и ::test_an_old_config_round_trips_through_a_real_load — миграция в app/config.py на пути загрузки. AC-3: ✓ ::test_a_key_that_is_not_a_pair_is_left_alone_rather_than_thrown_away, 5 вариантов мусора. AC-4: ✓ ::test_the_guide_exists_in_both_languages_and_the_link_points_at_it — docs/user/gigachat.md и gigachat_ru.md, ссылка из Qt (provider row) и GTK (LinkButton), и со страницы магазина. AC-5: ✓ ::test_a_key_saved_before_the_split_still_authenticates и ::test_the_provider_points_at_step_by_step_instructions. Negative: миграция проверена на пяти формах мусора; отрисовка полей проверена построением реального диалога — placeholder'ы русские, ключей i18n на экране нет. Domain: поля названы ровно как в Studio Sber, чтобы игрок сверял глазами, а не догадывался; инструкция предупреждает игнорировать 'ключ авторизации', который портал всё ещё показывает.
- 2026-08-21T08:56:31Z [implementation] — Root cause (config-error): поле просило значение в форме, которая существует только как деталь протокола — base64 от client_id:client_secret. Пользователю показывали внутреннее представление вместо того, что напечатано у него на экране портала. Prevention: поле ввода называть тем же словом, каким его называет источник, откуда пользователь копирует; если приложение умеет вывести значение само — выводить, а не просить.
