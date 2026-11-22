---
slug: review-fixes-providers
title: "Дефекты второго ревью: беcключевой провайдер, утечки чата в лог, необработанные исключения"
status: done
epic: midnight-prep
story: companion-defects
complexity: complex
role: developer
stack: python
tier: substantial
call_budget: 140
defect_of: translator-gigachat
scope: null
scope_exclude: "Lua-сторона аддона не трогается. Структура реестра провайдеров не пересматривается — чинятся конкретные дефекты. Разбиение i18n на локали — отдельная задача i18n-split-locales. Классификация каналов — companion-channel-mapping."
relevant_files:
  - "app/translators/base.py"
  - "app/translators/service.py"
  - "app/translators/gigachat_provider.py"
  - "app/translators/mymemory_provider.py"
  - "app/provider_settings_qt.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/pipeline.py"
  - "app/glossary.py"
  - "app/settings_dialog.py"
  - "app/main.py"
  - "app/i18n.py"
  - "app/native_scanner.py"
  - "app/memory_reader_windows.py"
  - "app/debug_log.py"
  - "tests/test_translator_registry.py"
  - "tests/test_translator_gigachat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_native_scanner.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/translators/*"
  - "app/provider_settings_qt.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/pipeline.py"
  - "app/glossary.py"
  - "app/cache.py"
  - "app/settings_dialog.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/native_scanner.py"
  - "app/memory_reader_windows.py"
  - "app/debug_log.py"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:52:41Z"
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

Устранены дефекты, найденные вторым адверсариальным ревью в задачах translator-gigachat, sec-chat-log-privacy и sec-dll-hijack: беcключевой провайдер реально сохраняется и работает, текст чата не попадает в лог выше DEBUG нигде, ни один путь ошибки не выбрасывает необработанное исключение в поток перевода

## Acceptance Criteria

1. БЛОКИРУЮЩЕЕ: беcключевой провайдер сохраняется в конфиг. Все три пути сохранения (Qt-настройки, GTK-настройки, GTK-мастер) считают провайдера настроенным по признаку «есть хоть одно непустое значение», а у MyMemory единственное поле необязательное — значит он НИКОГДА не попадает в providers, TranslatorService его не строит, и заявленный беcключевой fallback не существует. Следствие на чистой установке: providers пуст, any_configured ложно, мастер первого запуска запускается заново бесконечно. 2. БЛОКИРУЮЩЕЕ: текст чата не пишется в лог выше DEBUG НИГДЕ. Предыдущая правка понизила только шесть строк в блоке разбора; остались pipeline.py (перевод, вызов провайдера, результат, расширение сленга) и glossary.py. Проверяется поведенческим тестом на ВКЛЮЧЁННОМ канале, а не поиском по исходнику. 3. БЛОКИРУЮЩЕЕ: неверный путь к сертификату даёт requests OSError, а не RequestException — он пролетает мимо обработчиков и убивает поток перевода. 4. БЛОКИРУЮЩЕЕ: TranslatorService не падает на записи providers со значением null. 5. Высокое: MyMemory не пишет в лог текст сообщения и e-mail пользователя через строку исключения. 6. Высокое: MyMemory не выдаёт служебный текст ошибки API за успешный перевод — при HTTP 200 с responseStatus 429 или 403 в поле перевода лежит предупреждение о лимите, оно попадает в оверлей И кэшируется на семь суток. 7. Высокое: кнопка очистки кэша чистит ТУ базу, которой пользуется работающий пайплайн, и сбрасывает in-memory LRU. 8. Высокое: дескриптор процесса не течёт при неудачном скане. 9. Среднее: load_scanner переживает библиотеку без нужного экспорта; GigaChat не подменяет настоящую ошибку на max_retries_exceeded; MyMemory переживает ответ, где корень JSON не объект. 10. Слабые тесты заменены поведенческими: grep по исходнику давал ложную уверенность и пропустил дефект 2.

## Plan

