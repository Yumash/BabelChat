---
slug: ci-green-scanner-deps
title: "CI зелёный: собрать нативный сканер, поставить тестовые зависимости, выровнять храповик"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - ".github/workflows/ci.yml"
  - ".gitignore"
  - "babelchat_scanner_win/Cargo.lock"
  - "babelchat_scanner_win/Cargo.toml"
  - "babelchat_scanner_win/src/lib.rs"
  - requirements.txt
  - "tests/test_ci_workflow.py"
  - "tests/test_suite_deps.py"
scope_paths:
  - ".github/workflows/*"
  - ".github/scripts/*"
  - requirements.txt
  - "tests/*"
  - ".gitignore"
  - "babelchat_scanner_win/*"
  - "app/babelchat_scanner_win.dll"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T13:41:12Z"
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

CI на ветке проходит целиком: нативный сканер собирается в самой сборке, тесты, которые в CI молча пропускались из-за отсутствующих зависимостей, там выполняются, а порог MIN_TESTS равен тому, что CI реально считает

## Acceptance Criteria

1. Рабочий процесс CI собирает крейт babelchat_scanner_win и кладёт .dll туда, где её ищет загрузчик, — test_the_shipped_library_declares_the_scanner_entry_point на windows-latest проходит, а не падает на отсутствующем файле.

## Plan

[{"step": "\u0421\u043e\u0431\u0440\u0430\u0442\u044c \u0441\u043a\u0430\u043d\u0435\u0440 \u0432 CI \u0438 \u0443\u0431\u0435\u0434\u0438\u0442\u044c\u0441\u044f, \u0447\u0442\u043e \u0437\u0430\u0433\u0440\u0443\u0437\u0447\u0438\u043a \u0435\u0433\u043e \u043d\u0430\u0445\u043e\u0434\u0438\u0442", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c PyYAML \u0438 cryptography \u0432 \u0437\u0430\u0432\u0438\u0441\u0438\u043c\u043e\u0441\u0442\u0438, \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u043e\u0432\u043f\u0430\u0434\u0435\u043d\u0438\u0435 \u0447\u0438\u0441\u043b\u0430 \u0442\u0435\u0441\u0442\u043e\u0432", "done": true}, {"step": "\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c MIN_TESTS \u0438 \u0437\u0430\u043a\u0440\u044b\u0442\u044c \u0434\u044b\u0440\u0443 \u0442\u0435\u0441\u0442\u043e\u043c \u043d\u0430 \u043c\u043e\u043b\u0447\u0430\u043b\u0438\u0432\u044b\u0435 \u043f\u0440\u043e\u043f\u0443\u0441\u043a\u0438", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c CI \u043d\u0430 \u0432\u0435\u0442\u043a\u0435 \u0434\u043e \u0437\u0435\u043b\u0451\u043d\u043e\u0433\u043e", "done": true}]

## Rollback

## Journal

- 2026-08-21T13:36:57Z [implementation] — Step 1 done
- 2026-08-21T13:36:58Z [implementation] — Step 2 done
- 2026-08-21T13:36:58Z [implementation] — Step 3 done
- 2026-08-21T13:36:59Z [implementation] — CI был красным на каждом прогоне ветки, и не из-за кода. Три дефекта в самой сборке: (1) babelchat_scanner_win.dll — артефакт сборки, намеренно не в git, и ничто в CI его не собирало, поэтому тест 'the Windows build ships this library' падал всегда; (2) PyYAML и cryptography нужны тестам, но не объявлены в requirements.txt, поэтому 27 тестов release-workflow и две проверки сертификата в CI молча превращались в пропуск — то есть проверка workflow не выполнялась ровно там, где этот workflow и работает; (3) MIN_TESTS=821 был снят с машины разработчика, где собиралось на 48 тестов больше, — порог недостижим при любом зелёном прогоне. Побочно: крейт не собирался месяцами и накопил предупреждение об unused import; убрано вместе с ненужной фичей Win32_System_ProcessStatus, в CI выставлен RUSTFLAGS=-D warnings. Cargo.lock выведен из-под общего правила *.lock, чтобы CI собирал воспроизводимо.
- 2026-08-21T13:36:59Z [implementation] — Step 4 done
- 2026-08-21T13:40:56Z [implementation] — AC-1: ✓ Шаг «Build the native scanner» собирает крейт и кладёт .dll в app/; в прогоне 32487815675 test_the_shipped_library_declares_the_scanner_entry_point прошёл, тогда как в 32482765473 и 32487035730 падал. Покрыто tests/test_ci_workflow.py::test_the_native_scanner_is_built_before_the_tests_run, ::test_the_build_step_actually_invokes_cargo, ::test_the_built_library_is_put_where_the_loader_looks.
- 2026-08-21T13:40:56Z [implementation] — Root cause (feedback-loop): красный CI перестал что-либо значить. Тест про сканер падал на каждом прогоне месяцами, порог MIN_TESTS был недостижим, а два набора тестов там вообще не запускались — и всё это накопилось потому, что никто не смотрел на статус, раз он всё равно красный. Prevention: гейт, который нельзя пройти, хуже отсутствующего гейта; порог, снятый с машины разработчика, обязан быть проверен против того, что считает CI. И зависимость, от которой зависит тест, обязана быть объявлена там, откуда её ставит CI, — иначе importorskip превращает отсутствие проверки в зелёный прогон.
