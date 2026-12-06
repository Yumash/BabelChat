---
slug: sec-chat-log-privacy
title: "Приватность: чужие шёпоты пишутся на диск в обход фильтра каналов"
status: done
epic: midnight-prep
story: security-hardening
complexity: complex
role: developer
stack: python
tier: substantial
call_budget: 70
defect_of: null
scope: null
scope_exclude: "Реестр переводчиков, нативный сканер и Lua-сторона не трогаются. Классификация каналов — задача companion-channel-mapping."
relevant_files:
  - "app/debug_log.py"
  - "app/memory_reader_windows.py"
  - "app/memory_reader_linux.py"
  - "app/pipeline.py"
  - "app/config.py"
  - "app/cache.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/settings_dialog.py"
  - "app/i18n.py"
  - README.md
  - README_ru.md
  - "tests/test_debug_log_privacy.py"
  - "tests/test_addon_companion_contract.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/debug_log.py"
  - "app/memory_reader_windows.py"
  - "app/memory_reader_linux.py"
  - "app/pipeline.py"
  - "app/config.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/i18n.py"
  - "app/cache.py"
  - README.md
  - README_ru.md
  - "docs/user/*"
  - ".github/workflows/*"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:30:52Z"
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

Личная переписка третьих лиц не оседает на диске вопреки настройкам пользователя, и пользователь знает, что именно уходит наружу

## Acceptance Criteria

1. Сырой лог чата больше не пишется безусловно: сейчас каждая полезная нагрузка аддона — событие, автор, полный текст — дописывается в файл рядом с исполняемым файлом без единого флага, то есть шёпоты и гильдейский чат третьих лиц ложатся на диск открытым текстом. После починки запись включается только явным отладочным флагом. 2. Строка Parsed уровня INFO с автором и текстом перенесена НИЖЕ фильтра каналов и понижена до DEBUG: сейчас она стоит на 16 строк выше фильтра, поэтому пользователь, снявший галку Шёпот, всё равно получает шёпоты в логе. 3. Негативный: при выключенном отладочном флаге файл сырого лога не создаётся вовсе — покрыто тестом. 4. Негативный: сообщение из выключенного канала не появляется ни в одном логе — покрыто тестом. 5. В README и README_ru есть раздел о приватности: какой текст уходит, какому провайдеру, что шёпоты входят в объём передаваемого, и как это отключить. 6. В настройках есть кнопка очистки кэша переводов — кэш хранит исходные тексты чужих сообщений семь суток. 7. pytest зелёный, число тестов не уменьшилось.

## Plan

