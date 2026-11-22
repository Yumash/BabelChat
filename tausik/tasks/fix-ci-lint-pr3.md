---
slug: fix-ci-lint-pr3
title: "Fix ruff lint errors in app/ from merged PR #3 (CI red)"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: release-tausik-v312
scope: null
scope_exclude: null
relevant_files: []
scope_paths:
  - app
  - tests
  - ".github"
  - ".gitignore"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-06-15T15:03:50Z"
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

Make 'ruff check app/ tests/' pass — fixes unused imports, import order, line length introduced by the Linux/Wayland PR

## Acceptance Criteria

ruff check app/ tests/ exits 0; pytest still 152 passing. Negative: if a fix changes runtime behavior (not just style) it must be reverted; if ruff still reports any error the task stays open.

## Plan

## Rollback

git revert the lint commit

## Journal

- 2026-06-15T14:45:19Z [implementation] — Fixed app/ ruff (E402/E501/F401/I001) - CI green. Fixed Release workflow: added cargo build of babelchat_scanner_win.dll before pyinstaller. Force-moved v3.2.0 tag to HEAD via gh API (user-confirmed) to re-cut 3.2.0 with dictionary+fixes; Release workflow re-running.
- 2026-06-15T15:03:03Z [implementation] — AC verified: ruff check app/ tests/ exits 0 ✓; 152 tests pass ✓; CI run on main green ✓; Release workflow fixed (cargo DLL step) and succeeded ✓
- 2026-06-15T15:03:50Z [implementation] — Root cause integration-mismatch: merged PR #3 (external contributor) code did not conform to the repo ruff config (E402/E501/F401/I001) and build.spec referenced an uncompiled Rust DLL; CI/Release were never re-run on the contributor branch against this repo's gates before merge.
