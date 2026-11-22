---
slug: audit-tail
title: "Хвост аудита: всё, что мешает релизу 3.4.0"
status: done
epic: null
story: null
complexity: complex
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
  - "app/*.py"
  - "app/translators/*"
  - "addon/BabelChat/*.lua"
  - "addon/BabelChat/Data/*.lua"
  - pyproject.toml
  - CHANGELOG.md
  - README.md
  - README_ru.md
  - README_es.md
  - ARCHITECTURE_FRONTENDS.md
  - ".env.example"
  - "docs/*"
  - "docs/user/*"
  - "docs/tech/*"
  - store-description.md
  - ".github/workflows/*"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T12:18:50Z"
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

Ни один документ, экран или настройка не описывает и не предлагает того, чего в 3.4.0 нет: версии сходятся, DeepL перестаёт быть основным везде, настраиваемые хоткеи работают, GTK-оверлей локализован, релизный workflow не публикует rc

## Acceptance Criteria

1. pyproject.toml, TOC, about_dialog и CHANGELOG называют одну версию; тест это проверяет. 2. Ни один README и технический документ не подаёт DeepL основным провайдером, а приветственное окно аддона не рекламирует его как рекомендуемый. 3. Каждый хоткей, который можно настроить в UI, регистрируется; настройка, которую никто не читает, либо подключается, либо исчезает. 4. Оверлей GTK берёт строки из таблицы, а не из литералов. 5. Тег с -rc не публикуется в магазины, и workflow_dispatch не обходит эту проверку. 6. Таблица категорий в README суммируется в число, которое над ней написано. 7. Негативный: каждая правка подтверждена мутацией — возврат дефекта роняет тест.

## Plan

## Rollback

git revert; изменения не затрагивают протокол аддона и формат конфига

## Journal

- 2026-08-21T12:18:28Z [implementation] — AC-1: ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one — TOC, pyproject, about_dialog, CHANGELOG и фолбэк Config.lua сведены к 3.4.0.
- 2026-08-21T12:18:28Z [implementation] — Root cause (documentation): большинство пунктов — не дефекты кода, а расхождение между тем, что код делает, и тем, что о нём написано и предложено в UI. Настройка без читателя, хоткей без регистрации, приветствие с прошлым провайдером, счётчик терминов в пяти местах — всё это накапливается там, где утверждение живёт отдельно от факта. Prevention: любое число, которое можно вывести из данных, выводить тестом, а не переписывать руками; любую настройку, показанную в UI, покрывать тестом на то, что её кто-то читает; любое отображение, нужное больше чем в одном месте, объявлять один раз.
