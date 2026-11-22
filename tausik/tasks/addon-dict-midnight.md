---
slug: addon-dict-midnight
title: "Extend addon dictionary with Midnight/endgame terms + engine improvements"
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
  - "addon/BabelChat/Data"
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/Locales.lua"
  - tests
  - CHANGELOG.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-06-15T15:03:36Z"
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

Add current TWW/Midnight terminology across 14 locales; optimize LibBabble per-message loop; fix single-word match position; add pytest locale-completeness test

## Acceptance Criteria

1) New endgame/Midnight Data file with 14 locales per term, registered in DictEngine map + .toc + Config defaults; 2) LibBabble zones/sets no longer scanned per-message via O(N) string_find (folded into prebuilt index); 3) single-word match uses correct token position; 4) pytest test asserts every Data entry has all 14 locales and passes. Negative cases: if any Data entry is missing a locale the new test FAILS (red), and the build must not ship; if a new term collides with an existing key, keep the existing one (no silent overwrite).

## Plan

## Rollback

git revert the dictionary commit; new Data file + DictEngine changes are additive/isolated

## Journal

- 2026-06-15T14:11:54Z [implementation] — Added Endgame.lua (22 Midnight/endgame terms x14 locales), registered in toc/DictEngine/Core/Config/Locales. Engine: LibBabble folded into rebuild-time BabbleIndex (no per-message lowercasing of thousands), single-word match uses gmatch position capture (fixes repeated-word position bug). Added pytest locale-completeness test (15 tests). historyBuffer research: REJECTED adoption (wiped on /reload, metadata already cleaner at event time, adds secret-value hazard for zero gain). Full suite 152 green.
- 2026-06-15T15:03:03Z [implementation] — AC verified: 1. Endgame.lua 22 terms x14 locales registered ✓ 2. LibBabble pre-indexed at rebuild ✓ 3. single-word gmatch position fix ✓ 4. pytest locale test green (152 total) ✓
