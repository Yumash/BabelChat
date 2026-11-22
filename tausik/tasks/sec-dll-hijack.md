---
slug: sec-dll-hijack
title: "Подмена DLL при загрузке нативного сканера"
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
scope_exclude: "Реестр переводчиков и провайдеры не трогаются. Логика разбора буфера (app/addon_protocol.py) не трогается — задача только про загрузку нативной библиотеки и уровень привилегий. Lua-сторона не трогается."
relevant_files:
  - "app/native_scanner.py"
  - "app/memory_reader_windows.py"
  - "app/memory_reader_linux.py"
  - build.spec
  - README.md
  - "tests/test_native_scanner.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/native_scanner.py"
  - "app/memory_reader_windows.py"
  - "app/memory_reader_linux.py"
  - build.spec
  - build-linux.spec
  - README.md
  - README_ru.md
  - README_es.md
  - ".github/workflows/*"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:21:58Z"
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

Нативная библиотека грузится только по абсолютному пути из каталога приложения, и приложение перестаёт требовать прав администратора без нужды

## Acceptance Criteria

1. Список путей загрузки нативной библиотеки не содержит голого имени файла: сейчас голое имя стоит ПЕРВЫМ, ctypes.CDLL уходит в стандартный поиск Windows, который включает текущий каталог и PATH — а при uac_admin=True это означает подъём привилегий с medium до high по клику пользователя на UAC. 2. Загрузка идёт через абсолютный путь с ограничением поиска зависимостей каталогом приложения и системным каталогом. 3. Linux-ветка приведена к тому же виду: голое имя из LD_LIBRARY_PATH убрано. 4. Права администратора сняты: нативный сканер открывает процесс только с правами чтения памяти и запроса информации, что для процесса того же пользователя не требует админа; fallback на pymem переведён на те же ограниченные права вместо полного доступа. 5. Негативный: если библиотеки нет ни по одному из абсолютных путей, приложение не падает, а сообщает о недоступности сканера и переходит на fallback. 6. Негативный: библиотека, лежащая в текущем рабочем каталоге, НЕ загружается — покрыто тестом. 7. README приведён в соответствие: утверждение о необходимости запуска от администратора убрано или переформулировано. 8. pytest зелёный.

## Plan

