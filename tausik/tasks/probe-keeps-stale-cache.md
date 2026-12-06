---
slug: probe-keeps-stale-cache
title: "Проба живучести буфера держала протухший кэш адреса"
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
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "addon/BabelChat/CompanionBuffer.lua"
  - "app/memory_reader_windows.py"
  - "app/memory_scan_windows.py"
  - "babelchat_scanner_win/src/anchor.rs"
  - "babelchat_scanner_win/src/lib.rs"
  - "babelchat_scanner_win/src/markers.rs"
  - "babelchat_scanner_win/src/process.rs"
  - "babelchat_scanner_win/src/scan.rs"
  - "tests/lua_harness.py"
  - "tests/test_addon_companion_buffer.py"
  - "tests/test_anchor_path.py"
  - "tests/test_buffer_pulse.py"
  - "tests/test_refusal_and_stall.py"
scope_paths:
  - "app/*.py"
  - "app/locales/*"
  - "tests/*"
  - "babelchat_scanner_win/*"
  - "app/babelchat_scanner_win.dll"
  - "addon/BabelChat/*"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - ".github/workflows/ci.yml"
  - "D:/World of Warcraft/_retail_/Interface/AddOns/BabelChat/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T14:21:17Z"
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

Читатель отличает живой буфер от копии, оставшейся после сборки мусора, за один опрос, а не по косвенным признакам: аддон ставит в буфер растущий пульс, сканер выбирает самую свежую копию, и решение о новизне принимается в одном месте

## Acceptance Criteria

1. Аддон пишет в буфер счётчик сбросов, растущий при каждом сбросе, даже когда новых сообщений нет. 2. Сканер выбирает копию с наибольшим пульсом, а не первую попавшуюся, и перестаёт фильтровать по номеру сообщения. 3. Новизну определяет только Python, по номеру записи. 4. Состояние сканера видно снаружи: адрес, возраст, увиденный пульс, число сканов. 5. Ошибка при пустом или неверном буфере: копия без пульса от старого аддона всё ещё читается, а не отбрасывается. 6. Замер на живой игре: сообщение доходит за секунды после нескольких минут работы.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T14:09:16Z [implementation] — AC-1..AC-4: ✓ tests/test_anchor_path.py (10) и tests/test_buffer_pulse.py (12). Аддон кладёт в таблицу константу wctAnchor и пульс, растущий при каждом перестроении включая холостое; сканер ищет константу один раз (662 мс), берёт ячейку с указателем на буфер, дальше читает восемь байт; выбор кандидата — по пульсу, а не первый попавшийся; состояние сканера отдаётся наружу, включая адрес ячейки. AC-5: ✓ ::test_the_sweep_is_still_there_for_an_addon_without_an_anchor — старый аддон без якоря читается прежним путём. AC-6: ✓ Замер на живой игре: сообщения #16222-16225 пришли в 17:01:21.95, 17:01:22.95, 17:01:25.70, 17:01:28.21 — в том же опросе, в котором отправлены; гильдейский чат идёт непрерывно в десятиминутном прогоне. Negative: семь мутаций, все пойманы — аддон перестал класть якорь, константы разошлись, якорь вынесен из преаллокации, побеждает первый кандидат, замороженная ячейка держится вечно, убран холостой пульс, вернулось выравнивание. Domain: 0,10% ядра против 48,4% у прошлого релиза, измеренных на том же чате той же сборкой сканера; полных проходов ноль.
