---
slug: retail-addon-glossary-travel-terms
title: "Retail addon glossary travel terms"
status: done
epic: null
story: null
complexity: null
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Lua in-game glossary data and its real interpreter regression"
scope_exclude: "Changes to saved player data, rendering mode or companion provider"
relevant_files:
  - "addon/BabelChat/Data/Slang.lua"
  - "tests/test_addon_dict_engine.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:07:13Z"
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

Refresh the in-game BabelChat dictionary for spellbook and travel shorthand found in Retail chat.

## Acceptance Criteria

1. Real Lua addon resolves spellbook/spell book, port, portal and teleport with localized gloss; tooltip marks only the matched words. 2. Negative: item-link contents and longer unrelated words containing port remain untouched. 3. Verify Lua tests and install the dictionary file for Retail with a reversible backup.

## Plan

## Rollback

## Journal

- 2026-12-22T20:06:40Z [implementation] — Confirmed spellbook/port are absent in current Lua data. Added travel vocabulary and validated the full tooltip/link boundary in Lua, including that existing auto mode suppresses gloss when the companion flag is enabled. Saved dictionary is enabled and companion flag is off; live addon startup state unknown until /reload and /babel test.
- 2026-12-22T20:07:11Z [implementation] — AC verified: 1. Real Lua test checks localized labels for spellbook, spell book, port, portal, teleport; tooltip preserves the original message. 2. Test leaves item hyperlinks and report untouched and verifies addon-only versus companion flag mode. 3. Verify 343 passes all 8 gates, 64 tests. Installed byte-matching file in Retail with rollback at D:\Backups\BabelChat\retail-glossary-before-travel-20261222-230711\Slang.lua. Game requires reload; no game UI control used.
