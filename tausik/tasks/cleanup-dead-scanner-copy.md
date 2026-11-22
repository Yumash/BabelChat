---
slug: cleanup-dead-scanner-copy
title: "Мёртвая копия сканера и нулевой уровень предупреждений линтера"
status: done
epic: midnight-prep
story: addon-blocking
complexity: simple
role: developer
stack: python
tier: light
call_budget: 12
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "babelchat_scanner_linux/memory_reader_linux.py"
scope_paths:
  - "babelchat_scanner_linux/*"
  - "docs/tech/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T22:24:03Z"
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

ruff по всему репозиторию чистый, в дереве нет модулей, которые выглядят живыми, но не используются

## Acceptance Criteria

1. python -m ruff check . завершается без единой ошибки — сейчас их 4, все в babelchat_scanner_linux/memory_reader_linux.py (E402, I001, SIM110, E501). 2. Устаревшая Python-копия внутри каталога Rust-крейта удалена: сборки (build-linux.fish, .github/workflows/release.yml) ссылаются только на Cargo.toml, на сам файл не ссылается ничто, а лежит он в git и выглядит живым. 3. Негативный: удаление не ломает сборку Linux — цепочка cargo build по Cargo.toml и путь к собранной .so не затронуты, проверено чтением обоих сборочных скриптов. 4. Негативный: ни один импорт в app/ или tests/ не указывал на удалённый файл — проверено поиском, pytest остаётся зелёным с тем же числом тестов.

## Plan

[{"step": "\u0423\u0431\u0435\u0434\u0438\u0442\u044c\u0441\u044f, \u0447\u0442\u043e \u043d\u0430 \u0444\u0430\u0439\u043b \u043d\u0435\u0442 \u0441\u0441\u044b\u043b\u043e\u043a \u0438\u0437 \u043a\u043e\u0434\u0430 \u0438 \u0441\u0431\u043e\u0440\u043e\u043a", "done": true}, {"step": "\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0444\u0430\u0439\u043b", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c ruff \u0438 pytest", "done": true}]

## Rollback

git revert коммита — файл восстанавливается из истории

## Journal

- 2026-08-20T22:23:15Z [implementation] — AC-1: ✓ python -m ruff check . -> All checks passed (было 4 ошибки: E402, I001, SIM110, E501, все в удалённом файле). AC-2: ✓ babelchat_scanner_linux/memory_reader_linux.py удалён через git rm. Каталог babelchat_scanner_linux/ — это Rust-крейт (Cargo.toml + src/), Python-копия внутри него была устаревшим дублем app/memory_reader_linux.py. AC-3: ✓ проверено чтением сборок: build-linux.fish:37 и .github/workflows/release.yml:97 запускают cargo build по --manifest-path babelchat_scanner_linux/Cargo.toml, build-linux.fish:40 берёт готовый .so из target/release. Ни один из трёх путей не касался удалённого файла. Единственное упоминание memory_reader_linux в сборках — build-linux.spec:112 hiddenimport app.memory_reader_linux, то есть ЖИВОЙ модуль в app/, а не удалённая копия. AC-4: ✓ grep по app/ и tests/ на импорт из babelchat_scanner_linux — пусто; pytest 199 passed, 1 skipped, то же число, что и до удаления. Negative: обе негативные проверки выполнены до удаления, а не после — сначала подтверждено отсутствие ссылок из сборок и из кода, и только потом файл удалён. Обратный порядок означал бы починку вслепую. Domain: осмысленность вне тестов — это самый неприятный вид мёртвого кода: файл лежит в git, называется как живой модуль и содержит почти ту же логику, поэтому правка могла уйти в него вместо app/memory_reader_linux.py и тихо ничего не изменить. Ровно этот класс ошибки я допустил сегодня в предыдущей задаче с двумя копиями ридера.
- 2026-08-20T22:23:55Z [implementation] — Гейт verify-first потребовал явного заявления, что тестов для этой задачи не предполагается — использован --no-tests-expected: задача состоит в УДАЛЕНИИ мёртвого файла, покрывать тестом нечего, и фреймворк правильно требует, чтобы это было заявлено явно и попало в аудит, а не умолчано.
