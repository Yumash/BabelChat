---
slug: remove-retired-memory-capture
title: "Remove retired memory capture"
status: done
epic: null
story: null
complexity: null
role: null
stack: null
tier: null
call_budget: null
defect_of: null
scope: "Remove retired transport, preserve migration and fallback, update packaging/docs/version"
scope_exclude: "Provider changes, game operation, release from main"
relevant_files:
  - ".github/scripts/smoke_install.sh"
  - ".github/workflows/ci.yml"
  - ".github/workflows/release.yml"
  - ARCHITECTURE_FRONTENDS.md
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/ChatLog.lua"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/CompanionBuffer.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/README.md"
  - "app/about_dialog.py"
  - "app/addon_protocol.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/memory_reader.py"
  - "app/memory_reader_linux.py"
  - "app/memory_reader_windows.py"
  - "app/memory_scan_windows.py"
  - "app/native_scanner.py"
  - "app/ocr_reader.py"
  - "app/overlay.py"
  - "app/pipeline.py"
  - "babelchat_scanner_linux/Cargo.toml"
  - "babelchat_scanner_linux/README.md"
  - "babelchat_scanner_linux/src/lib.rs"
  - "babelchat_scanner_win/Cargo.lock"
  - "babelchat_scanner_win/Cargo.toml"
  - "babelchat_scanner_win/README.md"
  - "babelchat_scanner_win/src/anchor.rs"
  - "babelchat_scanner_win/src/lib.rs"
  - "babelchat_scanner_win/src/markers.rs"
  - "babelchat_scanner_win/src/process.rs"
  - "babelchat_scanner_win/src/scan.rs"
  - build-linux.fish
  - build-linux.spec
  - build.spec
  - "docs/tech/README.md"
  - "docs/tech/addon.md"
  - "docs/tech/architecture.md"
  - "docs/tech/memory-reader.md"
  - "docs/tech/pipeline.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
  - "packaging/windows/README.md"
  - pyproject.toml
  - requirements.txt
  - store-description.md
  - "tests/lua_harness.py"
  - "tests/test_addon_commands.py"
  - "tests/test_addon_companion_buffer.py"
  - "tests/test_addon_companion_contract.py"
  - "tests/test_addon_config_settings.py"
  - "tests/test_addon_toc_and_libs.py"
  - "tests/test_anchor_path.py"
  - "tests/test_buffer_pulse.py"
  - "tests/test_ci_workflow.py"
  - "tests/test_custom_channel_and_quiet_chat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_forever_support.py"
  - "tests/test_memory_reader_diagnosis.py"
  - "tests/test_minimize_and_lock.py"
  - "tests/test_native_scanner.py"
  - "tests/test_ocr_diagnostics.py"
  - "tests/test_ocr_never_opens_the_game.py"
  - "tests/test_ocr_source.py"
  - "tests/test_pipeline.py"
  - "tests/test_refusal_and_stall.py"
  - "tests/test_reload_suppression.py"
scope_paths:
  - "app/**"
  - "addon/BabelChat/**"
  - "tests/**"
  - ".github/**"
  - "packaging/**"
  - build.spec
  - build-linux.spec
  - build-linux.fish
  - requirements.txt
  - pyproject.toml
  - "babelchat_scanner_win/**"
  - "babelchat_scanner_linux/**"
  - "README*.md"
  - "CHANGELOG*.md"
  - "docs/**"
  - ARCHITECTURE_FRONTENDS.md
  - ".gitignore"
  - store-description.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-22T20:49:56Z"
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

Remove the retired memory transport and package the shared OCR alpha for Retail and Forever.

## Acceptance Criteria

1. Neither source tree nor Windows/Linux package contains the memory scanner, loader or addon ring buffer. 2. OCR still starts with old memory settings and both addon manifests load the glossary. 3. No new capture source or automatic process access is introduced; existing opt-in chat-log fallback keeps working. 4. Both changelogs and all package version inputs name alpha.4.

## Plan

## Rollback

## Journal

- 2026-12-22T20:43:10Z [implementation] — Removed native and Python memory readers and build steps. Removed the addon ring buffer and kept the opt-in WoW chat log in ChatLog.lua. Legacy glossary preferences are read before removing retired saved settings.
- 2026-12-22T20:44:15Z [implementation] — Pruned scanner-only tests and updated OCR startup and shared-addon-manifest tests. Kept the OCR no-process assertion and extended it to the translation pipeline.
- 2026-12-22T20:45:36Z [implementation] — Updated current documentation for OCR and the chat-log fallback, synchronized alpha.4 version inputs and recorded the removal in both changelogs.
- 2026-12-22T20:47:31Z [implementation] — Preserved the unrelated CI test-count contract and extended Lua upgrade coverage. Added release checks that inspect the Windows bundle and installed Linux packages for retired scanner files.
- 2026-12-22T20:49:52Z [implementation] — AC verified: 1. No scanner implementation, dependencies or Lua ring writer in the tree; Windows archive and Linux install checks are wired. 2. Lua 5.1 migration and glossary tests and common manifest checks pass. 3. OCR-only guards and existing log fallback tests pass. 4. Both changelogs, manifests and packaging inputs agree on alpha.4. Verify #360 passed 8 gates; full suite 1322 passed, 6 skipped. GitHub package build is the delivery check.
- 2026-12-22T21:01:04Z [done] — Published v3.5.0-alpha.4 on GitHub (Release run 51166501111 succeeded). Confirmed seven uploaded files, Windows manifest digests, and both TOCs in the downloaded addon. Removed obsolete GitHub branches only after their tips were verified as alpha-ocr ancestors.
