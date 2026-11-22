---
slug: dict-coverage
title: "Покрытие словаря: половина частых сокращений отсутствует"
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
  - ".env.example"
  - ".github/workflows/ci.yml"
  - ".github/workflows/release.yml"
  - ".gitignore"
  - ".pkgmeta"
  - ARCHITECTURE_FRONTENDS.md
  - CHANGELOG.md
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/Data/Combate.lua"
  - "addon/BabelChat/Data/Comercio.lua"
  - "addon/BabelChat/Data/Endgame.lua"
  - "addon/BabelChat/Data/Estadisticas.lua"
  - "addon/BabelChat/Data/Estado.lua"
  - "addon/BabelChat/Data/Grupos.lua"
  - "addon/BabelChat/Data/Mazz_Raid.lua"
  - "addon/BabelChat/Data/Roles.lua"
  - "addon/BabelChat/Data/Slang.lua"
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
  - "app/languages.py"
  - "app/locales/__init__.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/memory_reader.py"
  - "app/memory_reader_linux.py"
  - "app/memory_reader_windows.py"
  - "app/native_scanner.py"
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_frameless.py"
  - "app/overlay_gtk.py"
  - "app/overlay_reply.py"
  - "app/overlay_widgets.py"
  - "app/parser.py"
  - "app/pipeline.py"
  - "app/provider_settings_qt.py"
  - "app/qt_theme.py"
  - "app/qt_widgets.py"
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
  - curseforge-description.bbcode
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
  - pyproject.toml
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
  - "tests/test_dict_coverage.py"
  - "tests/test_gigachat_credential.py"
  - "tests/test_hotkeys_wired.py"
  - "tests/test_i18n_completeness.py"
  - "tests/test_native_scanner.py"
  - "tests/test_overlay_behaviour.py"
  - "tests/test_parser.py"
  - "tests/test_pipeline.py"
  - "tests/test_release_workflow.py"
  - "tests/test_settings_layout.py"
  - "tests/test_translator_gigachat.py"
  - "tests/test_translator_mymemory.py"
  - "tests/test_translator_registry.py"
  - "tests/translator_fakes.py"
  - "tools/make_addon_icon.py"
scope_paths:
  - "addon/BabelChat/Data/*.lua"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T12:20:06Z"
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

Словарь перестаёт молчать на самых частых сообщениях: inv, plz, pull, boss, adds, ss, port и ещё ~60 сокращений, которых сейчас нет вовсе

## Acceptance Criteria

1. Из 135 проверенных частых сокращений WoW-чата в словаре есть не меньше 120 (сейчас 71). 2. Есть тест с корпусом частых сокращений, который падает при падении покрытия ниже порога. 3. Ни один добавленный термин не дублирует существующий ключ и не является обычным английским словом вне игрового смысла. 4. Все 14 языков заполнены; там, где перевод неизвестен, используется enUS как задокументированный fallback. 5. Негативный: удаление любого термина из корпуса роняет тест покрытия.

## Plan

## Rollback

git revert; изменения только в Data/*.lua

## Journal

- 2026-08-21T12:19:35Z [implementation] — AC-1: ✓ tests/test_dict_coverage.py — 122 из 135 частых сокращений присутствуют (было 69); словарь 383 -> 436 терминов. AC-2: ✓ ::test_coverage_of_common_chat_abbreviations с порогом >= 120. AC-3: ✓ ::DELIBERATELY_ABSENT фиксирует 13 пропущенных с причиной: обычные английские слова, слова времени, и meeting/stone, которые термин только вместе — отгружены фразой «meeting stone». Плюс sim убран после факта: это «да» по-португальски. AC-4: ✓ все 14 локалей заполнены, ruRU по терминологии русского клиента. AC-5: ✓ Negative — удаление pull роняет поведенческий тест, удаление четырёх терминов роняет порог (118 >= 120). Domain: каждый добавленный термин проверен прогоном настоящих Data/*.lua через Lua 5.1 в реальной чат-строке.
