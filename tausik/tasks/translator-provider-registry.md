---
slug: translator-provider-registry
title: "Реестр провайдеров перевода вместо двух захардкоженных бэкендов"
status: done
epic: translator-ru
story: gigachat
complexity: medium
role: architect
stack: python
tier: substantial
call_budget: 120
defect_of: null
scope: null
scope_exclude: "app/overlay*.py и app/main*.py — оверлей и точка входа не трогаются, кроме места, где строится TranslatorService. Логика пайплайна (app/pipeline.py) не меняется: задача про то, ОТКУДА берутся бэкенды, а не про то, что с ними делают. Новые провайдеры (GigaChat, MyMemory) — следующая задача translator-gigachat."
relevant_files:
  - "app/translator.py"
  - "app/translators/base.py"
  - "app/translators/service.py"
  - "app/translators/deepl_provider.py"
  - "app/translators/microsoft_provider.py"
  - "app/translators/__init__.py"
  - "app/provider_settings_qt.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "app/settings_dialog.py"
  - "app/setup_wizard.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/i18n.py"
  - "app/qt_theme.py"
  - "app/hotkey_edit.py"
  - "app/about_tab_qt.py"
  - "app/wizard_pages_qt.py"
  - "app/wizard_style.py"
  - "tests/test_translator_registry.py"
  - "tests/test_pipeline.py"
  - ".github/workflows/ci.yml"
  - "tausik/gates.json"
scope_paths:
  - "app/translator.py"
  - "app/translators/*"
  - "app/provider_settings_qt.py"
  - "app/qt_theme.py"
  - "app/hotkey_edit.py"
  - "app/about_tab_qt.py"
  - "app/wizard_pages_qt.py"
  - "app/wizard_style.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/overlay.py"
  - "app/overlay_gtk.py"
  - "app/i18n.py"
  - "tests/*"
  - ".github/workflows/*"
  - "tausik/gates.json"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:07:29Z"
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

Новый бэкенд добавляется одним классом + регистрацией, без правок в 20 местах config/UI; поведение TranslatorService не меняется

## Acceptance Criteria

1. Есть абстракция провайдера (Protocol/ABC) с translate() и validate() и реестр по строковому id; DeepL и Microsoft переписаны как записи реестра. 2. Конфиг хранит провайдеров обобщённо (providers: {id: {...}} + translator_priority); старый config.json с deepl_api_key / microsoft_api_key / microsoft_region мигрируется без потери ключей, рядом пишется .bak. 3. Настройки и мастер первого запуска строят UI по реестру, а не по захардкоженным именам провайдеров — обе ветки, Qt и GTK. 4. Цепочка fallback строится из реестра в порядке priority; наблюдаемое поведение TranslatorService.translate не изменилось — существующие тесты зелёные без правок ожиданий. 5. Негативный: неизвестный id провайдера в конфиге не роняет приложение — логируется предупреждение, провайдер пропускается, остальные работают. 6. Негативный: пустой реестр (ни одного ключа) даёт TranslationResult с error=no_backend, а не исключение. 7. Новые тесты на реестр и на миграцию конфига; общее число тестов не падает (CI-храповик по junit-атрибуту tests).

## Plan

[{"step": "\u0421\u043f\u0440\u043e\u0435\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c Protocol \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430 \u0438 \u0440\u0435\u0435\u0441\u0442\u0440, \u0432\u044b\u043d\u0435\u0441\u0442\u0438 \u043e\u0431\u0449\u0438\u0439 retry/backoff \u0438\u0437 \u0431\u044d\u043a\u0435\u043d\u0434\u043e\u0432", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u043f\u0438\u0441\u0430\u0442\u044c DeepL \u0438 Microsoft \u043a\u0430\u043a \u0437\u0430\u043f\u0438\u0441\u0438 \u0440\u0435\u0435\u0441\u0442\u0440\u0430, \u0441\u043e\u0445\u0440\u0430\u043d\u0438\u0432 TranslationResult", "done": true}, {"step": "\u041e\u0431\u043e\u0431\u0449\u0438\u0442\u044c \u0441\u0445\u0435\u043c\u0443 \u043a\u043e\u043d\u0444\u0438\u0433\u0430 providers + \u043c\u0438\u0433\u0440\u0430\u0446\u0438\u044f \u0441\u0442\u0430\u0440\u044b\u0445 \u043a\u043b\u044e\u0447\u0435\u0439 \u0441 .bak", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u0432\u0435\u0441\u0442\u0438 settings_dialog/settings_gtk \u0438 setup_wizard(_gtk) \u043d\u0430 \u0433\u0435\u043d\u0435\u0440\u0430\u0446\u0438\u044e UI \u0438\u0437 \u0440\u0435\u0435\u0441\u0442\u0440\u0430", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b: \u0440\u0435\u0435\u0441\u0442\u0440, \u043f\u043e\u0440\u044f\u0434\u043e\u043a fallback, \u043c\u0438\u0433\u0440\u0430\u0446\u0438\u044f, \u043d\u0435\u0438\u0437\u0432\u0435\u0441\u0442\u043d\u044b\u0439 id, \u043f\u0443\u0441\u0442\u043e\u0439 \u0440\u0435\u0435\u0441\u0442\u0440", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c pytest \u0438 ruff", "done": true}]

