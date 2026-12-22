---
slug: release-ci-fetch-ocr-models
title: "Fetch OCR models in release CI before PyInstaller"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "release.yml and a focused test that the workflow runs fetch_ocr_models before packaging."
scope_exclude: "Do not change OCR recognition quality. No push or tag."
relevant_files:
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
scope_paths:
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-17T13:52:37Z"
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

Windows and Linux release jobs run tools/fetch_ocr_models.py after pip install and before PyInstaller so ocr_models onnx files are present for build.spec bundling.

## Acceptance Criteria

1. release.yml Win and Linux jobs invoke python tools/fetch_ocr_models.py before the package step. 2. A focused test or workflow assertion fails if that step is removed. 3. NEGATIVE: a release.yml that only has PyInstaller without the fetch step fails the assertion.

## Plan

## Rollback

Revert the release.yml and test changes.

## Journal

- 2026-12-17T13:50:30Z [implementation] — Started. Will insert fetch_ocr_models before PyInstaller on Win+Linux and assert in test_ci_workflow.
- 2026-12-17T13:52:27Z [implementation] — Win+Linux release.yml fetch OCR before package; test_ocr_models_are_fetched_before_the_companion_is_packaged 2 passed.
- 2026-12-17T13:52:35Z [implementation] — AC verified (verify #318, 30 scoped tests): 1. release.yml Win build and Linux build-linux both run python tools/fetch_ocr_models.py before Build .exe / Build AppImage. 2. test_ocr_models_are_fetched_before_the_companion_is_packaged[build|build-linux] asserts order and script path. 3. NEGATIVE: removing the fetch step makes fetch index -1 and fails that test.
