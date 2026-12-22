---
slug: pipeline-screen-repeat-window
title: "Экранный источник: короткое окно повтора вместо 60 с"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "app/pipeline.py, tests/test_ocr_source.py, docs/tech/architecture.md"
scope_exclude: "app/ocr_parse.py, app/ocr_reader.py, addon/**, app/translation_stage.py"
relevant_files:
  - "app/pipeline.py"
  - "tests/test_ocr_source.py"
  - "docs/tech/architecture.md"
scope_paths:
  - "app/dedup.py"
  - "docs/tech/architecture.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T21:22:34Z"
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

Дедупликация 60 с по (автор, текст) в pipeline съедает законные повторы, когда источник — экран: игрок, написавший одно и то же дважды за минуту, видит второе сообщение пропавшим, и живой прогон принимает это за отказ OCR. У источника с экрана своё короткое окно повтора; окно 60 с остаётся для памяти и файла.

## Acceptance Criteria

1. Одна и та же строка (автор, текст), прочитанная с экрана дважды с паузой больше короткого окна, доставляется в оверлей дважды. 2. НЕГАТИВНЫЙ СЛУЧАЙ: та же строка от источника памяти в пределах 60 с по-прежнему отбрасывается (защита от зомби-копии буфера Lua не ослаблена); та же строка от экрана дважды внутри короткого окна доставляется один раз. 3. НЕГАТИВНЫЙ СЛУЧАЙ: строка, доставленная экраном и затем пришедшая из WoWChatLog.txt в пределах 60 с, доставляется один раз. 4. Тесты зелёные в обоих направлениях перехода.

## Plan

## Rollback

git checkout ocr-forever -- app/pipeline.py tests/test_ocr_source.py (nothing is committed before the owner's review)

## Journal

- 2026-12-06T21:05:19Z [implementation] — AC evidence: tests/test_ocr_source.py — test_a_line_read_twice_from_the_screen_is_shown_twice (AC1, manual clock +10 s), test_the_same_line_twice_inside_the_short_window_is_shown_once and test_the_memory_source_keeps_its_long_window (AC2), test_the_chat_log_does_not_repeat_what_the_screen_already_showed (AC3), test_the_screen_source_is_wired_to_the_short_window (AC4). app/dedup.py: SCREEN_REPEAT_WINDOW = 3.0; app/pipeline.py: _dedup_screen + _on_screen_line; screen lines are also recorded in the long window for the file stand-in. OCR, dedup and pipeline test files: 130 passed. docs/tech/architecture.md step 5 updated.
- 2026-12-06T21:21:51Z [implementation] — AC1 ✓ test_ocr_source.py::test_a_line_read_twice_from_the_screen_is_shown_twice. AC2 ✓ ::test_the_same_line_twice_inside_the_short_window_is_shown_once, ::test_a_line_delivered_twice_is_shown_once[memory]. AC3 ✓ ::test_a_line_delivered_twice_is_shown_once[ocr]. AC4 ✓ ::test_the_screen_source_is_wired_to_the_short_window. Full suite after the merge of main: 1423 passed, 6 failed, 3 skipped; none of the 6 from this task (installed-client TOC test and 5 reading the local generated CLAUDE.md). Committed in b9a1630 and cecc8ed.
- 2026-12-06T21:22:30Z [implementation] — AC1 ✓ test_ocr_source.py::test_a_line_read_twice_from_the_screen_is_shown_twice. AC2 ✓ ::test_the_same_line_twice_inside_the_short_window_is_shown_once, ::test_a_line_delivered_twice_is_shown_once[memory]. AC3 ✓ ::test_a_line_delivered_twice_is_shown_once[ocr]. AC4 ✓ ::test_the_screen_source_is_wired_to_the_short_window. verify run #217: 8 gates passed, 155 tests passed.