[{"step": "\u0422\u0435\u0441\u0442-\u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440\u0438\u0437\u0430\u0446\u0438\u044f: \u0447\u0442\u043e \u0438 \u043a\u0443\u0434\u0430 \u043f\u0438\u0448\u0435\u0442\u0441\u044f \u0441\u0435\u0439\u0447\u0430\u0441", "done": true}, {"step": "\u0417\u0430\u0433\u0435\u0439\u0442\u0438\u0442\u044c \u0441\u044b\u0440\u043e\u0439 \u043b\u043e\u0433 \u0437\u0430 \u043e\u0442\u043b\u0430\u0434\u043e\u0447\u043d\u044b\u0439 \u0444\u043b\u0430\u0433", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u043d\u0435\u0441\u0442\u0438 \u043b\u043e\u0433 Parsed \u043d\u0438\u0436\u0435 \u0444\u0438\u043b\u044c\u0442\u0440\u0430 \u043a\u0430\u043d\u0430\u043b\u043e\u0432 \u0438 \u043f\u043e\u043d\u0438\u0437\u0438\u0442\u044c \u0434\u043e DEBUG", "done": true}, {"step": "\u041a\u043d\u043e\u043f\u043a\u0430 \u043e\u0447\u0438\u0441\u0442\u043a\u0438 \u043a\u044d\u0448\u0430 \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u043e\u0432 \u0432 \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430\u0445", "done": true}, {"step": "\u0420\u0430\u0437\u0434\u0435\u043b \u043e \u043f\u0440\u0438\u0432\u0430\u0442\u043d\u043e\u0441\u0442\u0438 \u0432 README \u0438 README_ru", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b \u043d\u0430 \u043e\u0431\u0430 \u043d\u0435\u0433\u0430\u0442\u0438\u0432\u043d\u044b\u0445 \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u044f", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-20T23:30:27Z [implementation] — AC-1: ✓ tests/test_debug_log_privacy.py::test_the_trace_is_off_unless_it_is_switched_on, ::test_nothing_is_written_while_the_trace_is_off, ::test_switching_it_on_records_the_line, ::test_switching_it_off_stops_new_lines — сырая трасса вынесена в app/debug_log.py и включается только флагом debug_capture_trace. Раньше каждая полезная нагрузка аддона дописывалась в babelchat_raw.log безусловно. AC-2: ✓ tests/test_debug_log_privacy.py::test_no_pipeline_log_quotes_chat_above_debug и ::test_the_parsed_line_sits_below_the_channel_filter — строка Parsed перенесена НИЖЕ фильтра каналов и понижена до DEBUG. Заодно понижены ещё пять строк уровня INFO, цитировавших текст сообщения (пропуск своего сообщения, игнор словарной записи, пропуск по своему языку, начало перевода, определение своего языка) — уровень INFO должен говорить, что делает приложение, а не пересказывать чужие разговоры. AC-3: ✓ tests/test_debug_log_privacy.py::test_nothing_is_written_while_the_trace_is_off — при выключенном флаге файл не создаётся вовсе. AC-4: ✓ tests/test_debug_log_privacy.py::test_a_whisper_from_a_disabled_channel_never_reaches_the_log — сквозная проверка на реальном TranslationPipeline при уровне DEBUG (самом громком, который пользователь может включить): шёпот при снятой галке Шёпот не оставляет следа своего текста нигде. AC-5: ✓ README.md и README_ru.md — раздел о приватности: что отправляется, кому, что хранится локально и сколько, что НЕ хранится, отдельное предупреждение про шёпоты (включены по умолчанию) и указание, что установка без компаньона исходящего трафика не создаёт вовсе. AC-6: ✓ app/cache.py::TranslationCache.clear плюс кнопка в настройках; проверено запуском под offscreen — кнопка возвращает число удалённых записей. Кэш хранит исходный текст чужих сообщений семь суток, и пользователь не должен искать и удалять файл SQLite руками. AC-7: ✓ полный прогон 335 passed, 1 skipped (было 324); ruff чистый; CI-храповик 325 -> 336. Negative: три негативных сценария проверены исполнением — выключенная трасса не создаёт файл, недоступный путь ОТКЛЮЧАЕТ трассу вместо падения (::test_an_unwritable_path_disables_the_trace_instead_of_crashing), сообщение из выключенного канала не попадает в лог даже на DEBUG. НАЙДЕНО СОБСТВЕННЫМ ТЕСТОМ, чего не показало ревью: строка logger.debug("New line: %s", line[:120]) в начале _on_new_line логировала СЫРУЮ строку до разбора и, следовательно, до фильтра каналов. Формально DEBUG, но AC требует «ни в одном логе», и требование правильное: пользователь снял галку с канала, это явное указание про содержимое этого канала. Заменено на логирование длины строки без текста — диагностика «строка пришла» текста не требует, а для текста есть отдельная опт-ин трасса. ПОБОЧНО ИСПРАВЛЕН ТЕСТ-ПОДПОРКА: фикстура в tests/test_addon_companion_contract.py патчила RAW_LOG_FILE во временный каталог, чтобы прогон тестов не писал стенограммы чата в рабочую папку. Это тест компенсировал дефект вместо того, чтобы дефекта не было. Патч убран — трасса теперь выключена по умолчанию. Domain: осмысленность вне тестов — под GDPR пользователь здесь оператор данных, и он об этом не знал: приложение писало на диск открытым текстом личную переписку третьих лиц вопреки его же настройкам каналов. Раздел о приватности и кнопка очистки кэша — не украшение, а то, без чего он не может выполнить ни собственные обязательства, ни просьбу «удали, что там про меня».
