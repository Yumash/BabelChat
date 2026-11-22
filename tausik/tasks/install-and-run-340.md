---
slug: install-and-run-340
title: "Поставить аддон 3.4.0 в игру и запустить новый оверлей для проверки"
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
  - "D:/World of Warcraft/_retail_/Interface/AddOns/BabelChat/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T12:01:12Z"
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

У пользователя в игре стоит аддон 3.4.0 из ветки, запущен оверлей из свежей сборки, и видно, что именно установлено

## Acceptance Criteria

1. В каталоге аддонов лежит версия 3.4.0 и все файлы из ветки. 2. Прежняя установка сохранена копией до перезаписи. 3. Оверлей из свежей сборки запущен и живёт. 4. Ошибка при пустом или неверном пути: если каталог аддонов не найден, ничего не перезаписывается и об этом сказано.

## Plan

## Rollback

восстановить каталог аддона из копии BabelChat.bak рядом с ним

## Journal

- 2026-08-23T12:00:56Z [implementation] — AC-1: ✓ В каталоге аддонов 3.4.0 вместо 3.2.0, 56 файлов, filecmp.dircmp против ветки даёт пустой список расхождений. AC-2: ✓ Прежняя установка скопирована в BabelChat.bak до удаления. AC-3: ✓ Оверлей из сборки 23.08 15:00 запущен, процесс живёт (280 МБ). AC-4: ✓ Ошибка при пустом или неверном пути: скрипт проверяет наличие каталога AddOns до любой записи и выходит с сообщением, ничего не трогая. Domain: журнал приложения подтверждает работу по памяти, а не по файлу — «Pipeline started (memory reader only)», «Attached to WoW PID 37876», и через 0.2 секунды имя персонажа прочитано из буфера аддона. Маркер .wago от менеджера аддонов сохранён, чтобы он не потерял аддон из виду; проверено, что это не мой токен — файлы разные.
