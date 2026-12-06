---
slug: fix-parser-pipes
title: "Parser: handle pipe chars in addon messages"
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
completed_at: "2026-03-19T22:18:49Z"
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

parse_addon_line correctly handles WoW links and messages containing literal pipe characters

## Acceptance Criteria

parse_addon_line uses maxsplit to handle messages with pipe characters. WoW item links [itemname] with pipes parsed correctly. Tests cover 4+ edge cases with pipes in message body

## Plan

[{"step": "Analyze addon buffer format: count fixed fields before message text", "done": true}, {"step": "Change split strategy: split with maxsplit=N for fixed fields, rest is message text", "done": true}, {"step": "Add test cases: messages with WoW item links containing pipes", "done": true}, {"step": "Add test cases: messages with literal pipe characters", "done": true}]

## Rollback

## Journal
