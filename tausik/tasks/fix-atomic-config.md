---
slug: fix-atomic-config
title: "Atomic config save with temp file + rename"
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
completed_at: "2026-03-19T22:16:06Z"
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

Config never corrupts on crash: write to .tmp then os.replace() atomically

## Acceptance Criteria

Config save uses write-to-temp + os.replace atomic swap. Backup .bak created before every save. Load recovers from corrupt JSON via .bak fallback. Simulated crash test passes

## Plan

[{"step": "Replace direct Path.write_text with write-to-temp + os.replace", "done": true}, {"step": "Add backup: before save, copy existing config to config.json.bak", "done": true}, {"step": "Handle json.JSONDecodeError in load() with fallback to .bak", "done": true}, {"step": "Test: simulate crash mid-write, verify config survives", "done": true}]

## Rollback

## Journal
