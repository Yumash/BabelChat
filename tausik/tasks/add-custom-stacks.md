---
slug: add-custom-stacks
title: "Add pyqt and lua-wow stacks to frai framework, update bootstrap"
status: done
epic: v3-quality
story: reliability
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-03-19T22:13:54Z"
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

Framework supports pyqt and lua-wow as valid stacks. Tasks can be assigned correct stacks. Bootstrap updated and re-run

## Acceptance Criteria

pyqt and lua-wow are valid stack options in frai CLI. Tasks can be created/updated with --stack pyqt and --stack lua-wow. Bootstrap runs without errors. Affected tasks updated with correct stacks

## Plan

[{"step": "Add pyqt and lua-wow to VALID_STACKS in framework source", "done": true}, {"step": "Update .frai/config.json stacks list", "done": true}, {"step": "Run bootstrap: python .claude-lib/bootstrap/bootstrap.py --ide claude --smart", "done": true}, {"step": "Update tasks dictengine-ux-redesign, dictengine-fix-patterns, streaming-translation with correct stacks", "done": true}]

## Rollback

## Journal
