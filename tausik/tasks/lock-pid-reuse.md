---
slug: lock-pid-reuse
title: "Файл-замок завершает чужой процесс при переиспользовании PID"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 30
defect_of: release-package-340
scope: null
scope_exclude: null
relevant_files:
  - "app/main.py"
  - "tests/test_single_instance.py"
scope_paths:
  - "app/main.py"
  - "tests/test_single_instance.py"
  - ".github/workflows/ci.yml"
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T18:59:42Z"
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

Запуск приложения не может завершить процесс, который не является предыдущей копией BabelChat: в замке хранится не только PID, но и метка запуска процесса, и без её совпадения TerminateProcess не вызывается

## Acceptance Criteria

1. Замок содержит PID и метку времени запуска процесса; при повторном старте копия завершается только при совпадении обоих. 2. Негативный случай: замок с тем же PID, но с другой меткой запуска (PID переиспользован системой) — процесс НЕ завершается, вызова TerminateProcess нет, о чём есть тест. 3. Если метку получить не удалось, приложение ничего не завершает и продолжает запуск. 4. Замок в старом формате (одна строка с PID) не роняет запуск.

## Plan

[{"step": "\u041d\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u0442\u0435\u0441\u0442\u044b \u043d\u0430 \u0437\u0430\u043c\u043e\u043a, \u0432\u043a\u043b\u044e\u0447\u0430\u044f \u043f\u0435\u0440\u0435\u0438\u0441\u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u043d\u0438\u0435 PID", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043c\u0435\u0442\u043a\u0443 \u0437\u0430\u043f\u0443\u0441\u043a\u0430 \u043f\u0440\u043e\u0446\u0435\u0441\u0441\u0430 \u0438 \u0441\u0432\u0435\u0440\u043a\u0443", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c \u0442\u0435\u0441\u0442\u044b \u0438 \u043c\u0443\u0442\u0430\u0446\u0438\u044e", "done": true}]

## Rollback

git revert коммита; поведение замка возвращается к прежнему

## Journal

- 2026-08-23T18:59:06Z [implementation] — AC-1: ✓ Замок пишет две строки — PID и метку запуска (_start_stamp), сверка обеих в _ensure_single_instance; тесты test_the_lock_records_this_process и test_the_previous_copy_is_killed. AC-2: ✓ Негативный случай — test_a_reused_pid_is_not_killed: тот же PID, другая метка, _terminate не вызван; мутация «kill on any lock» поймана. AC-3: ✓ test_an_unknown_stamp_kills_nothing — метка None, ничего не завершается, запуск продолжается (замок всё равно пишется: test_the_lock_is_written_even_with_no_stamp_available). AC-4: ✓ test_a_lock_from_an_older_version_kills_nothing — однострочный замок старого формата не роняет запуск и никого не завершает. Мутационный прогон: 11 мутаций, все пойманы (scratchpad/mutate_lock3.py). Прогон: 1019 passed, 3 skipped; ruff чист. Порог MIN_TESTS поднят 943 → 1015.
- 2026-08-23T18:59:42Z [implementation] — Root cause: logic-error — файл-замок хранил только PID, а PID не является идентичностью процесса: система выдаёт номер заново. Проверка «процесс с этим номером жив» подменяла проверку «это наша прежняя копия». AC verified: 1. Замок пишет PID и метку запуска, сверяются обе — test_the_lock_records_this_process, test_the_previous_copy_is_killed. 2. Негативный: test_a_reused_pid_is_not_killed — тот же PID, другая метка, _terminate не вызван; мутация «kill on any lock» поймана. 3. test_an_unknown_stamp_kills_nothing — метка неизвестна, никого не завершаем. 4. test_a_lock_from_an_older_version_kills_nothing — однострочный замок не роняет запуск. Мутаций 11, все пойманы. 1019 passed, 3 skipped, ruff чист.