[{"step": "\u041f\u043e\u0432\u0435\u0434\u0435\u043d\u0447\u0435\u0441\u043a\u0438\u0435 \u0442\u0435\u0441\u0442\u044b, \u0432\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u044f\u0449\u0438\u0435 \u0432\u0441\u0435 \u0431\u043b\u043e\u043a\u0438\u0440\u0443\u044e\u0449\u0438\u0435 \u0434\u0435\u0444\u0435\u043a\u0442\u044b", "done": true}, {"step": "\u0421\u043e\u0445\u0440\u0430\u043d\u0435\u043d\u0438\u0435 \u0431\u0435c\u043a\u043b\u044e\u0447\u0435\u0432\u043e\u0433\u043e \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430 \u0432\u043e \u0432\u0441\u0435\u0445 \u0442\u0440\u0451\u0445 \u043f\u0443\u0442\u044f\u0445", "done": true}, {"step": "\u041f\u043e\u043b\u043d\u0430\u044f \u0437\u0430\u0447\u0438\u0441\u0442\u043a\u0430 \u0442\u0435\u043a\u0441\u0442\u0430 \u0447\u0430\u0442\u0430 \u0438\u0437 \u043b\u043e\u0433\u043e\u0432 \u0432\u044b\u0448\u0435 DEBUG", "done": true}, {"step": "\u041e\u0431\u0440\u0430\u0431\u043e\u0442\u043a\u0430 OSError \u043e\u0442 \u0431\u0438\u0442\u043e\u0433\u043e \u043f\u0443\u0442\u0438 \u043a \u0441\u0435\u0440\u0442\u0438\u0444\u0438\u043a\u0430\u0442\u0443 \u0438 null-\u0437\u0430\u043f\u0438\u0441\u0438 \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430", "done": true}, {"step": "MyMemory: \u043d\u0435 \u043b\u043e\u0433\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0442\u0435\u043a\u0441\u0442, \u043d\u0435 \u0432\u044b\u0434\u0430\u0432\u0430\u0442\u044c \u043e\u0448\u0438\u0431\u043a\u0443 API \u0437\u0430 \u043f\u0435\u0440\u0435\u0432\u043e\u0434, \u043f\u0435\u0440\u0435\u0436\u0438\u0442\u044c \u043d\u0435-\u043e\u0431\u044a\u0435\u043a\u0442", "done": true}, {"step": "\u041a\u044d\u0448: \u0447\u0438\u0441\u0442\u0438\u0442\u044c \u0442\u0443 \u0436\u0435 \u0431\u0430\u0437\u0443 \u0438 LRU", "done": true}, {"step": "\u0423\u0442\u0435\u0447\u043a\u0430 \u0434\u0435\u0441\u043a\u0440\u0438\u043f\u0442\u043e\u0440\u0430, load_scanner, \u043f\u043e\u0434\u043c\u0435\u043d\u0430 \u043e\u0448\u0438\u0431\u043a\u0438 \u0432 GigaChat", "done": true}, {"step": "\u0417\u0430\u043c\u0435\u043d\u0438\u0442\u044c grep-\u0442\u0435\u0441\u0442\u044b \u043d\u0430 \u043f\u043e\u0432\u0435\u0434\u0435\u043d\u0447\u0435\u0441\u043a\u0438\u0435", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-20T23:52:13Z [implementation] — AC-1: ✓ tests/test_translator_registry.py::test_a_keyless_provider_survives_being_saved — все три пути сохранения теперь считают провайдера настроенным, если у него есть значения ИЛИ он объявлен беcключевым. Проверено запуском: диалог настроек, к которому не притронулись, сохраняет providers = ['mymemory']. До правки MyMemory не попадал в конфиг НИКОГДА, потому что его единственное поле необязательное — то есть заявленный беcключевой fallback физически не существовал, а на чистой установке мастер первого запуска уходил в бесконечный цикл. AC-2: ✓ tests/test_debug_log_privacy.py::test_an_enabled_channel_message_is_not_quoted_at_info, ::test_an_enabled_channel_message_is_not_quoted_at_info_even_when_translated, ::test_the_message_is_still_available_at_debug — понижены оставшиеся точки в pipeline.py (перевод с автоопределением и без, расширение сленга, расширение терминов WoW, вызов провайдера, результат) и в glossary.py; отдельно service.py перестал переписывать в лог текст ошибки провайдера, потому что MyMemory кладёт туда URL запроса, а это GET — в URL лежат и сообщение, и e-mail. AC-3: ✓ tests/test_translator_gigachat.py::test_an_unreadable_certificate_path_does_not_escape_the_provider — requests на нечитаемом CA-бандле бросает голый OSError, а не RequestException; без обработчика он вылетал из провайдера и убивал поток перевода. AC-4: ✓ tests/test_translator_registry.py::test_a_null_provider_entry_does_not_crash_construction и ::test_a_provider_entry_of_the_wrong_type_is_ignored — запись providers со значением null больше не роняет запуск; та же терпимость добавлена в configured_ids, чтобы обе стороны отвечали одинаково. AC-5: ✓ tests/test_translator_gigachat.py::test_mymemory_does_not_log_the_message_or_the_email — в лог и в поле ошибки уходит только КЛАСС исключения. AC-6: ✓ tests/test_translator_gigachat.py::test_an_api_complaint_is_not_passed_off_as_a_translation (три формы), ::test_a_warning_with_an_ok_status_is_still_not_a_translation, ::test_a_refusal_that_is_not_a_quota_reports_the_status, ::test_a_json_array_body_does_not_crash — MyMemory отвечает HTTP 200 и кладёт жалобу в поле перевода; принимать её значило показать предупреждение в оверлее И закэшировать на семь суток как перевод. AC-7: ✓ проверено запуском: кнопка очистки идёт через колбэк, который отдаёт работающий пайплайн (TranslationPipeline.clear_cache -> TranslationCache.clear, чистит и SQLite, и LRU в памяти). Раньше открывалась ВТОРАЯ база по пути по умолчанию — не обязательно та, которой пользуется приложение, — а LRU продолжал отдавать те самые сообщения, которые попросили забыть. Если пайплайна нет, кнопка честно говорит об этом, а не рапортует об успехе. AC-8: ✓ дескриптор процесса освобождается в finally; скан вынесен в отдельную функцию. Раньше close_process стоял только на успешном пути, а исключение глоталось — при выходе из WoW посреди скана (обычный случай) дескриптор утекал каждые две секунды. AC-9: ✓ tests/test_native_scanner.py::test_a_library_missing_our_export_is_skipped_not_fatal, tests/test_translator_gigachat.py::test_a_repeated_server_error_reports_itself_not_max_retries, ::test_a_json_array_body_does_not_crash. AC-10: ✓ заменены слабые тесты: grep по pipeline.py на logger.info в одной физической строке (пропускал многострочные вызовы и переменные с другими именами — именно так дефект 2 и уцелел), тавтология про равенство константы флагов (прошла бы, даже если флаги вообще не передавать в CDLL) и тест, который всегда пропускался через pytest.skip. Вместо них — поведенческие: реальный пайплайн и чтение реальных записей лога, подмена ctypes.CDLL с проверкой ФАКТИЧЕСКИ переданного winmode, обязательное наличие библиотеки в Windows-сборке. Negative: проверено, что новые тесты ловят регрессию — вернул одну из понижённых строк обратно на INFO и прогнал набор: падает 2 теста, после отката 12/12 зелёных. Это та самая строка, которую grep-тест не видел. Domain: осмысленность вне тестов — три из четырёх блокирующих дефектов находятся в коде, который я закрыл сегодня как готовый, и все три невидимы в счастливом пути: беcключевой провайдер «работает», пока не посмотришь в конфиг; логи «чистые», пока не включишь INFO и не пришлёшь их в поддержку; сертификат «настроен», пока флешку не вынули. Их нашло только независимое ревью. Полный прогон: 367 passed, 1 skipped (было 349). ruff чистый. CI-храповик 350 -> 368.
- 2026-08-20T23:52:30Z [implementation] — Root cause (regression): все четыре блокирующих дефекта — следствие одного и того же способа рассуждения. Проверка свойства подменялась проверкой ПРОКСИ этого свойства, удобного в момент написания: «настроен ли провайдер» подменялось на «есть ли непустое значение» (и беcключевой провайдер выпал); «нет ли текста чата в логах» подменялось на grep по одной физической строке (и многострочные вызовы уцелели); «обработаны ли ошибки сети» подменялось на перечисление исключений requests (и голый OSError от нечитаемого CA-бандла прошёл мимо); «переживёт ли служба плохой конфиг» проверялось на плохом СОДЕРЖИМОМ записи, но не на плохой ФОРМЕ записи. Prevention: когда проверяемое свойство формулируется как утверждение о поведении («в логе нет текста сообщения»), тест обязан это поведение исполнить, а не искать его признаки в исходнике; когда вводится флаг вроде keyless, надо пройти по всем местам, где решается тот же вопрос, а не только по тому, где флаг объявлен — здесь их было три, и все три были неправы одинаково.
