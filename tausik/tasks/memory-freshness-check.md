---
slug: memory-freshness-check
title: "Quick rescan with sequence freshness validation"
status: done
epic: v3-quality
story: memory-reader-v3
complexity: medium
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
completed_at: "2026-03-19T22:23:29Z"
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

Before using cached address, validate buffer content is fresh (seq increments). If stale for 3+ cycles, invalidate and rescan. Reduces zombie false positives to zero

## Acceptance Criteria

Seq history tracks last 3 values per address. Stale detection triggers after 3 unchanged reads. Quick nearby rescan (+-1MB) attempted before full heap. Metrics logged: stale rate, rescan success, time-to-fresh

## Plan

[{"step": "Add seq history tracking: store last 3 seq values per cached address", "done": true}, {"step": "Detect stale: if seq unchanged for 3 consecutive reads, mark address suspect", "done": true}, {"step": "On suspect: try quick rescan of nearby regions (+-1MB) before full heap scan", "done": true}, {"step": "Log metrics: stale detection rate, rescan success rate, time-to-fresh-buffer", "done": true}]

## Rollback

## Journal
