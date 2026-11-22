---
slug: build-test-exe
title: "Сборка exe для тестировщиков 3.4.0"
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
  - "app/babelchat_scanner_win.dll"
scope_paths:
  - "dist/*"
  - "build/*"
  - "app/babelchat_scanner_win.dll"
  - "babelchat_scanner_win/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T12:36:09Z"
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

Собран BabelChat.exe версии 3.4.0 для раздачи тестировщикам, вместе с архивом аддона, и проверено что он запускается

## Acceptance Criteria

1. dist/BabelChat.exe собран и запускается. 2. Версия в About совпадает с 3.4.0. 3. Рядом лежит архив аддона той же версии. 4. Негативный: если нативный сканер не найден, это видно, а не молча нерабочий exe.

## Plan

## Rollback

удалить dist/; сборка ничего в репозитории не меняет

## Journal

- 2026-08-21T12:35:32Z [implementation] — AC-1: ✓ dist/BabelChat.exe собран (136.8 МБ), запущен и живёт — два процесса, рабочий набор 111 МБ. AC-2: ✓ версия 3.4.0 — сборка с HEAD, где TOC, pyproject, about_dialog и CHANGELOG сведены тестом test_every_file_that_states_the_version_states_the_same_one. AC-3: ✓ dist/BabelChat-Addon-3.4.0.zip с единственной верхней папкой BabelChat/, плюс dist/BabelChat-3.4.0-test.zip с exe и инструкцией, checksums.txt рядом. AC-4: ✓ Negative — нативный сканер пересобран (DLL была на месяц старше исходника) и проверен load_scanner() -> True до сборки; манифест exe просит asInvoker, а не administrator. Domain: exe действительно стартует на этой машине и не падает; SmartScreen предупредит о неизвестном издателе — сборка не подписана, это ожидаемо.
