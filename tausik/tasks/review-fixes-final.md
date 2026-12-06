---
slug: review-fixes-final
title: "Дефекты финального ревью: мастер падает на последней странице, кастомный канал снова не кастомный"
status: done
epic: midnight-prep
story: companion-defects
complexity: complex
role: developer
stack: python
tier: substantial
call_budget: 140
defect_of: translator-provider-registry
scope: null
scope_exclude: "Оверлей и пайплайн не трогаются. Реестр провайдеров не пересматривается — чинятся конкретные дефекты."
relevant_files:
  - "addon/BabelChat/CompanionBuffer.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/Libs/LibBabble-Class-3.0/LibBabble-Class-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-CreatureType-3.0/LibBabble-CreatureType-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-ItemSet-3.0/LibBabble-ItemSet-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-Race-3.0/LibBabble-Race-3.0.lua"
  - "addon/BabelChat/Libs/LibBabble-SubZone-3.0/LibBabble-SubZone-3.0.lua"
  - "addon/BabelChat/Locales.lua"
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
  - "babelchat_scanner_linux/memory_reader_linux.py"
  - "tests/lua_harness.py"
  - "tests/test_addon_companion_buffer.py"
  - "tests/test_addon_companion_contract.py"
  - "tests/test_addon_config_settings.py"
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
  - "app/setup_wizard.py"
  - "app/wizard_pages_qt.py"
  - "app/addon_protocol.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/config.py"
  - "app/parser.py"
  - "app/i18n.py"
  - "app/provider_settings_qt.py"
  - "app/translators/*"
  - "addon/BabelChat/*.lua"
  - "addon/BabelChat/BabelChat.toc"
  - "docs/tech/addon.md"
  - README.md
  - README_ru.md
  - "tausik/gates.json"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T01:03:39Z"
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

Ветка становится пригодной к слиянию: мастер первого запуска доходит до конца и сохраняет провайдеров, кастомный канал классифицируется как кастомный, GTK не показывает ключи i18n вместо текста, эмоуты не теряются молча при обновлении

## Acceptance Criteria

1. БЛОКИРУЮЩЕЕ: мастер первого запуска доходит до последней страницы и сохраняет провайдеров. Сейчас _update_summary читает три виджета, удалённые при переходе на реестр, падает с AttributeError на входе на страницу Ready, и _finish — единственное место, вызывающее apply_to — недостижимо. На чистой установке мастер открывается всегда, то есть настроить провайдера через него нельзя вовсе. 2. БЛОКИРУЮЩЕЕ: тест проходит мастер до конца, а не только конструирует его — именно этот пробел и пропустил дефект. 3. ВЫСОКОЕ: идентификатор канала 0 означает «сделан игроком», а не «идентификатор не передан»; кастомный канал с именем вроде TradeHub не должен попадать в Торговлю. Сейчас protocol возвращает 0 в обоих случаях и запускает разбор по имени. 4. Регрессия i18n: GTK-настройки и GTK-мастер показывают сырые ключи вместо текста, потому что подписи полей стали ключами, а эти модули не резолвят их. Было понятным английским — стало нечитаемым. 5. Эмоуты не теряются молча: раньше они приходили как Say и переводились, теперь это отдельный канал, выключенный по умолчанию. 6. Знаки препинания вне ASCII не блокируют совпадение: кавычки-ёлочки и тире — обычная русская пунктуация, а сейчас термин рядом с ними не находится вовсе. 7. Фраза с ведущей пунктуацией не деградирует до НЕВЕРНОГО более короткого совпадения. 8. Документация описывает нынешний формат подсказки, а не удалённый; README приведён к тем же числам, что и docs. 9. Негативный: каждый пункт подтверждён исполнением до и после.

## Plan

## Rollback

git revert коммита

## Journal

- 2026-08-21T01:02:45Z [implementation] — AC verified: 1. Мастер доходит до Ready и сохраняет провайдеров ✓ _update_summary переписан на реестр (app/setup_wizard.py), добавлены values_for/preferred_id в ProviderSettingsGroup; headless-прогон: SetupWizard(AppConfig(wow_path='')) -> _update_summary() -> _finish() -> providers == ['gigachat','mymemory']. 2. Тест проходит мастер до конца ✓ tests/test_i18n_completeness.py строит SetupWizard и SettingsDialog целиком; tests/test_config_upgrade.py прогоняет реальный _save_and_accept. 3. id канала 0 = «сделан игроком» ✓ app/addon_protocol.py: parse_channel_token возвращает None при отсутствии id, classify_public_channel(0,'TradeHub') == Custom; 30 тестов в tests/test_channel_classification.py, включая test_no_id_and_an_id_of_zero_are_different_answers. 4. GTK больше не показывает ключи i18n ✓ рендеринг копирайта перенесён на ProviderSpec/ProviderField (label_text/placeholder_text/help_text/note_text), обе UI используют их; test_no_provider_copy_reaches_the_screen_as_its_own_key + test_the_built_russian_interface_says_nothing_in_english. Проверено красным при подмене _text на возврат ключа. 5. Эмоуты не теряются ✓ _migrate_split_channels в app/config.py наследует channels_say; 8 тестов в tests/test_config_upgrade.py, включая случай, когда пользователь сам выключил. 6. Не-ASCII пунктуация не блокирует совпадение ✓ IsWordCharAt/LeadByte/NON_WORD_LEAD + Splittable в DictEngine.lua; 7 параметризованных случаев («спс», спс — , спс…, NBSP, скобки, !, …спс). 7. Фраза с пунктуацией не деградирует ✓ поиск фраз ведётся от обрезанной позиции; test_a_phrase_wrapped_in_punctuation_is_not_downgraded_to_its_first_word. 8. Документация актуальна ✓ README/README_ru: 314 -> 383; docs/tech/addon.md описывает однострочный глоссарий вместо удалённого формата со стрелкой; test_the_readme_term_count_is_the_number_of_terms_there_are выводит число из данных. 9. Negative: каждый пункт подтверждён исполнением до и после — B1 воспроизведён headless (AttributeError: _api_key_input), мутации подтвердили срабатывание тестов: BabbleIndex не заполняется CAUGHT, BabbleIndex не читается CAUGHT, RegisterCanvasLayoutCategory(scrollChild) CAUGHT, SECTION_GAP=5 CAUGHT, движок читает ключ, которого нет в панели CAUGHT, категория без дефолта CAUGHT, ридер в обход общего загрузчика CAUGHT, verify=False на ретрае CAUGHT, TOC отстаёт от клиента CAUGHT, канал удалён из CHANNEL_TOGGLES CAUGHT.
- 2026-08-21T01:03:34Z [implementation] — Root cause (regression): переход на реестр провайдеров удалил три виджета мастера, но _update_summary продолжал их читать — падение AttributeError на входе на страницу Ready сделало _finish (единственный вызов apply_to) недостижимым, то есть на чистой установке провайдера нельзя было настроить вовсе. Дефект не поймали, потому что тест только конструировал мастер, а не проходил его до конца — свойство проверялось через удобный прокси вместо самого свойства. Тот же корень у остальных пунктов: id канала 0 читали как «id не передан» (прокси вместо ответа игры), GTK считали локализованным, потому что подписи были английскими литералами, а не потому что проходили через tr. Prevention: тест, который доводит поток до конца и до сохранения, а не до конструктора; при переносе копирайта в ключи — рендеринг на самой спеке, чтобы фронтенду нечего было забыть; при расщеплении одного значения на два (id канала, эмоуты как отдельный канал) — явная миграция и тест, что старое и новое различимы.
