---
slug: onboarding-321
title: "v3.2.1: onboarding from CF feedback (first-run msg, wizard DeepL/MS hint, CF description)"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files: []
scope_paths:
  - "addon/BabelChat"
  - app
  - curseforge-description.md
  - curseforge-description.bbcode
  - CHANGELOG.md
  - CLAUDE.md
  - tests
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-06-15T15:03:35Z"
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

Address CurseForge comments: clarify free-ness + DeepL card vs Microsoft Translator, add Quick Start to CF description, expand addon first-run onboarding; bump to 3.2.1

## Acceptance Criteria

1) CF description has Quick Start + 'in-game dict free, no app' + DeepL-card/MS-Translator note + term count 383; 2) addon first-run welcome clearly explains usage incl. companion link + that dict needs no app; 3) setup wizard notes DeepL card vs MS Translator; 4) version STAYS 3.2.0 consistent across files (no bump). Negative: if first-run message shows on every login (not just firstRun) revert; if version strings mismatch, block.

## Plan

## Rollback

git revert the 3.2.1 commit; changes are additive text/UI

## Journal

- 2026-06-15T15:03:03Z [implementation] — AC verified: 1. CF description rewritten (md+bbcode) with Quick Start + free/DeepL-card/MS-Translator note + 380+ count ✓ 2. addon first-run welcome explains free/no-app + companion link ✓ 3. setup_wizard notes DeepL-card vs MS-no-card ✓ 4. version stayed 3.2.0 consistent ✓; ruff clean, 152 tests pass
