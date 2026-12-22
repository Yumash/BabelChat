---
slug: alpha-ocr-github-release
title: "Alpha OCR branch cut and GitHub alpha release"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "Version bump, OCR-only wizard copy, CHANGELOG alpha note, commit, branch alpha-ocr, push, tag, release notes."
scope_exclude: "Do not merge to main. Do not fix all polish backlog. No store publish."
relevant_files:
  - "app/about_dialog.py"
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/wizard_pages_qt.py"
  - CHANGELOG.md
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - ".github/workflows/release.yml"
  - "tests/test_release_workflow.py"
  - "tests/test_ocr_qt.py"
  - "tests/test_capture_source_controls.py"
  - "tests/test_ocr_source.py"
  - "tests/test_pipeline.py"
scope_paths:
  - "app/about_dialog.py"
  - "app/locales/en.py"
  - "app/locales/ru.py"
  - "app/locales/es.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "app/capture_source_qt.py"
  - "app/capture_source_gtk.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard_gtk.py"
  - "app/wizard_pages_qt.py"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - pyproject.toml
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - ".github/workflows/release.yml"
  - "tests/"
  - ".git/COMMIT_MSG_ALPHA_OCR.txt"
  - ".git/TAG_MSG_ALPHA_OCR.txt"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-17T14:22:24Z"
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

Ship uncommitted hard-OCR plus CI model fetch on branch alpha-ocr as GitHub prerelease v3.5.0-alpha.1, clearly labeled completely untested, so the owner can download the exe and addon from GitHub.

## Acceptance Criteria

1. Branch alpha-ocr contains the hard-OCR cutover and fetch_ocr_models CI step. 2. Version strings agree on 3.5.0-alpha.1. 3. GitHub prerelease v3.5.0-alpha.1 exists with UNTESTED warning in the body and downloadable artifacts from the release workflow. 4. NEGATIVE: store upload is skipped for the alpha tag (prerelease path). 5. Wizard OCR copy no longer implies a memory choice.

## Plan

## Rollback

Delete remote tag and branch if owner asks; revert version bump commit.

## Journal

- 2026-12-17T14:06:08Z [implementation] — Version 3.5.0-alpha.1; OCR wizard copy no longer implies memory choice; CHANGELOG alpha UNTESTED banner.
- 2026-12-17T14:09:06Z [implementation] — Committed b6e1579 on alpha-ocr; preparing push and tag v3.5.0-alpha.1
- 2026-12-17T14:10:15Z [implementation] — Pushed branch alpha-ocr and tag v3.5.0-alpha.1; waiting for release.yml artifacts.
- 2026-12-17T14:20:51Z [implementation] — AC verified: 1. Branch origin/alpha-ocr at b6e1579 has hard-OCR + fetch_ocr_models CI. 2. Version 3.5.0-alpha.1 in about_dialog, pyproject, both TOC, Config.lua. 3. GitHub prerelease https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.1 — title UNTESTED, body COMPLETELY UNTESTED, assets BabelChat.zip + Addon + Linux + checksums; workflow run 50072181542 success. 4. NEGATIVE: publish=false for -alpha (stores skipped); prerelease=true. 5. Wizard OCR copy EN/RU/ES no longer implies memory choice. Verify #320 gates green (filesize warn settings_gtk pre-existing).
- 2026-12-17T14:22:03Z [implementation] — AC verified (verify #321, 1454 tests): 1. origin/alpha-ocr @ b6e1579 hard-OCR + fetch_ocr_models. 2. Version 3.5.0-alpha.1 aligned. 3. https://github.com/Yumash/BabelChat/releases/tag/v3.5.0-alpha.1 prerelease UNTESTED with zip/addon/linux/checksums; run 50072181542 success. 4. Stores skipped for -alpha. 5. Wizard OCR copy no memory choice. Known: master can finish without region; Test script may disagree with Language page.
