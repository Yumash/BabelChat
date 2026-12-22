---
slug: prepare-350-beta-1-live-run
title: "Подготовка живого прогона 3.5.0-beta.1: чистая папка беты, аддон в клиенте Forever, инструкция"
status: done
epic: null
story: null
complexity: simple
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "d:/tmp/babelchat-3.5.0-beta.1-live-run.md"
scope_paths:
  - "d:/tmp/babelchat-3.5.0-beta.1"
  - "D:/World of Warcraft/_forever_/Interface/AddOns/BabelChat"
  - "C:/Users/ayumashev/.config/BabelChat/config.json"
  - "C:/Users/ayumashev/.config/BabelChat/config.json.before-3.5.0-beta.1"
  - "d:/tmp/docfacts-neg"
  - "d:/tmp/babelchat-3.5.0-beta.1-live-run.md"
  - "d:/tmp/babelchat-logs"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T06:07:41Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: glm-5.4
started_model_version: null
done_model_id: glm-5.4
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

Подготовить живой прогон 3.5.0-beta.1 на WoW Forever: убрать остатки сборки из папки беты, собрать папку аддона из HEAD, положить её в клиент Forever, заранее перевести конфиг владельца на экранного источник (сохранённый конфиг без ключа capture_source стартует чтение памяти игры), написать точную инструкцию прогона.

## Acceptance Criteria

1. В d:/tmp/babelchat-3.5.0-beta.1 остаются только BabelChat.exe, BabelChat.zip, BabelChat-Addon.zip, checksums.txt и forever-addon/BabelChat; остатки сборки удалены, контрольные суммы трёх файлов равны checksums.txt. 2. forever-addon/BabelChat собран из HEAD (git archive) и совпадает с ним файл в файл (47 файлов). 3. Папка лежит в D:/World of Warcraft/_forever_/Interface/AddOns/BabelChat и побайтово равна forever-addon/BabelChat; BabelChat_Camelot.toc в ней объявляет Interface 16001 и Version 3.5.0-beta.1. 4. В config.json владельца задан capture_source=ocr, копия до правки лежит рядом, остальные ключи не изменены. 5. НЕГАТИВНЫЙ СЦЕНАРИЙ: папка аддона в клиенте, где хотя бы один файл отличается от HEAD или отсутствует, считается не установленной; существующая папка BabelChat в клиенте не перезаписывается молча.

## Plan

## Rollback

Удалить D:/World of Warcraft/_forever_/Interface/AddOns/BabelChat; вернуть config.json из config.json.before-3.5.0-beta.1

## Journal

- 2026-12-07T06:07:07Z [implementation] — AC-1: ✓ d:/tmp/babelchat-3.5.0-beta.1 holds BabelChat.exe, BabelChat.zip, BabelChat-Addon.zip, checksums.txt and forever-addon/BabelChat only; _backup, _staging and build.log deleted; sha256 of the exe and both zips equals checksums.txt. AC-2: ✓ forever-addon/BabelChat built with git archive HEAD (85a1a8a): 47 files, equal to the tracked 47; diff against the archive text equal. AC-3: ✓ D:/World of Warcraft/_forever_/Interface/AddOns/BabelChat: 47 files, sha256 of each equals the staged copy (d:/tmp/docfacts-neg/staged.sha256, 0 mismatches); BabelChat_Camelot.toc lines 1 and 9: Interface 16001, Version 3.5.0-beta.1. The folder is named BabelChat as the addon README says; Details, GTFO, MoveAny and WaypointUI lie in this client the same way, with X_Camelot.toc beside X.toc. AC-4: ✓ config.json gained "capture_source": "ocr" as a text insert (1586 to 1615 bytes); AppConfig.load reads capture_source=ocr; the other 45 keys are equal; the copy config.json.before-3.5.0-beta.1 loads as capture_source=memory. AC-5: ✓ negative: no BabelChat folder existed in the client, so nothing was overwritten; the install was compared file by file against HEAD. Domain: whether the client picks BabelChat_Camelot.toc is still unverified until it starts; the instruction names the fallback (rename the folder to BabelChat_Camelot). Instruction: d:/tmp/babelchat-3.5.0-beta.1-live-run.md.
- 2026-12-07T06:07:09Z [implementation] — NO-DEAD-END: no approach failed. One finding on the way, filed as its own planning task: a config saved by 3.4.0 has no capture_source key, and the 3.5.0 loader reads it as memory, so the app starts the game memory reader at launch.
