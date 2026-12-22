---
slug: retail-alpha-ocr-local-install
title: "Retail alpha OCR local install"
status: done
epic: null
story: null
complexity: null
role: qa
stack: null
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
completed_at: "2026-12-22T19:18:26Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 1
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Install the published BabelChat 3.5.0-alpha.2 on this Windows workstation for a Retail OCR smoke test.

## Acceptance Criteria

1. Verify the current published prerelease and SHA256 of downloaded Windows assets. 2. Install and verify the Retail addon with a rollback copy; verify manifest supports Retail 12.1.7. 3. Install and launch the per-user companion and establish OCR mode startup readiness. 4. Negative: Forever addon and existing user config remain untouched by the installation.

## Plan

## Rollback

## Journal

- 2026-12-22T19:16:25Z [implementation] — GitHub alpha.2 public prerelease matches HEAD e145f27. Release CI succeeded. Retail 12.1.7.71586 is running and existing addon is 3.4.1. Alpha TOC declares 120107; downloaded release assets are being verified.
- 2026-12-22T19:17:53Z [implementation] — Both release SHA256 values match GitHub. All 47 Retail addon files match the release, alpha.2, Interface 120107. Rollback at D:\Backups\BabelChat\retail-before-alpha.2-20261222-221752\BabelChat. Windows per-user Setup exited 0; registry confirms 3.5.0-alpha.2. Forever addon and user config hashes match pre-install state.
- 2026-12-22T19:18:25Z [implementation] — Packaged companion window is responsive. Runtime log confirms BabelChat started, OCR selected, pipeline started, and ocr_no_region until user chooses the chat rectangle. User config hash still matches after startup. Retail PID remained active; /reload and live recognition are pending the user smoke test.
- 2026-12-22T19:18:26Z [implementation] — AC verified: 1. GitHub prerelease alpha.2, e145f27, release run 50079572489 succeeded; both asset SHA256 values match GitHub. 2. Retail TOC alpha.2/120107, all 47 installed files hash-match, backup validated in D:/Backups/BabelChat/retail-before-alpha.2-20261222-221752/BabelChat. 3. Setup exit 0 and HKCU version alpha.2; window responsive, babelchat.log confirms OCR pipeline start and ocr_no_region. 4. Forever file hashes and user config hash unchanged. Live OCR requires choosing the chat box.
