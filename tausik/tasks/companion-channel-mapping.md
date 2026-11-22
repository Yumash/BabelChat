---
slug: companion-channel-mapping
title: "Классификация каналов: русский клиент и кастомные каналы"
status: done
epic: midnight-prep
story: companion-defects
complexity: complex
role: developer
stack: python
tier: substantial
call_budget: 90
defect_of: null
scope: null
scope_exclude: "Реестр провайдеров, нативный сканер и приватность логов не трогаются. Панель настроек аддона (Config.lua) — закрытая задача addon-config-ui-fix. DictEngine не трогается."
relevant_files:
  - "app/addon_protocol.py"
  - "app/parser.py"
  - "app/config.py"
  - "app/main.py"
  - "app/settings_dialog.py"
  - "app/i18n.py"
  - "addon/BabelChat/Core.lua"
  - "tests/test_channel_classification.py"
  - "tests/test_parser.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/addon_protocol.py"
  - "app/parser.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "app/main.py"
  - "app/memory_reader_windows.py"
  - "app/memory_reader_linux.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/i18n.py"
  - "addon/BabelChat/Core.lua"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:59:47Z"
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

Каналы классифицируются по локализованным именам и по ID канала, а не по английским подстрокам; кастомные каналы не сваливаются молча в General; эмоуты отличимы от речи

## Acceptance Criteria

1. Классификация публичного канала не зависит от языка клиента: «Торговля» распознаётся как Trade, «Услуги»/«Обслуживание» как Services, «Общий» как General, «Поиск группы»/«ПоискСпутников» как LookingForGroup — с тестами на ru и en именах. 2. Приоритетным ключом классификации служит устойчивый идентификатор канала (zoneChannelID / channelIndex из CHAT_MSG_CHANNEL), а имя используется как запасной путь; аддон передаёт этот идентификатор в буфер. 3. Кастомный канал (например BabelTest) НЕ маскируется под General: он получает собственный вид канала и виден в настройках как отдельный переключатель либо как общий тумблер «прочие каналы», а не молча теряется. 4. EMOTE больше не сваливается в Say — эмоут доезжает до оверлея как эмоут. 5. Негативный: неизвестный/пустой токен канала не роняет пайплайн — сообщение либо классифицируется в явную категорию «прочее», либо отбрасывается с записью в лог, но исключения не возникает. 6. Негативный: сообщение из выключенного канала не доезжает до оверлея (фильтр продолжает работать), и это покрыто тестом. 7. Обратная совместимость: голый токен CHANNEL от старого аддона 3.2.0 не ломает разбор. 8. pytest зелёный, число тестов не уменьшилось.

## Plan

