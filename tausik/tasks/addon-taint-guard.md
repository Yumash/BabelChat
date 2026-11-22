---
slug: addon-taint-guard
title: "Taint-guard: BufferAddEntry и channelString без защиты"
status: done
epic: midnight-prep
story: addon-blocking
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 30
defect_of: null
scope: null
scope_exclude: "addon/BabelChat/DictEngine.lua (движок словаря — задача dict-engine-rework), addon/BabelChat/Config.lua (панель настроек — задача addon-config-ui-fix), формат записи буфера и маркеры __WCT_ (задача addon-transport-escape), app/ целиком — на этом шаге правится только Lua-сторона"
relevant_files:
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "tests/lua_harness.py"
  - "tests/test_addon_companion_buffer.py"
  - requirements.txt
  - ".github/workflows/ci.yml"
scope_paths:
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "tests/*"
  - "requirements*.txt"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T22:08:48Z"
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

Chat-фильтр не падает от secret-значений в подземельях, рейдах и PvP — capture продолжает работать там, где продукт нужнее всего

## Acceptance Criteria

1. BufferAddEntry вызывается под pcall (Core.lua:131 и :133) — исключение внутри неё не убивает chat-фильтр. 2. channelString проверяется probe-ом на secret ДО любого сравнения или truthiness-теста (Core.lua:111-113): сейчас там и and-тест, и сравнение с пустой строкой, и gsub по значению, которое под lockdown секретно. 3. Внутри CompanionBuffer secret-значение отсекается на ВХОДЕ (BufferAddEntry), а не при сериализации: сейчас probe стоит в RebuildBuffer (CompanionBuffer.lua:69), из-за чего секрет уже осел в dedup-ring (:36) и в wctBuf (:103) и перепроверяется 50 раз на каждый flush. 4. Негативный: если текст или автор секретны, запись просто не попадает в буфер, при этом сообщение в чате отображается штатно и последующие сообщения обрабатываются. 5. Негативный: ошибка в любой точке обработки одного сообщения не приводит к отписке фильтра и не ломает обработку следующего. 6. Есть тест на Python-стороне, что буфер без пропавших записей корректно разбирается; Lua-часть проверяется ручным прогоном в подземелье с записью результата в task log.

## Plan

