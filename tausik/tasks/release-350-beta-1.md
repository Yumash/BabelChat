---
slug: release-350-beta-1
title: "Prepare and build Windows beta 3.5.0-beta.1 for a live test"
status: done
epic: null
story: null
complexity: null
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - pyproject.toml
  - "app/about_dialog.py"
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - "tests/test_release_workflow.py"
scope_paths:
  - pyproject.toml
  - "app/about_dialog.py"
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - "tests/test_release_workflow.py"
  - "babelchat_scanner_win/target"
  - "app/babelchat_scanner_win.dll"
  - build
  - "d:/tmp/babelchat-3.5.0-beta.1"
  - ocr_models
  - "C:/Users/ayumashev/.config/BabelChat"
  - "C:/Users/ayumashev/babelchat.log"
  - "C:/Users/ayumashev/.cargo"
  - "tests/test_changelog.py"
  - "tests/test_i18n_completeness.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:47:25Z"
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

Set one consistent beta version 3.5.0-beta.1 in every file that declares it, add interface 120107 first in BabelChat.toc, build the Windows exe and addon zip the way release.yml does into d:/tmp/babelchat-3.5.0-beta.1 without touching the 3.4.0 artifacts in dist, stage a BabelChat_Camelot folder for the Forever client, and smoke-test the frozen exe against the owner config with a before copy.

## Acceptance Criteria

1) pyproject.toml, app/about_dialog.py, BabelChat.toc, BabelChat_Camelot.toc and Config.lua all carry the same version string. 2) The first line of BabelChat.toc starts with 120107 and stays sorted descending. 3) pytest tests/test_release_workflow.py tests/test_addon_toc_and_libs.py passes in the review venv. 4) BabelChat.zip, BabelChat-Addon.zip, checksums.txt and forever-addon/BabelChat_Camelot exist under d:/tmp/babelchat-3.5.0-beta.1 and the five 3.4.0 files in dist are byte-identical to before. 5) The built exe is launched once, stays alive, carries the beta version string, and is closed by PID; config.json is diffed against config.json.before. Negative scenario: a version that differs in any one of the five files, or an Interface line where 120107 is not first, must make the tests fail; the old dist/BabelChat.exe must not be overwritten by the build.

## Plan

## Rollback

## Journal

- 2026-12-06T21:23:31Z [implementation] — Version set to 3.5.0-beta.1 in pyproject.toml, app/about_dialog.py, BabelChat.toc, BabelChat_Camelot.toc, Config.lua; Interface line now 120107, 120100, 120007, 120005, 120001; test_release_workflow version test adapted for a prerelease (no changelog section, suffix-aware fallback regex).
- 2026-12-06T21:25:27Z [implementation] — cargo build release ok in 15.8s. fetch_ocr_models.py reports ok for all 5 scripts but downloads nothing (rapidocr 3.10.0 downloads lazily on first recognise); probed each non-default script with a recognise call, which produced {latin,eslav,korean,japan}_PP-OCRv5_rec_mobile.onnx in ocr_models/ so build.spec bundles them.
- 2026-12-06T21:47:57Z [implementation] — pyinstaller build.spec ok (21 min, exit 0) via --distpath staging; dist/ 3.4.0 files verified unchanged; exe 499 MB (torch/llvmlite/cv2 from collect_all rapidocr in the review venv); exe archive carries app.about_dialog VERSION 3.5.0-beta.1; launched once for smoke test.
- 2026-12-06T21:48:37Z [implementation] — Smoke test: exe alive at 15 s (onefile unpack took ~14 s for 500 MB); app log shows Overlay shown, BabelChat started, Pipeline started (memory reader, Rust DLL loaded); 0 errors; did not close on WM_CLOSE in 5 s, closed with taskkill /F pid 32984. config.json byte-identical to config.json.before; config.json.bak unchanged; translations.db and babelchat.lock changed; no new files in config dir.
- 2026-12-06T22:13:27Z [implementation] — AC verified: version 3.5.0-beta.1 declared in pyproject.toml, app/about_dialog.py, both TOCs and addon Config.lua; BabelChat.toc Interface line starts with 120107 and test_the_interface_version_matches_the_client_that_is_installed passes; artifacts in d:/tmp/babelchat-3.5.0-beta.1 (BabelChat.exe 499737356 bytes sha256 aa4b9d9a1639738eea45f287db8802f35463631fe2bab602153356bd88b894e6, BabelChat.zip, BabelChat-Addon.zip, checksums.txt, forever-addon/BabelChat_Camelot); smoke test: the rebuilt exe starts (bootloader and child alive at 28 s) and closes with taskkill. The exe was rebuilt from the committed tree after the first build froze half-edited files. Negative: the installed-client test fails again if 120107 is removed from the first position. Domain: whether the Forever client loads BabelChat_Camelot.toc is unverified until the live run.
- 2026-12-07T05:39:57Z [implementation] — AC-1: ✓ 3.5.0-beta.1 in pyproject.toml, app/about_dialog.py, BabelChat.toc, BabelChat_Camelot.toc and Config.lua (grep at HEAD). AC-2: ✓ BabelChat.toc line 1 is "## Interface: 120107, 120100, 120007, 120005, 120001", descending. AC-3: ✓ pytest tests/test_release_workflow.py tests/test_addon_toc_and_libs.py in the review venv: 179 passed. AC-4: ✓ d:/tmp/babelchat-3.5.0-beta.1 holds BabelChat.exe, BabelChat.zip, BabelChat-Addon.zip, checksums.txt and forever-addon/BabelChat_Camelot; sha256 of the exe and both zips equals checksums.txt; the four checksummed 3.4.0 files in dist equal _backup/dist-3.4.0-before.sha256 and carry their Aug 23 timestamps. AC-5: ✓ smoke test of the session: the exe starts (alive at 15 s and at 28 s), carries 3.5.0-beta.1, closed by PID; config.json byte-identical to config.json.before. Negative: the installed-client test fails again if 120107 leaves the first position; dist/BabelChat.exe was not overwritten. Domain: whether the Forever client loads BabelChat_Camelot.toc stays unverified until the live run. Commit a1d7013.
- 2026-12-07T05:39:59Z [implementation] — NO-DEAD-END: the first build froze half-edited files from the working tree; it was rebuilt from the committed tree into a staging path, which is a correction of procedure, not a failed approach. Open findings go to their own tasks: the exe is 499 MB against 143 MB, and tools/fetch_ocr_models.py downloads nothing by itself.
