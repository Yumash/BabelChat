---
slug: streaming-translation
title: "Progressive rendering: show original immediately, translation async"
status: done
epic: v3-quality
story: pipeline-upgrade
complexity: medium
role: developer
stack: pyqt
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
completed_at: "2026-03-19T22:30:55Z"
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

Original message appears in overlay instantly. Translation appears 0.5-2s later replacing or augmenting original. Perceived latency drops from 2s to 0s

## Acceptance Criteria

Original message appears in overlay within 100ms of receipt. Translation replaces/augments original when ready (0.5-2s later). No flicker or layout jumps on update. Multiple concurrent translations handled correctly. Visual indicator shown while translating

## Plan

[{"step": "Add two-phase message display: phase 1 = original text, phase 2 = translated", "done": true}, {"step": "Implement message update in overlay: replace/augment existing message when translation arrives", "done": true}, {"step": "Add visual indicator: dimmed text or spinner while translating", "done": true}, {"step": "Handle race condition: new messages arrive while translating old ones", "done": true}, {"step": "Test UX: verify no flicker or layout jumps on message update", "done": true}]

## Rollback

## Journal
