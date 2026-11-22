---
slug: fix-sqlite-threading
title: "SQLite thread-safe cache with explicit locking"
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
completed_at: "2026-03-19T22:15:17Z"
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

TranslationCache is thread-safe with explicit threading.Lock, not relying on GIL

## Acceptance Criteria

All SQLite operations protected by threading.Lock. Concurrent write test with 10 threads passes without errors. Existing 12 cache tests pass. No check_same_thread=False without lock

## Plan

[{"step": "Add threading.Lock to TranslationCache.__init__", "done": true}, {"step": "Wrap all _conn operations (get, put, cleanup) with lock acquire/release", "done": true}, {"step": "Add concurrent access test: 10 threads writing simultaneously", "done": true}, {"step": "Verify existing 12 cache tests still pass", "done": true}]

## Rollback

## Journal
