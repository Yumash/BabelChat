---
slug: ship-350-alpha-2-setup
title: "Ship 3.5.0-alpha.2 with Windows Setup"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Version bump, changelog alpha.2 section, commit, push, tag."
scope_exclude: "No merge to main. No code signing."
relevant_files:
  - "app/about_dialog.py"
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "packaging/windows/BabelChat.iss"
  - "packaging/windows/README.md"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
  - "tests/test_windows_installer.py"
  - README.md
scope_paths:
  - "app/about_dialog.py"
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "packaging/windows"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
  - "tests/test_windows_installer.py"
  - README.md
  - "packaging/windows/README.md"
  - ".git/COMMIT_MSG_ALPHA2.txt"
  - ".git/TAG_MSG_ALPHA2.txt"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-17T14:57:02Z"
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

Bump to 3.5.0-alpha.2, commit installer work on alpha-ocr, push and tag so GitHub builds BabelChat-Setup.exe as a completely untested prerelease.

## Acceptance Criteria

1. Version strings agree on 3.5.0-alpha.2. 2. Commit on alpha-ocr includes packaging/windows and release.yml Setup steps. 3. Tag v3.5.0-alpha.2 pushed; GitHub prerelease has BabelChat-Setup.exe. 4. NEGATIVE: release is prerelease and stores are not published.

## Plan

## Rollback

Delete remote tag and revert bump commit if owner asks.

## Journal

- 2026-12-17T14:43:18Z [implementation] — Bumped to 3.5.0-alpha.2; staging commit of installer + version.
- 2026-12-17T14:56:42Z [implementation] — AC verified: 1. VERSION 3.5.0-alpha.2 in about_dialog, pyproject, both TOC, Config.lua. 2. Commit e145f27 on alpha-ocr: packaging/windows + release.yml Setup. 3. Tag v3.5.0-alpha.2; release https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.2 includes BabelChat-Setup.exe; workflow 50079572489 success. 4. NEGATIVE: isPrerelease=true; -alpha skips store publish. Verify #326 green before commit.
