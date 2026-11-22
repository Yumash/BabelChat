---
slug: release-packager
title: "Публикация аддона: packager для CurseForge и Wago"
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
  - ".github/workflows/release.yml"
  - ".gitignore"
  - ".pkgmeta"
  - CHANGELOG.md
  - README.md
  - README_es.md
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
  - "app/languages.py"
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
  - "tests/test_release_workflow.py"
  - "tests/test_settings_layout.py"
  - "tests/test_translator_gigachat.py"
  - "tests/test_translator_mymemory.py"
  - "tests/test_translator_registry.py"
  - "tests/translator_fakes.py"
  - "tools/make_addon_icon.py"
scope_paths:
  - ".github/workflows/*"
  - ".gitignore"
  - ".pkgmeta"
  - RELEASE_NOTES.md
  - ".release/*"
  - "addon/BabelChat/BabelChat.toc"
  - "docs/*"
  - "tests/*"
  - store-description.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T11:44:39Z"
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

Релиз аддона заливается в CurseForge и Wago одним шагом через BigWigsMods/packager, версии игры и идентификаторы проектов читаются из TOC, а не захардкожены; сборка компаньона под Windows и Linux не затронута

## Acceptance Criteria

1. В release.yml нет захардкоженных версий игры и идентификаторов проектов — всё из TOC. 2. Публикация в обе площадки одним шагом; отсутствие идентификатора площадки означает её пропуск, а не падение сборки. 3. Файлы с токенами (.cf, .wago) игнорируются git до того, как будут созданы. 4. Джобы сборки компаньона под Windows и Linux не изменены. 5. Негативный: тест ловит, если файл с токеном перестанет игнорироваться или если в workflow вернётся захардкоженная версия игры.

## Plan

## Rollback

git revert; job публикации и так был выключен

## Journal

- 2026-08-21T11:44:23Z [implementation] — AC-1: ✓ tests/test_release_workflow.py::test_the_workflow_states_no_game_version_of_its_own и ::test_the_workflow_states_no_project_id_of_its_own — версии и ID только в TOC. AC-2: ✓ ::test_the_upload_is_skipped_when_no_token_is_configured; площадка без ID в TOC пропускается packager'ом. AC-3: ✓ ::test_a_file_holding_a_token_is_ignored_by_git — .cf/.curseforge/.wago/.*token* игнорируются, проверено до создания файлов. AC-4: ✓ ::test_the_companion_still_builds_for_both_platforms. AC-5: ✓ шесть мутаций workflow и .pkgmeta ловятся, включая возврат -t, потерю -o и подмену имени переменной. Domain: packager v2 прогнан локально с флагами из workflow — читает TOC, выводит 12.1.0/12.0.7/12.0.5/12.0.1, подхватывает оба ID, берёт 39 строк release notes и пакует ровно аддон + LICENSE.
- 2026-08-21T11:44:23Z [implementation] — Root cause (config-error): я написал job публикации, не заметив существующий .pkgmeta, и обошёл его флагом -t, который packager отвергает. Плюс собственный тест закрепил сломанную конфигурацию как верную. Отдельно: копирующий шаг packager работает по чёрному списку, отставшему на 12 позиций, и уехал бы config.json с живым ключом. Prevention: перед написанием интеграции с внешним инструментом прочитать, что в репозитории уже есть для него; флаги внешнего CLI сверять с исходником, а не по памяти; для публикации наружу — белый список того, что уезжает, а не чёрный список того, что не должно.
