---
slug: fix-zombie-buffers
title: "Eliminate zombie buffers: address validation + freshness check"
status: done
epic: v3-quality
story: memory-reader-v3
complexity: complex
role: architect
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
completed_at: "2026-03-19T22:25:18Z"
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

Memory reader always finds the live addon buffer within 500ms, never sticks to GC'd zombie addresses. Heap scan fallback < 5% of cycles

## Acceptance Criteria

Live buffer found within 500ms in 95%+ of polls. Heap scan fallback triggers in less than 5% of cycles. Zombie addresses detected and invalidated within 3 poll cycles (1.5s). Benchmark log shows hit rate and latency per cycle

## Plan

[{"step": "Research: map all ways Lua GC relocates TString objects in WoW memory", "done": true}, {"step": "Design address validation strategy: content hash or seq monotonicity check", "done": true}, {"step": "Implement freshness gate: if cached address returns same seq for 3 polls, invalidate", "done": true}, {"step": "Implement targeted rescan: scan only recent allocations (last 500MB) before full heap", "done": true}, {"step": "Add zombie address TTL: blacklisted addresses expire after 60s (GC may reuse)", "done": true}, {"step": "Benchmark: measure hit rate and latency on 100 consecutive polls", "done": true}]

## Rollback

## Journal
