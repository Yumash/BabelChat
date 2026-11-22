---
slug: dictengine-ux-redesign
title: "Redesign DictEngine: clean output instead of inline color spam"
status: done
epic: v3-quality
story: dictengine-v2
complexity: medium
role: developer
stack: lua-wow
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
completed_at: "2026-03-19T22:26:38Z"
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

Dictionary translations shown cleanly: either tooltip on hover, separate translated line below original, or arrow separator. No more inline color codes polluting chat readability

## Acceptance Criteria

No inline color code injection in chat text. Dictionary translations clearly separated from original. Chat readability improved (tested with 10 common phrases). Works in all WoW chat channels (say, party, raid, guild)

## Plan

[{"step": "Prototype 3 options: A) tooltip on hover, B) separate line below, C) arrow separator inline", "done": true}, {"step": "Pick best option based on WoW API constraints (tooltip = GameTooltip:SetText, separate line = ChatFrame_AddMessageEventFilter return)", "done": true}, {"step": "Implement chosen approach in DictEngine.lua", "done": true}, {"step": "Remove old inline color code injection", "done": true}, {"step": "Test with 10 common gaming phrases in WoW", "done": true}]

## Rollback

## Journal