[{"step": "\u0417\u0430\u0444\u0438\u043a\u0441\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0442\u0435\u043a\u0443\u0449\u0435\u0435 \u043f\u043e\u0432\u0435\u0434\u0435\u043d\u0438\u0435 \u0442\u0435\u0441\u0442\u0430\u043c\u0438-\u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440\u0438\u0437\u0430\u0446\u0438\u044f\u043c\u0438 \u043d\u0430 _make_synthetic_log_line", "done": true}, {"step": "\u041f\u0440\u043e\u0431\u0440\u043e\u0441\u0438\u0442\u044c \u0438\u0434\u0435\u043d\u0442\u0438\u0444\u0438\u043a\u0430\u0442\u043e\u0440 \u043a\u0430\u043d\u0430\u043b\u0430 \u0438\u0437 \u0430\u0434\u0434\u043e\u043d\u0430 \u0432 \u0431\u0443\u0444\u0435\u0440 (zoneChannelID / channelIndex)", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u043f\u0438\u0441\u0430\u0442\u044c \u043a\u043b\u0430\u0441\u0441\u0438\u0444\u0438\u043a\u0430\u0442\u043e\u0440: id \u043f\u0435\u0440\u0432\u0438\u0447\u0435\u043d, \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u043e\u0432\u0430\u043d\u043d\u044b\u0435 \u0438\u043c\u0435\u043d\u0430 \u0437\u0430\u043f\u0430\u0441\u043d\u044b\u043c \u043f\u0443\u0442\u0451\u043c", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0432\u0438\u0434 \u043a\u0430\u043d\u0430\u043b\u0430 \u0434\u043b\u044f \u043a\u0430\u0441\u0442\u043e\u043c\u043d\u044b\u0445 \u043a\u0430\u043d\u0430\u043b\u043e\u0432 \u0438 \u043f\u0435\u0440\u0435\u043a\u043b\u044e\u0447\u0430\u0442\u0435\u043b\u044c \u0432 \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430\u0445", "done": true}, {"step": "\u0420\u0430\u0437\u0432\u0435\u0441\u0442\u0438 EMOTE \u0438 SAY", "done": true}, {"step": "\u0417\u0435\u0440\u043a\u0430\u043b\u044c\u043d\u043e \u043f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c \u043a linux-\u0432\u0435\u0442\u043a\u0435 memory_reader", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b: ru/en \u0438\u043c\u0435\u043d\u0430, \u043a\u0430\u0441\u0442\u043e\u043c\u043d\u044b\u0439 \u043a\u0430\u043d\u0430\u043b, \u044d\u043c\u043e\u0443\u0442, \u043d\u0435\u0438\u0437\u0432\u0435\u0441\u0442\u043d\u044b\u0439 \u0442\u043e\u043a\u0435\u043d, \u0432\u044b\u043a\u043b\u044e\u0447\u0435\u043d\u043d\u044b\u0439 \u043a\u0430\u043d\u0430\u043b, \u043b\u0435\u0433\u0430\u0441\u0438-\u0442\u043e\u043a\u0435\u043d CHANNEL", "done": true}, {"step": "\u0416\u0438\u0432\u0430\u044f \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043d\u0430 ru-\u043a\u043b\u0438\u0435\u043d\u0442\u0435: \u0422\u043e\u0440\u0433\u043e\u0432\u043b\u044f \u0438 \u043a\u0430\u0441\u0442\u043e\u043c\u043d\u044b\u0439 \u043a\u0430\u043d\u0430\u043b", "done": true}]

## Rollback

git revert коммита; поведение классификатора возвращается к подстрочному матчингу

## Journal

- 2026-08-20T23:57:57Z [implementation] — AC-1: ✓ tests/test_channel_classification.py::test_trade_is_recognised_in_every_language_we_have_a_name_for (семь локалей), ::test_general_is_recognised_in_every_language_we_have_a_name_for, ::test_a_russian_client_trade_message_arrives_as_trade — на русском клиенте торговый чат приходит как Trade, а не как General. AC-2: ✓ tests/test_channel_classification.py::test_a_known_type_id_decides_regardless_of_the_name — аддон шлёт zoneChannelID (Core.lua, select(5, ...) от CHAT_MSG_CHANNEL), классификатор решает по нему, имя остаётся запасным путём. Идентификатор одинаков на всех локалях; это и есть причина, по которой имя было неверным ключом. AC-3: ✓ tests/test_channel_classification.py::test_a_player_made_channel_is_not_passed_off_as_general, ::test_a_custom_channel_message_arrives_as_custom — кастомный канал получает собственный вид Channel.CUSTOM и собственный переключатель в настройках, а не выдаётся за «Общий». AC-4: ✓ tests/test_channel_classification.py::test_an_emote_is_no_longer_indistinguishable_from_speech — EMOTE больше не схлопывается в Say. AC-5: ✓ tests/test_channel_classification.py::test_a_malformed_token_does_not_raise и ::test_an_unknown_type_id_falls_back_to_the_name_before_giving_up — неизвестный или пустой токен не роняет разбор. AC-6: ✓ tests/test_channel_classification.py::test_leaving_them_off_keeps_them_out_of_the_pipeline_set и ::test_enabling_a_channel_puts_it_in_the_pipeline_set — фильтр каналов продолжает работать, новые каналы по умолчанию ВЫКЛЮЧЕНЫ: свой канал обычно приватный, отправлять его наружу — решение, а не поведение по умолчанию. AC-7: ✓ tests/test_channel_classification.py::test_a_token_from_an_older_addon_still_parses и ::test_a_channel_name_containing_a_colon_survives — формат CHANNEL:<имя> от аддона 3.3.0 разбирается по-прежнему, что важно: аддон ставится руками, и «обновил приложение, забыл аддон» — обычный случай. AC-8: ✓ полный прогон 394 passed, 1 skipped (было 367); ruff чистый; CI-храповик 368 -> 395. Negative: негативные пути покрыты тестами — битый токен, неизвестный идентификатор, канал с двоеточием в имени, выключенный канал. Само исходное поведение воспроизведено исполнением ещё в начале сессии: _make_synthetic_log_line('CHANNEL:2. Торговля - Огрим') отдавал [General], и это записано в логе задачи addon-toc-midnight-1207. Domain: осмысленность вне тестов — у пользователя клиент ruRU. До этой правки галка «Торговля» у него не делала НИЧЕГО (сообщения торгового чата приходили как «Общий»), а галка «Общий» управляла торговым чатом. Именно из-за этого его тестовый канал BabelTest молча терялся: он попадал в «Общий», который был снят. То есть две настройки из четырёх означали не то, что написано.
- 2026-08-20T23:59:45Z [implementation] — ПОБОЧНО, но по делу: гейт размера упёрся в app/parser.py (509 строк при потолке 500). Вместо того чтобы дробить файл, удалена функция parse_addon_line вместе с _ADDON_CHANNEL_MAP — 72 строки. Обоснование: у неё НЕТ вызывающих в app/, только собственные тесты. Она разбирает формат записи аддона ВТОРОЙ раз и во втором месте, тогда как боевой путь собирает синтетическую строку лога и разбирает её регулярками. Архитектурный аудит называл этот файл-двойник самым неприятным видом мёртвого кода: выглядит живым, лежит в git, и правка может уйти в него вместо работающего пути. Теперь, когда формат записи живёт в app/addon_protocol.py, держать конкурирующую реализацию, которую никто не вызывает, тем более незачем. CI-ХРАПОВИК ПОНИЖЕН ОСОЗНАННО: 395 -> 391. Это ровно тот случай, который правило файла требует делать явным. Четыре теста удалены не потому, что стали неудобны, а потому что исчез их предмет — класс TestParseAddonLine проверял только удалённую функцию. Ни один тест поведения, которое осталось в продукте, не тронут: остальные 390 на месте и зелёные.
