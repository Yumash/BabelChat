---
slug: publish-350-alpha-3
title: "Publish 350 alpha 3"
status: done
epic: null
story: null
complexity: null
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: "Version bump and bilingual release notes"
scope_exclude: "Feature changes, main branch and addon stores"
relevant_files:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "app/about_dialog.py"
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - "packaging/windows/README.md"
scope_paths:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "app/about_dialog.py"
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - "packaging/windows/README.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:36:03Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: glm-5.4
started_model_version: null
done_model_id: glm-5.4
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

Prepare coherent source and release notes for GitHub OCR prerelease v3.5.0-alpha.3.

## Acceptance Criteria

1. The companion, both addon TOCs and installer inputs resolve to 3.5.0-alpha.3. 2. Both changelogs record OCR fixes and limits, and GitHub extracts the current entry. 3. An alpha tag builds a GitHub prerelease and does not publish to either addon store.

## Plan

## Rollback

## Journal

- 2026-12-22T20:35:40Z [implementation] — Bumped the synchronized companion, addon and Windows installer documentation versions. Converted both pending changelog sections into the alpha.3 release entry.
- 2026-12-22T20:36:01Z [implementation] — AC verified: 1. Six version sources agree; the existing Windows workflow feeds app/about_dialog.py VERSION into Inno Setup. 2. Bilingual changelog diff reviewed; alpha.3 is the first versioned heading used by the GitHub workflow. 3. Release workflow tag predicate marks alpha as prerelease and skips store uploads. Verify #357 passed eight gates and 183 tests.
