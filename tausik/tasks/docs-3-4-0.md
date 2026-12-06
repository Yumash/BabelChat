---
slug: docs-3-4-0
title: "Документация под 3.4.0: CHANGELOG и пользовательские доки"
status: done
epic: null
story: null
complexity: medium
role: tech-writer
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
  - "docs/tech/dictionary.md"
  - "docs/tech/memory-reader.md"
  - "docs/tech/pipeline.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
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
  - "docs/*"
  - "docs/user/*"
  - "docs/tech/*"
  - CHANGELOG.md
  - README.md
  - README_ru.md
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T08:11:20Z"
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

CHANGELOG получает запись 3.4.0, а пользовательские и технические доки перестают описывать удалённое поведение: GigaChat как основной провайдер, новый формат подсказки, каналы, язык глоссария

## Acceptance Criteria

1. CHANGELOG.md содержит запись 3.4.0 в существующем формате разделов, перечисляющую изменения, которые видит пользователь. 2. docs/user/*.md не описывают DeepL и Microsoft как единственные варианты и упоминают GigaChat и MyMemory. 3. docs/tech/dictionary.md и pipeline.md описывают нынешний движок и классификацию каналов, а не удалённые. 4. Ни один док не описывает формат подсказки со стрелкой и не называет числа, расходящиеся с данными. 5. Негативный: тест ловит расхождение числа терминов в любом доке, а не только в README.

## Plan

## Rollback

git revert; изменения только в документации

## Journal

- 2026-08-21T08:11:05Z [implementation] — AC-1: ✓ CHANGELOG.md — запись [3.4.0] в существующем формате разделов (Added/Fixed/Changed/Tests, трёхъязычные заголовки), перечисляет изменения, видимые пользователю: GigaChat по умолчанию, MyMemory без ключа, язык глоссария, пунктуация, каналы, приватность, отказ от прав администратора.
