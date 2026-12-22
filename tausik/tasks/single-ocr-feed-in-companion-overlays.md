---
slug: single-ocr-feed-in-companion-overlays
title: "Single OCR feed in companion overlays"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "app/config.py"
  - "app/main.py"
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_widgets.py"
  - "app/overlay_gtk.py"
  - "tests/test_config_upgrade.py"
  - "tests/test_i18n_completeness.py"
  - "tests/test_ocr_diagnostics.py"
  - "tests/test_overlay_behaviour.py"
  - "tests/test_overlay_language_refresh.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:16:47Z"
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

Replace the redundant Windows and Linux channel tabs with a single OCR chat feed while keeping the original theme, source status, reply controls and message metadata.

## Acceptance Criteria

1. Neither overlay renders or applies channel tabs; the visible WoW chat drives the feed. 2. Raid, guild, custom and other recognized channels remain visible and stream by message ID. 3. Negative: saved channel values do not hide OCR messages and minimize, language refresh and reply features remain intact. 4. Code and tests only; no application launch or deployment.

## Plan

## Rollback

## Journal

- 2026-12-22T20:14:50Z [implementation] — Removed Qt and GTK channel tab construction and filtering, and dead tab configuration. Feed still renders all recognized channels, preserves colors, and applies translation updates to their original IDs. Worktree only; no app or game session touched after owner requested code-only.
- 2026-12-22T20:15:50Z [implementation] — AC verified: 1. Both overlay modules render a single feed and contain no tab/filter routing. 2. Real Qt feed test renders Raid, Guild, Custom and Emote in arrival order; delayed translation stays attached to its own ID. 3. OCR pipeline regression delivers channels regardless of saved toggles; minimize, locale and reply tests pass. 4. Code/tests only; no launch, deployment or game control.