[{"step": "\u0422\u0435\u0441\u0442-\u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440\u0438\u0437\u0430\u0446\u0438\u044f \u0442\u0435\u043a\u0443\u0449\u0435\u0433\u043e \u043f\u043e\u0440\u044f\u0434\u043a\u0430 \u043f\u043e\u0438\u0441\u043a\u0430 \u0431\u0438\u0431\u043b\u0438\u043e\u0442\u0435\u043a\u0438", "done": true}, {"step": "\u0423\u0431\u0440\u0430\u0442\u044c \u0433\u043e\u043b\u043e\u0435 \u0438\u043c\u044f, \u0433\u0440\u0443\u0437\u0438\u0442\u044c \u043f\u043e \u0430\u0431\u0441\u043e\u043b\u044e\u0442\u043d\u044b\u043c \u043f\u0443\u0442\u044f\u043c \u0441 \u043e\u0433\u0440\u0430\u043d\u0438\u0447\u0435\u043d\u043d\u044b\u043c \u043f\u043e\u0438\u0441\u043a\u043e\u043c", "done": true}, {"step": "\u0422\u043e \u0436\u0435 \u0434\u043b\u044f linux-\u0432\u0435\u0442\u043a\u0438", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u0432\u0435\u0441\u0442\u0438 pymem-fallback \u043d\u0430 \u043e\u0433\u0440\u0430\u043d\u0438\u0447\u0435\u043d\u043d\u044b\u0435 \u043f\u0440\u0430\u0432\u0430 \u0434\u043e\u0441\u0442\u0443\u043f\u0430", "done": true}, {"step": "\u0421\u043d\u044f\u0442\u044c uac_admin \u0432 build.spec, \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0440\u0430\u0431\u043e\u0442\u0443 \u0431\u0435\u0437 \u0430\u0434\u043c\u0438\u043d\u0430", "done": true}, {"step": "\u0422\u0435\u0441\u0442, \u0447\u0442\u043e \u0431\u0438\u0431\u043b\u0438\u043e\u0442\u0435\u043a\u0430 \u0438\u0437 \u0442\u0435\u043a\u0443\u0449\u0435\u0433\u043e \u043a\u0430\u0442\u0430\u043b\u043e\u0433\u0430 \u043d\u0435 \u043f\u043e\u0434\u0445\u0432\u0430\u0442\u044b\u0432\u0430\u0435\u0442\u0441\u044f", "done": true}, {"step": "\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c README", "done": true}]

## Rollback

git revert коммита; вернуть uac_admin=True в build.spec если окажется, что fallback без админа не работает

## Journal

- 2026-08-20T23:21:47Z [implementation] — AC-1: ✓ tests/test_native_scanner.py::test_no_candidate_is_a_bare_filename и ::test_every_candidate_is_an_absolute_path — голое имя файла убрано из списка поиска. Раньше оно стояло ПЕРВЫМ, и ctypes.CDLL уходил в стандартный поиск Windows, который включает текущий рабочий каталог и все записи PATH. AC-2: ✓ tests/test_native_scanner.py::test_windows_confines_the_dependency_search и ::test_the_shipped_library_loads_from_its_absolute_path — загрузка идёт по абсолютному пути с флагами LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_DEFAULT_DIRS, то есть зависимости ищутся в System32 и в каталоге самой библиотеки, но не в рабочем каталоге и не в PATH. AC-3: ✓ tests/test_native_scanner.py::test_the_loader_is_shared_by_both_platform_readers — загрузчик вынесен в app/native_scanner.py и используется обеими ветками; тест падает, если в любом из ридеров снова появится собственный список имён. Это не косметика: копий было две, и правку легко внести в одну. AC-4: ✓ права понижены. _open_for_reading открывает процесс с PROCESS_VM_READ | PROCESS_QUERY_INFORMATION вместо PROCESS_ALL_ACCESS, который запрашивает pymem.Pymem(name). Читать процесс ТОГО ЖЕ пользователя с этими двумя правами Windows разрешает по DACL самого процесса, без SeDebugPrivilege. В build.spec uac_admin=True -> False. AC-5: ✓ tests/test_native_scanner.py::test_a_missing_library_returns_none_rather_than_raising и ::test_an_unloadable_file_is_skipped_without_raising — при отсутствии или неисправности библиотеки приложение не падает, а переходит на Python-сканер. AC-6: ✓ tests/test_native_scanner.py::test_a_library_planted_in_the_working_directory_is_not_a_candidate — подложенная в рабочий каталог библиотека с правильным именем в список кандидатов не попадает. AC-7: ✓ README.md: убраны три утверждения о необходимости прав администратора (шаг установки, dev-команда, раздел ограничений); формулировка заменена на честную — сканер просит только доступ на чтение к процессу, которым вы и так владеете, а ptrace_scope=0 остаётся требованием Linux. AC-8: ✓ полный прогон 324 passed, 1 skipped; ruff по репозиторию чистый; CI-храповик 314 -> 325. Negative: негативные пути проверены явно — отсутствующая библиотека, неисправный файл, подложенная в CWD библиотека. Дополнительно в _find_wow_pid добавлена обработка PymemError: поиск PID через pymem открывает процесс с полным доступом и без прав администратора теперь может не сработать; раньше это было исключение, теперь — переход к ридеру, который открывает процесс только на чтение и в правах не нуждается. Без этой правки снятие uac_admin сломало бы поиск процесса на части машин. Domain: осмысленность вне тестов — связка «голое имя DLL первым в списке» плюс «приложение просит права администратора» превращала обычную компрометацию уровня пользователя в повышение привилегий: процесс средней целостности, работающий от того же пользователя, кладёт свою DLL в каталог из PATH, а следующий раз, когда пользователь осознанно подтверждает UAC для переводчика чата, эта DLL грузится с правами администратора. Убраны обе половины: и путь загрузки, и лишние привилегии.
