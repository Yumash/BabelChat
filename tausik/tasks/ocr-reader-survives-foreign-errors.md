---
slug: ocr-reader-survives-foreign-errors
title: "Поток чтения экрана переживает чужое исключение и пробует снова"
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
scope_exclude: "app/pipeline.py, app/ocr_parse.py, app/ocr_capture.py, addon/**"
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
completed_at: "2026-12-06T22:01:41Z"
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

Поток захвата умирает на Wayland без перезапуска: создание захвата обёрнуто только в CaptureUnavailable, а создание движка — только в OcrUnavailable. Любое другое исключение (GLib.Error от портала, сбой загрузки ONNX-модели) завершает поток, и источник экрана замолкает навсегда без состояния и без повторной попытки.

## Acceptance Criteria

1. НЕГАТИВНЫЙ СЛУЧАЙ: исключение, которое не является CaptureUnavailable или OcrUnavailable (например, GLib.Error от портала Wayland или ошибка загрузки модели), выходящее из создания захвата, захвата кадра или создания движка, не убивает поток чтения: источник сообщает состояние ocr_capture или ocr_no_engine, ждёт и пробует снова. 2. Когда следующая попытка удаётся, чтение возобновляется и состояние снимается. 3. Существующие тесты читателя зелёные; на Wayland вживую не проверено.

## Plan

## Rollback

git checkout ocr-forever -- app/ocr_reader.py tests/test_ocr_source.py (nothing is committed before the owner's review)

## Journal

- 2026-12-06T21:06:21Z [implementation] — AC evidence: app/ocr_reader.py — capture and engine start now catch Exception (warning with the exception type, traceback at DEBUG), name ocr_capture / ocr_no_engine and retry after _RETRY_SECONDS. tests/test_ocr_source.py: test_a_capture_that_raises_something_else_is_reported (GLib-style error: problem named, thread alive), test_an_engine_that_raises_something_else_is_reported, test_reading_resumes_once_the_capture_comes_back (AC2: second attempt reads a line, problem withdrawn). Four OCR test files: 121 passed. Not verified on a live Wayland session.
- 2026-12-06T21:55:54Z [implementation] — AC verified: 1. [ok] test_a_capture_that_raises_something_else_is_reported, test_an_engine_that_raises_something_else_is_reported: problem named, thread alive. 2. [ok] test_reading_resumes_once_the_capture_comes_back. 3. [ok] OCR test files green. Not verified on a live Wayland session. Committed in b9a1630.
