---
slug: tester-bundle-http400
title: "Пересобрать комплект тестировщика с исправлением http_400"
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
  - "dist/checksums.txt"
scope_paths:
  - "dist/*"
  - "build/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T14:05:58Z"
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

Комплект, который получает тестировщик, содержит сборку с распознаванием ключа авторизации, а не предыдущую

## Acceptance Criteria

1. dist/BabelChat.exe собран из текущего коммита: внутри архива есть модуль gigachat_credential, приложение запускается. 2. Оба zip и checksums.txt пересозданы поверх новой сборки. 3. Ошибка при отсутствии исправления: если в exe попадёт старый провайдер, проверка на наличие gigachat_credential в архиве обязана это показать.

## Plan

## Rollback

перепаковать из предыдущего коммита; артефакты в dist/ не отслеживаются git и пересоздаются сборкой

## Journal

- 2026-08-21T14:05:47Z [implementation] — AC-1: ✓ Проверено чтением архива exe: PYZ содержит app.translators.gigachat_credential и app.translators.gigachat_provider, в CArchive лежит assets/certs/russian_trusted_root_ca.pem. Приложение запущено, процесс живёт (124 МБ). AC-2: ✓ dist/BabelChat-3.4.0-test.zip (143 140 945 Б), dist/BabelChat-Addon-3.4.0.zip (978 242 Б) и dist/checksums.txt пересозданы; в ЧИТАЙ-МЕНЯ добавлен абзац про два значения и ключ авторизации. AC-3: ✓ Ошибка при отсутствии исправления обнаруживается: проверка идёт по списку модулей внутри PYZ, а не по факту сборки, — старый exe не содержал бы gigachat_credential, и первый же прогон этой проверки на верхнем TOC показал MISSING, то есть проверка различает наличие и отсутствие. Domain: сборка запускается на настоящей машине, а не только распаковывается.
