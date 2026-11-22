---
slug: release-package-340
title: "Сборка релизного пакета 3.4.0 для тестирования"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 25
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/babelchat_scanner_win.dll"
scope_paths:
  - "app/babelchat_scanner_win.dll"
  - "dist/*"
  - "build/*"
  - "babelchat_scanner_win/target/*"
  - "packaging/*"
  - "tests/test_tester_bundle.py"
  - "docs/publishing.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T19:06:28Z"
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

Из финального кода ветки собран пакет для тестировщика: свежая DLL, exe, аддон, контрольные суммы; в архиве нет ни config.json, ни ключей

## Acceptance Criteria

1. DLL пересобрана из текущих исходников и лежит в app/ — cargo сообщает Finished, размер и время совпадают с target/release. 2. Архив для тестировщика содержит только BabelChat.exe и ЧИТАЙ-МЕНЯ.txt, версия внутри 3.4.0. 3. Негативная проверка: в собранном exe и в архивах нет config.json и нет строки ключа GigaChat — проверено поиском по содержимому архива и по exe. 4. checksums.txt пересчитан и совпадает с фактическими файлами.

## Plan

[{"step": "\u041f\u0435\u0440\u0435\u0441\u043e\u0431\u0440\u0430\u0442\u044c Rust-\u0441\u043a\u0430\u043d\u0435\u0440 \u0438 \u043f\u043e\u043b\u043e\u0436\u0438\u0442\u044c DLL \u0432 app/", "done": true}, {"step": "\u0421\u043e\u0431\u0440\u0430\u0442\u044c exe \u0447\u0435\u0440\u0435\u0437 pyinstaller", "done": true}, {"step": "\u0423\u043f\u0430\u043a\u043e\u0432\u0430\u0442\u044c \u0430\u0434\u0434\u043e\u043d \u0438 \u0430\u0440\u0445\u0438\u0432\u044b, \u043f\u0435\u0440\u0435\u0441\u0447\u0438\u0442\u0430\u0442\u044c checksums", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c, \u0447\u0442\u043e \u0441\u0435\u043a\u0440\u0435\u0442\u043e\u0432 \u0432 \u043f\u0430\u043a\u0435\u0442\u0435 \u043d\u0435\u0442", "done": true}]

## Rollback

Артефакты сборки не в гите: удалить dist/ и build/, DLL восстановить командой cargo build --release + копирование в app/. Откат кода не требуется — задача ничего в исходниках не меняет.

## Journal

- 2026-08-23T18:51:25Z [implementation] — Шаг 1: cargo пересобрал сканер (Finished release, 7.57s), DLL скопирована в app/. Шаг 2: pyinstaller собрал exe (exit=0, 136.9 МБ). Шаг 3: собраны BabelChat-3.4.0-test.zip (exe + ЧИТАЙ-МЕНЯ.txt) и BabelChat-Addon-3.4.0.zip (45 файлов), checksums.txt пересчитан. Шаг 4: проверка секретов — deepl_api_key из config.json (39 симв.) и содержимое .gc (47 симв.) отсутствуют в exe в utf-8 и utf-16-le, и ни один файл обоих архивов их не содержит; config.json/.gc/.env в архивы не попали. Дымовой прогон: exe запустился, два процесса живые, снят taskkill.
- 2026-08-23T19:06:19Z [implementation] — Пересборка после исправлений (замок PID, отладочные print): exe собран заново, архивы и checksums пересчитаны. Живая проверка собранного exe: 1) первый запуск пишет в замок PID+метку (20344 + FILETIME); 2) второй запуск завершает первую копию и записывает себя (35432); 3) подложен замок с PID постороннего процесса (python.exe 38248) и меткой '1' — BabelChat запустился, посторонний процесс остался жив, замок перезаписан. Секреты: deepl_api_key и .gc отсутствуют в exe и во всех файлах обоих архивов.
- 2026-08-23T19:06:20Z [implementation] — AC verified: 1. cargo build --release: Finished за 7.57s, DLL 249344 байт скопирована в app/. 2. dist/BabelChat-3.4.0-test.zip содержит ровно BabelChat.exe и ЧИТАЙ-МЕНЯ.txt; версия 3.4.0 сверена между app/about_dialog.py и BabelChat.toc при упаковке. 3. Негативная проверка: deepl_api_key (39 симв.) и содержимое .gc (47 симв.) отсутствуют в exe в utf-8 и utf-16-le и ни в одном файле обоих архивов; config.json/.gc/.env в архивы не попали. 4. checksums.txt пересчитан: A4E45228... для test.zip, DEC50C87... для аддона.
- 2026-08-23T19:06:28Z [implementation] — AC verified: 1. cargo build --release: Finished за 7.57s, DLL 249344 байт скопирована в app/. 2. dist/BabelChat-3.4.0-test.zip содержит ровно BabelChat.exe и ЧИТАЙ-МЕНЯ.txt; версия 3.4.0 сверена между app/about_dialog.py и BabelChat.toc при упаковке. 3. Негативная проверка: deepl_api_key (39 симв.) и содержимое .gc (47 симв.) отсутствуют в exe в utf-8 и utf-16-le и ни в одном файле обоих архивов; config.json/.gc/.env в архивы не попали. 4. checksums.txt пересчитан: A4E45228... для test.zip, DEC50C87... для аддона. Тесты на артефакт сборки не заводятся: DLL проверяется тестами на исходники сканера и сборкой в CI.
