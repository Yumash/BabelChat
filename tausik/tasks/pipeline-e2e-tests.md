---
slug: pipeline-e2e-tests
title: "Integration tests for translation pipeline E2E"
status: done
epic: v3-quality
story: test-coverage
complexity: medium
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
completed_at: "2026-03-19T22:21:50Z"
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

Test full pipeline path: raw message -> parse -> detect -> translate -> output. Mock DeepL, test phrasebook/cache/slang/glossary integration. Cover 5 critical scenarios

## Acceptance Criteria

5 E2E test scenarios pass with mock DeepL. Tests cover: phrasebook hit, DeepL translation, slang expansion, cache hit, own-language passthrough. No real API calls in tests. Test execution under 2s

## Plan

[{"step": "Create test fixture: mock DeepL translator returning predictable translations", "done": true}, {"step": "Test 1: EN message -> RU translation via phrasebook (no API call)", "done": true}, {"step": "Test 2: RU message -> EN translation via DeepL mock", "done": true}, {"step": "Test 3: gaming slang expansion -> DeepL (lfm icc hc -> looking for more)", "done": true}, {"step": "Test 4: cache hit scenario (second identical message skips API)", "done": true}, {"step": "Test 5: own-language message passthrough (no translation, still displayed)", "done": true}]

## Rollback

## Journal
