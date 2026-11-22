---
slug: pipeline-reorder
title: "Reorder pipeline: cheap filters before expensive detection"
status: done
epic: v3-quality
story: pipeline-upgrade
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
completed_at: "2026-03-19T22:19:39Z"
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

Channel filter and own-message filter run BEFORE language detection. Detection calls reduced by 30-50% on filtered channels

## Acceptance Criteria

Channel filter runs before language detection. Own-message filter runs before detection. Detection call count reduced 30-50% on filtered channels. All existing pipeline tests pass

## Plan

[{"step": "Map current pipeline order: parse -> dedup -> filter -> NPC -> own msg -> detect -> translate", "done": true}, {"step": "Move channel filter + own-message filter BEFORE language detection", "done": true}, {"step": "Add counter: log how many messages skip detection due to early filtering", "done": true}, {"step": "Run existing tests, verify no regression", "done": true}]

## Rollback

## Journal
