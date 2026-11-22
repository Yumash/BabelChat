---
slug: minimize-and-locked-chat
title: "Сворачивание к нижнему краю и внятное молчание во время ключа"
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
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "addon/BabelChat/CompanionBuffer.lua"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/memory_reader_windows.py"
  - "app/memory_scan_windows.py"
  - "app/overlay.py"
  - "app/overlay_reply.py"
  - "tausik/gates.json"
  - "tests/test_minimize_and_lock.py"
scope_paths:
  - "app/*.py"
  - "app/locales/*"
  - "addon/BabelChat/*"
  - "tests/*"
  - "CHANGELOG*.md"
  - ".github/workflows/ci.yml"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T18:03:20Z"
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

Свёрнутое окно прижимается к нижнему краю, а не уползает вверх; во время ключа приложение объясняет, почему перевода нет, вместо того чтобы молча ничего не показывать

## Acceptance Criteria

1. При сворачивании нижняя граница окна остаётся на месте, при разворачивании возвращается туда же. 2. Свёрнутое окно не уезжает за пределы экрана ни при каком исходном положении. 3. Во время ключа приложение показывает причину молчания один раз, а не на каждое сообщение. 4. Ошибка при отсутствии секретных значений: обычный чат не должен вызывать это сообщение; тест падает, если условие снять. 5. Аддон продолжает отбрасывать секретные значения и не падает.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T18:00:21Z [implementation] — AC-1: ✓ tests/test_minimize_and_lock.py::test_the_bottom_edge_stays_put_when_collapsing и ::test_it_grows_back_from_the_same_edge. AC-2: ✓ ::test_collapsing_near_the_top_does_not_push_it_off_the_screen и ::test_collapsing_near_the_bottom_does_not_push_it_off_either. AC-3: ✓ ::test_the_lock_survives_a_successful_poll и ::test_the_lock_lifts_when_the_addon_says_so — сообщение держится, пока идёт ключ, и снимается само. AC-4: ✓ Ошибка при отсутствии секретных значений: ::test_ordinary_chat_never_reports_a_lock — обычный чат сообщения не вызывает; мутация «аддон перестал сообщать об отказе» CAUGHT. AC-5: ✓ tests/test_addon_companion_buffer.py — 39 тестов на отбрасывание секретных значений по-прежнему проходят. Negative: девять мутаций, все пойманы. Domain: высота свёрнутого окна оказалась 64 пикселя, а не заявленные 32 — вёрстка ниже не пускает, — поэтому привязка считается по фактической высоте, иначе окно уезжало на 30 пикселей вниз; это нашлось замером, а не рассуждением.
