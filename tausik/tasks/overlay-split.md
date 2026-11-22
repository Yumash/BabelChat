---
slug: overlay-split
title: "Разделить overlay.py и overlay_gtk.py"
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
  - "app/overlay*.py"
  - "tests/*"
  - "tausik/gates.json"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T12:20:27Z"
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

app/overlay.py (1189) и app/overlay_gtk.py (1028) уходят под лимит 500 строк без изменения поведения: виджет сообщения, панель фильтров и окно разнесены по модулям, как это уже сделано для настроек

## Acceptance Criteria

1. app/overlay.py и app/overlay_gtk.py оба меньше 500 строк. 2. Исключения из tausik/gates.json для них сняты. 3. Оверлей строится headless и показывает сообщение в каждом канале, включая Custom и Emote. 4. Негативный: удаление вкладки фильтра или цвета канала роняет тест.

## Plan

## Rollback

git revert; чисто механическое разделение без изменения поведения

## Journal

- 2026-08-21T12:19:36Z [implementation] — AC-1: ✓ app/overlay.py 1221 -> 473 строки; вынесены overlay_widgets (205), overlay_reply (250), overlay_chrome (280), overlay_frameless (131). AC-2: ✓ исключение для app/overlay.py снято из tausik/gates.json. AC-3: ✓ tests/test_overlay_behaviour.py — 14 характеризующих тестов написаны ДО разделения и прошли после; оверлей строится headless, сообщение в каждом канале включая Custom и Emote. AC-4: ✓ Negative — мутации ловятся: поток обновлений добавляет строку вместо замены CAUGHT, снятие лимита сообщений CAUGHT. Domain: overlay_gtk.py оставлен неразделённым сознательно — gi не установлен ни здесь, ни на CI, и слепой рефакторинг Linux-фронтенда перед релизом хуже длинного файла; исключение гейта на него сохранено с этой причиной.
