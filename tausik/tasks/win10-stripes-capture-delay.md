---
slug: win10-stripes-capture-delay
title: "Белые полосы в настройках и минутная задержка захвата у тестировщика"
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
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/main.py"
  - "app/memory_reader_windows.py"
  - "app/memory_scan_windows.py"
  - "app/overlay.py"
  - "app/qt_theme.py"
  - "tests/test_memory_reader_diagnosis.py"
  - "tests/test_native_scanner.py"
  - "tests/test_qt_theme_paints.py"
scope_paths:
  - "app/*.py"
  - "app/locales/*"
  - "tests/*"
  - "docs/user/*"
  - build.spec
  - ".github/workflows/ci.yml"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T11:57:01Z"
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

Понять и устранить две находки тестирования: светлые полосы в окне настроек на Windows 10 и захват сообщений с задержкой в минуту, который на деле идёт файловым путём вместо памяти

## Acceptance Criteria

1. Белые полосы в настройках на Windows 10 воспроизведены измеримо (снимок окна, подсчёт светлых пикселей), причина названа, и после исправления тот же замер их не находит. 2. Причина задержки 50-60 секунд и разом пришедших сообщений после закрытия игры установлена: показано, каким путём шли сообщения на самом деле, и почему второй путь не подключился. 3. Пользователю видно, что происходит: если приложение не может читать память WoW, оно говорит причину и что сделать. 4. Ошибка при пустом результате чтения памяти: если открыть процесс WoW нельзя, приложение обязано назвать причину, а не молчать; тест на этот случай падает, если причину убрать. 5. Ошибка при неверном замере: подсчёт светлых пикселей обязан находить полосу, если её вернуть, что проверяется мутацией.

## Plan

[{"step": "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u043f\u043e\u043b\u043e\u0441\u044b \u0438\u0437\u043c\u0435\u0440\u0438\u043c\u043e \u0438 \u043d\u0430\u0439\u0442\u0438 \u043f\u0440\u0438\u0447\u0438\u043d\u0443", "done": true}, {"step": "\u0420\u0430\u0437\u043e\u0431\u0440\u0430\u0442\u044c \u043f\u0443\u0442\u044c \u0437\u0430\u0445\u0432\u0430\u0442\u0430: \u043f\u043e\u0447\u0435\u043c\u0443 \u043f\u0430\u043c\u044f\u0442\u044c \u043d\u0435 \u043f\u043e\u0434\u043a\u043b\u044e\u0447\u0438\u043b\u0430\u0441\u044c, \u0430 \u0444\u0430\u0439\u043b \u0434\u0430\u043b \u043c\u0438\u043d\u0443\u0442\u0443 \u0437\u0430\u0434\u0435\u0440\u0436\u043a\u0438", "done": true}, {"step": "\u0418\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u043e\u0431\u0430 \u0438 \u0441\u043a\u0430\u0437\u0430\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044e, \u0447\u0442\u043e \u043f\u0440\u043e\u0438\u0441\u0445\u043e\u0434\u0438\u0442", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b \u0438 \u043c\u0443\u0442\u0430\u0446\u0438\u0438", "done": true}]

## Rollback

git revert коммита задачи; правки в интерфейсе и в диагностике чтения памяти, данные пользователя не затрагиваются

## Journal

- 2026-08-23T11:51:54Z [implementation] — AC-1: ✓ tests/test_qt_theme_paints.py — воспроизведено снимком окна: на вкладке «Оверлей» 856 пикселей из 880 в 558 строках были цвета #efefef. Это не полосы, а вся страница: каждая вкладка и каждая страница мастера обёрнуты в QScrollArea, а область прокрутки красит окно просмотра из палитры, а не из таблицы стилей. Тёмные группы её закрывают, поэтому белое видно только в полоске поля над рамкой, где сидит заголовок группы. После правки самый длинный светлый отрезок — текст. AC-5: ✓ ::test_the_measurement_finds_a_stripe_that_is_there и ::test_the_measurement_does_not_call_ordinary_text_a_stripe; порог 0xDC подобран замером, а не на глаз: акцент #FFD200 даёт 214 в сером, текст #e0e0e0 — 224, палитровый белый — 239.
- 2026-08-23T11:51:55Z [implementation] — AC-2 частично: механизм минутной задержки по одному отчёту не определён, и я это не выдаю за установленное. Проверено и отвергнуто: файловый наблюдатель не запускался бы (use_memory_reader всегда True, а HAS_MEMORY_READER истинно — pymem лежит внутри exe, проверено чтением PYZ); историю чата из файла читают один раз при старте. Что найдено вместо этого и что точно является дефектом: _attach() искал только процесс с нужным именем и объявлял успех, ни разу не попробовав его открыть, поэтому оверлей показывал зелёную галочку рядом с читателем, которому Windows отказала; оба сканера возвращают None и на «в буфере ничего нового», и на «дескриптор не выдан», и ни один из этих случаев не писал в журнал выше INFO. Ровно на это похож отчёт: «подключено» и тишина. AC-3: ✓ AC-4: ✓ tests/test_memory_reader_diagnosis.py — ::test_a_refused_process_does_not_come_back_as_attached, ::test_each_refusal_code_gets_its_own_answer[access_denied|no_such_process|anything_else], ::test_a_buffer_that_never_appears_is_eventually_named, ::test_a_quiet_minute_followed_by_a_message_clears_the_complaint, ::test_every_reason_the_reader_can_name_has_something_to_show, ::test_a_problem_does_not_look_like_a_healthy_connection. Negative: восемь мутаций, все пойманы — снята проверка доступа при подключении CAUGHT, отказ сведён к общей ошибке CAUGHT, отсутствие буфера не называется CAUGHT, жалоба не снимается CAUGHT, оверлей потерял состояние отказа CAUGHT, отказ нарисован здоровым цветом CAUGHT, удалён русский текст CAUGHT, область прокрутки снова не покрашена CAUGHT. Domain: правка проверена на настоящем окне через рендер и подсчёт пикселей, а не только по таблице стилей.
