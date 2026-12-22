---
slug: explicit-in-game-dictionary-switch-and-companion
title: "Explicit in-game dictionary switch and companion link"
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
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/Data/Slang.lua"
  - "tests/test_addon_config_settings.py"
  - "tests/test_addon_dict_engine.py"
  - "tests/test_addon_commands.py"
  - README.md
  - README_ru.md
  - README_es.md
  - "addon/BabelChat/README.md"
  - "docs/tech/addon.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - store-description.md
scope_paths:
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:15:57Z"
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

Replace obsolete buffer and automatic suppression UI with one truthful dictionary switch and a short companion description and download link. Deduplicate travel terms against the shipped raid glossary.

## Acceptance Criteria

1. Settings exposes one enable/disable switch plus localized overlay guidance and a copyable release URL. 2. Addon does not pretend to know if the OCR app is running; legacy suppressed setting is migrated once to the equivalent explicit off choice. 3. Negative: manual enable remains enabled on subsequent logins and disabling hides hints regardless of buffer state. 4. In-game travel gloss covers spellbook and retains original port/portal meanings; tests pass. Code-only at owner request.

## Plan

## Rollback

## Journal

- 2026-12-22T20:14:50Z [implementation] — Code-only at owner request. Replaced legacy controls with an explicit dictionary switch, localized description and copyable Releases URL. One-time migration preserves the effective old auto-off preference. Real dictionary coverage revealed port/portal already in Mazz_Raid; kept their original meaning, dropped the new duplicates, added spellbook and teleport plus alias. Added custom /babel test text.
- 2026-12-22T20:15:50Z [implementation] — AC verified: 1. Config recording harness sees the copyable GitHub releases field, with old buffer and automatic suppression widgets removed. 2. One-time migration tested for legacy auto, always and manual states. 3. Lua test checks explicit off and idempotent subsequent login after user turns on. 4. Real Lua glossary and command tests cover spellbook, existing Raid terms and local custom test. Worktree only after owner request; no additional install.
