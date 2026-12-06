---
slug: release-tausik-v312
title: "Finalize Tausik migration and bump version for v3.1.2 release"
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
relevant_files: []
scope_paths:
  - CLAUDE.md
  - addon
  - app
  - build.spec
  - ".gitignore"
  - CHANGELOG.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-06-15T15:03:37Z"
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

Finish frai->Tausik swap cleanup (CLAUDE.md refs, remove old dirs, gitignore) and bump addon+app version, build, prep Wago/CurseForge upload

## Acceptance Criteria

1) CLAUDE.md frai references replaced with Tausik; 2) .claude-lib and .frai removed, .tausik in .gitignore; 3) all 137 pytest tests pass; 4) addon .toc + app version bumped consistently; 5) CHANGELOG updated. Negative cases: if migrated task count != 24 or any test fails, abort the release and do NOT upload; if version strings are inconsistent across files, block the bump.

## Plan

## Rollback

git revert the release commit; .frai/ and .claude-lib/ recoverable from prior commit history

## Journal

- 2026-06-15T13:57:19Z [implementation] — discord.gg fix, PR#3 cleaned+merged, frai->Tausik migration (data preserved), version 3.2.0 bumped, Rust DLL+exe built, GitHub Release v3.2.0 published. Remaining: CF/Wago upload blocked on user API tokens.
- 2026-06-15T15:03:04Z [implementation] — AC verified: CLAUDE.md Tausik refs ✓; .claude-lib/.frai removed, .tausik ignored ✓; 152 tests ✓; version 3.2.0 consistent ✓; CHANGELOG updated ✓; addon uploaded CF(8253028)+Wago(201) ✓
