---
slug: ocr-cadence-honours-interval
title: "Темп чтения экрана: период равен интервалу настройки, а не тройному времени распознавания"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "app/ocr_reader.py, tests/test_ocr_source.py"
scope_exclude: "app/pipeline.py, app/ocr_parse.py, addon/**"
relevant_files:
  - "app/ocr_reader.py"
  - "tests/test_ocr_source.py"
scope_paths:
  - "app/ocr_reader.py"
  - "tests/test_ocr_source.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T22:01:11Z"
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

Реальный темп чтения экрана — около 2 с вместо обещанных настройкой 1 с («Проверять экран каждые (секунд)»): после каждого распознавания читатель ждёт max(интервал, 2 × время распознавания), то есть период равен тройному времени распознавания. Период между началами чтений должен равняться интервалу, пока распознавание быстрое, и расти только на медленной машине.

## Acceptance Criteria

1. После быстрого распознавания (например, 0,2 с при интервале 1 с) следующее чтение начинается через 1 с после начала предыдущего, а не через 1,5 с. 2. НЕГАТИВНЫЙ СЛУЧАЙ: медленное распознавание не читается без остановки — пауза после него не короче половины времени распознавания. 3. Формула паузы — чистая функция с тестами на границах; остальные тесты читателя зелёные.

## Plan

## Rollback

git checkout ocr-forever -- app/ocr_reader.py tests/test_ocr_source.py (nothing is committed before the owner's review)

## Journal

- 2026-12-06T21:05:20Z [implementation] — AC evidence: app/ocr_reader.py _pause_after_read(interval, took) = max(0.05, interval - took, took * 0.5); the loop calls it instead of max(interval, took * 2). tests/test_ocr_source.py: test_the_next_read_starts_one_interval_after_the_last_one (4 cases: 0.8 s pause after a 0.2 s read at interval 1.0), test_a_slow_read_still_leaves_the_core_some_rest (3 cases), test_a_read_longer_than_its_interval_waits_half_of_it, test_a_read_that_takes_no_time_still_yields. OCR, dedup and pipeline test files: 130 passed. Not measured on a live screen: the real cadence after the change.
- 2026-12-06T21:55:20Z [implementation] — AC verified: 1. [ok] test_the_next_read_starts_one_interval_after_the_last_one: 0.8 s pause after a 0.2 s read at interval 1.0. 2. [ok] test_a_slow_read_still_leaves_the_core_some_rest (3 cases). 3. [ok] pure function _pause_after_read, 9 cases in tests/test_ocr_source.py. Not measured on a live screen. Committed in b9a1630.
