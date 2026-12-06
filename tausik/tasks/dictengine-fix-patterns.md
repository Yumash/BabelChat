---
slug: dictengine-fix-patterns
title: "Fix DictEngine pattern matching: hyperlinks, overlaps, word boundaries"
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
completed_at: "2026-03-19T22:27:58Z"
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

DictEngine handles WoW hyperlinks, item codes, overlapping matches, and apostrophes without breaking. Zero false positives on common English text

## Acceptance Criteria

Hyperlinks inside |H...|h blocks are never matched. No overlapping translations on same text range. Apostrophes and hyphens handled correctly. 20+ test cases pass including item/achievement/spell links

## Plan

[{"step": "Audit all patterns: list cases where %f[%w]/%f[%W] fails (apostrophes, hyphens, WoW links)", "done": true}, {"step": "Implement hyperlink-aware matching: skip text inside |H...|h...|h blocks", "done": true}, {"step": "Add overlap guard: mark matched ranges, skip overlapping matches", "done": true}, {"step": "Test suite: 20 cases including item links, achievement links, spell links", "done": true}]

## Rollback

## Journal
