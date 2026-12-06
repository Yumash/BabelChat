---
slug: core-split-gate
title: "Разделить Core.lua и зафиксировать исключения гейта размера"
status: done
epic: null
story: null
complexity: simple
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
  - "tausik/gates.json"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T01:55:06Z"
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

Core.lua уходит под лимит 500 строк без изменения поведения, каждый файл аддона синтаксически проверяется, а исключения гейта размера называют настоящую причину

## Acceptance Criteria

1. addon/BabelChat/Core.lua меньше 500 строк. 2. Каждый .lua аддона парсится настоящим Lua 5.1 — тест на это есть. 3. Новый файл присутствует в TOC и загружается. 4. tausik/gates.json называет причину для каждого исключения и не выдаёт первопартийный код за вендорный. 5. Негативный: синтаксическая ошибка в любом файле аддона роняет тест.

## Plan

## Rollback

git revert; разделение механическое, поведение не меняется

## Journal

- 2026-08-21T01:54:51Z [implementation] — AC verified: 1. Core.lua 374 строки (было 526) ✓ wc -l. 2. Каждый .lua парсится настоящим Lua 5.1 ✓ test_every_addon_file_parses_as_lua; подтверждено мутацией — дописанная строка 'this is not lua(((' ловится (первая версия теста НЕ ловила: loadstring возвращает пару, и кортеж не None). 3. Commands.lua в TOC и загружается ✓ test_every_lua_file_the_addon_ships_is_loaded_by_the_toc. 4. gates.json называет причину каждого исключения ✓ _reason_libs, _reason_data, _reason_i18n, _reason_overlay, _not_exempt; первопартийные Data/*.lua и app/i18n.py больше не выдаются за вендорные. 5. Negative: синтаксическая ошибка ловится (см. п.2). Domain: аддон развёрнут в игровую папку и совпадает с репозиторием побайтово.
- 2026-08-21T01:54:51Z [implementation] — Root cause (regression): Core.lua разрастался постепенно — слэш-команды, самотест и приветственное окно осели в файле, чья работа состоит в связывании модулей на загрузке, и гейт размера заметил это только когда сумма перевалила за 500. Отдельно: мой же новый тест синтаксиса не мог упасть, потому что loadstring в Lua 5.1 возвращает (nil, err), а lupa отдаёт это кортежем — проверка 'не None' проходила на файле, который не компилируется. Prevention: при добавлении в файл, близкий к лимиту, сразу спрашивать, к чему относится добавляемое; для любого нового теста прогонять мутацию, которую он называет, до коммита, а не после ревью.
