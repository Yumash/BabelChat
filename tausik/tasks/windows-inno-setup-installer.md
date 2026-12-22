---
slug: windows-inno-setup-installer
title: "Windows Inno Setup per-user installer"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Inno script, release.yml Win packaging, release workflow tests, short iss smoke test, CHANGELOG and README Windows quickstart."
scope_exclude: "No code signing. No merge to main. No Linux installer. No push or tag without owner ok. Do not edit the plan file."
relevant_files:
  - "packaging/windows/BabelChat.iss"
  - "packaging/windows/README.md"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
  - "tests/test_windows_installer.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
scope_paths:
  - "packaging/windows"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
  - "tests/test_windows_installer.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-17T14:35:52Z"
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

Ship BabelChat-Setup.exe via Inno Setup: companion to LocalAppData without UAC, Start Menu and desktop shortcuts, copy addon into Retail and Forever AddOns when those folders exist or the user browses to them; wire into release CI beside the portable zip.

## Acceptance Criteria

1. packaging/windows/BabelChat.iss uses PrivilegesRequired=lowest and DefaultDirName under localappdata. 2. release.yml Win job builds BabelChat-Setup.exe after the exe and attaches it to artifacts and checksums. 3. Focused tests fail if Setup step or Setup.exe artifact is dropped. 4. NEGATIVE: companion still installs when retail/forever tasks are unchecked. 5. CHANGELOG notes the Setup path; zip remains.

## Plan

## Rollback

Revert the packaging/windows and release.yml plus test/docs commits.

## Journal

- 2026-12-17T14:32:34Z [implementation] — Writing Inno script and wiring release CI.
- 2026-12-17T14:35:39Z [implementation] — Inno script, release.yml Setup steps, tests and docs ready; running verify.
- 2026-12-17T14:35:49Z [implementation] — AC verified (verify #323, 36 scoped tests): 1. BabelChat.iss: PrivilegesRequired=lowest, DefaultDirName={localappdata}\{#MyAppName}. 2. release.yml stages installer, installs Inno, builds BabelChat-Setup.exe; artifact+checksums+gh-release include Setup.exe. 3. test_windows_installer + test_the_windows_setup_exe_* fail if dropped. 4. NEGATIVE: companion Source line has no Tasks: gate. 5. CHANGELOG Unreleased + README Windows Quick Start prefer Setup; zip remains. No commit/push/tag (owner ok required).