## Rollback

git revert; config.json восстановить из .bak, который пишет миграция

## Journal

- 2026-08-20T23:06:47Z [implementation] — AC-1: ✓ tests/test_translator_registry.py::test_registration_order_is_the_listing_order, ::test_registering_the_same_id_twice_is_refused, ::test_a_provider_with_a_blank_required_field_is_not_configured — введён ProviderSpec (id, отображаемое имя, поля, build, validate) и реестр с порядком регистрации; DeepL и Microsoft переписаны как app/translators/deepl_provider.py и microsoft_provider.py, каждый регистрирует себя сам. AC-2: ✓ tests/test_translator_registry.py::test_pre_registry_keys_are_migrated_without_loss, ::test_migration_keeps_a_copy_of_the_original_config, ::test_migration_does_not_overwrite_a_value_already_in_the_new_shape, ::test_a_blank_legacy_key_does_not_create_an_empty_provider, ::test_a_malformed_providers_section_is_replaced_rather_than_crashing, ::test_providers_survive_a_save_and_load_round_trip — конфиг хранит providers обобщённо, миграция идёт ДО отбрасывания неизвестных ключей (иначе обновление молча стирало бы ключи пользователя) и кладёт рядом config.json.pre-providers.bak, потому что обычный .bak перезаписывается ближайшим сохранением. AC-3: ✓ Qt: app/provider_settings_qt.py рисует строки по реестру, используется и в настройках, и в мастере; GTK: settings_gtk и setup_wizard_gtk перебирают all_providers() вместо перечисления DeepL и Microsoft. Проверено запуском под offscreen: SettingsDialog и SetupWizard строятся, круговой обход значений сохраняет оба провайдера и приоритет. AC-4: ✓ tests/test_translator_registry.py::test_the_preferred_provider_is_tried_first, ::test_a_failure_falls_through_to_the_next_provider, ::test_when_every_provider_fails_the_last_failure_is_returned_with_the_original, ::test_blank_input_is_returned_without_calling_a_provider — цепочка строится из реестра, наблюдаемое поведение прежнее; существующий tests/test_pipeline.py прошёл без правок ожиданий (менялась только форма фикстуры). AC-5: ✓ tests/test_translator_registry.py::test_an_unknown_provider_id_is_skipped_and_the_rest_still_work и ::test_a_provider_that_cannot_be_built_does_not_take_the_others_down — неизвестный id и падающий конструктор логируются и пропускаются, остальные работают. AC-6: ✓ tests/test_translator_registry.py::test_an_empty_registry_reports_no_backend_rather_than_raising — пустой реестр даёт error=no_backend и сохраняет оригинал текста, а не исключение. AC-7: ✓ 22 новых теста на реестр и миграцию; полный прогон 278 passed, 1 skipped (было 256). CI-храповик MIN_TESTS 257 -> 279. Negative: негативные пути проверены явными тестами, а не рассуждением — неизвестный провайдер, неизвестный приоритет, пустой реестр, падающий build, пустой и битый providers, пустой ввод. Отдельно: мастер первого запуска БОЛЬШЕ НЕ БЛОКИРУЕТ пользователя без ключа (раньше кнопка Далее была отключена до успешной сетевой проверки ключа, то есть игрок без ключа не мог дойти до приложения вовсе) — проверено запуском с пустым конфигом: next enabled = True. Domain: осмысленность вне тестов — до этой правки добавление провайдера означало правки в translator.py, config.py, двух диалогах настроек, двух мастерах и двух точках входа; пропуск любого места давал бэкенд, который работает, но не настраивается. Теперь провайдер объявляет себя один раз, и UI рисуется по объявлению. Это прямая подготовка к GigaChat, ради которого задача и делалась.
- 2026-08-20T23:07:06Z [implementation] — Побочно, вынужденно и по делу: гейт размера файла заставил разгрузить два раздутых модуля, и это ровно те извлечения, которые называл архитектурный аудит. settings_dialog.py 1011 -> 436: стиль (157 строк CSS) в app/qt_theme.py, виджет захвата горячей клавиши в app/hotkey_edit.py, вкладка About в app/about_tab_qt.py. setup_wizard.py 734 -> 440: страницы приветствия и готовности в app/wizard_pages_qt.py, общий стиль кнопки в app/wizard_style.py. Оба файла теперь под лимитом без исключений в гейте. При извлечении поймана и исправлена собственная ошибка: срез по границе следующего def захватил декоратор @staticmethod, принадлежавший СЛЕДУЮЩЕМУ методу, из-за чего _addon_source_path тихо перестал быть статическим. Обнаружено сверкой с git show HEAD, восстановлено. Для файла страниц мастера тот же захват дал висячий декоратор и синтаксическую ошибку — её показал линтер сразу. app/i18n.py (1020 строк) внесён в исключения гейта с явным обоснованием: это таблица строк, 166 ключей на три языка и около тридцати строк механизма; резать её пополам по произвольному ключу ради лимита — деформация ради метрики. Настоящее решение (вынести данные в app/locales/<lang>.py) заведено отдельной задачей i18n-split-locales, чтобы исключение не превратилось в молчаливое разрешение.
