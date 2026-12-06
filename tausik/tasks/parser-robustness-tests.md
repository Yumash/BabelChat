---
slug: parser-robustness-tests
title: "Parser robustness tests: addon format, edge cases, malformed input"
status: done
epic: v3-quality
story: test-coverage
complexity: simple
role: qa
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
completed_at: "2026-03-19T22:20:28Z"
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

Parser tests cover: pipes in messages, WoW color codes, empty fields, truncated lines, Unicode edge cases. 15+ new test cases

## Acceptance Criteria

15+ new test cases added. Covers: pipes in messages, WoW color codes, truncated lines, empty fields, Unicode (CJK + Cyrillic + emoji), long messages (1000+ chars). All tests pass. Parser never raises unhandled exception on malformed input

## Plan

[{"step": "Test: addon line with WoW item link containing pipe chars", "done": true}, {"step": "Test: addon line with WoW color codes (|cffXXXXXX...|r)", "done": true}, {"step": "Test: truncated addon line (missing end marker)", "done": true}, {"step": "Test: empty author or empty text fields", "done": true}, {"step": "Test: Unicode characters (Chinese, Korean, Cyrillic, emoji)", "done": true}, {"step": "Test: extremely long message (>1000 chars)", "done": true}]

## Rollback

## Journal