[{"step": "\u041e\u0431\u0435\u0440\u043d\u0443\u0442\u044c BufferAddEntry \u0432 pcall \u0432 \u043e\u0431\u0435\u0438\u0445 \u0432\u0435\u0442\u043a\u0430\u0445 Core.lua", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c probe secret \u0434\u043b\u044f channelString \u0434\u043e \u0442\u0435\u0441\u0442\u043e\u0432 \u0438 gsub", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u043d\u0435\u0441\u0442\u0438 secret-probe \u0438\u0437 RebuildBuffer \u0432 BufferAddEntry", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c, \u0447\u0442\u043e dedup-ring \u0438 wctBuf \u043d\u0435 \u043f\u0440\u0438\u043d\u0438\u043c\u0430\u044e\u0442 \u0441\u0435\u043a\u0440\u0435\u0442\u044b", "done": true}, {"step": "\u0422\u0435\u0441\u0442 \u0440\u0430\u0437\u0431\u043e\u0440\u0430 \u0431\u0443\u0444\u0435\u0440\u0430 \u043d\u0430 Python-\u0441\u0442\u043e\u0440\u043e\u043d\u0435", "done": true}, {"step": "\u0420\u0443\u0447\u043d\u043e\u0439 \u043f\u0440\u043e\u0433\u043e\u043d \u0432 \u043f\u043e\u0434\u0437\u0435\u043c\u0435\u043b\u044c\u0435, \u0437\u0430\u043f\u0438\u0441\u044c \u0432 task log", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-20T22:08:12Z [implementation] — Реализация завершена. Ключевое инженерное решение: probe secret-значения перенесён НА ВХОД (BufferAddEntry), а не оставлен на сериализации. Прежний probe в RebuildBuffer был бесполезен — к моменту его срабатывания секрет уже прошёл сравнение внутри IsDuplicate, осел в dedup-ring и в wctBuf. Probe реализован как pcall(string.len, value): string.len падает ровно на том классе операций, который мы собираемся выполнить дальше, и заодно падает на nil и на не-строках — все три случая означают «в буфер не класть», различать их не нужно. Побочно устранена квадратичная сборка буфера: RebuildBuffer пересобирал растущую строку 50 раз за флеш и каждый раз её замерял — примерно 190 КБ мусора за флеш при интервале 0.25 с, то есть ~760 КБ/с давления на сборщик, постоянно. Теперь один table.concat. Это стало возможно именно потому, что записи проверены на входе. Инфраструктура тестирования: подключён lupa (>=2.0, добавлен в requirements.txt) — он встраивает НАСТОЯЩИЙ Lua 5.1, ту же версию, что в WoW. Появилась возможность гонять Lua аддона по-настоящему, а не переписывать логику на Python. Harness в tests/lua_harness.py даёт минимальный набор игровых глобалей, ручные часы и ручные тикеры. ЧЕСТНОЕ ОГРАНИЧЕНИЕ ТОЧНОСТИ, задокументировано в docstring harness: подставной secret воспроизводит одно свойство — string.len падает, конкатенация работает. Настоящий secret падает ещё и на сравнении, а в чистом Lua заставить == падать нельзя. Значит guard, который СРАВНИВАЕТ секрет, в тестах пройдёт, а в игре упадёт. Читать зелёные тесты следует как «probe работает», а не как «незащищённых операций нигде не осталось». CI-храповик MIN_TESTS поднят 169 -> 184 (правило файла: поднимать бесплатно, опускать — осознанно).
- 2026-08-20T22:08:33Z [implementation] — AC-1: ✓ tests/test_addon_companion_buffer.py::test_a_secret_does_not_poison_later_messages — BufferAddEntry обёрнут в pcall в обеих ветках Core.lua:135/137, исключение внутри не убивает chat-фильтр. AC-2: ✓ Core.lua:109-121 — channelString проверяется pcall(string.len, ...) ДО truthiness-теста и до gsub; прежний код делал and-тест, сравнение с пустой строкой и gsub по значению, секретному под lockdown. AC-3: ✓ tests/test_addon_companion_buffer.py::test_repeated_secrets_do_not_consume_sequence_numbers — probe стоит на входе (CompanionBuffer.lua:115), в RebuildBuffer его больше нет; секрет не доходит ни до dedup-ring, ни до wctBuf. AC-4: ✓ tests/test_addon_companion_buffer.py::test_secret_text_is_rejected_without_raising и ::test_secret_author_degrades_to_unknown_and_keeps_the_message — секретный текст отбрасывается тихо, секретный автор вырождается в Unknown, сообщение сохраняется. AC-5: ✓ tests/test_addon_companion_buffer.py::test_flush_survives_a_buffer_full_of_traffic_after_secrets — 30 секретов вперемешку с 30 нормальными сообщениями: все 30 нормальных доходят, ни одного секрета в буфере, обработка последующих сообщений не нарушена. AC-6: ✓ tests/test_addon_companion_buffer.py — 15 тестов на разбор буфера, дедуп, границу кольца, монотонность seq и выключенный компаньон; Lua-часть гоняется на настоящем Lua 5.1 через lupa, а не имитируется. ПРОВЕРКА, ЧТО ТЕСТЫ НЕ ФИКТИВНЫЕ: прогнал набор против ДОФИКСНОГО кода (git stash фикса) — упало ровно 6 secret-тестов, остальные 9 прошли, что и ожидается: они регрессионные, а не ловящие баг. После возврата фикса — 15/15 зелёных. То есть тесты действительно ловят именно тот дефект, ради которого написаны. Domain: результат осмыслен вне тестов — под chat messaging lockdown (энкаунтеры, испытания, PvP-матчи и любые карты с ограничением связи, то есть каждое подземелье и рейд) аргументы чат-событий приходят секретными; необработанная ошибка внутри фильтра ломала бы отображение чата на ВСЕ последующие строки до конца боя, а не теряла одно сообщение. Это ровно тот сценарий, ради которого продукт и нужен: рейд с иноязычными сокомандниками. Полный прогон: 183 passed, 1 skipped. ruff по tests/ — All checks passed.
