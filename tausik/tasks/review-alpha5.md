---
slug: review-alpha5
title: "Критическое ревью и исправления BabelChat после alpha.5"
status: done
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: deep
call_budget: 80
defect_of: alpha5
scope: "app,tests,tools,docs,addon,packaging,README.md,README_ru.md,README_es.md,CHANGELOG.md,CHANGELOG_ru.md"
scope_exclude: "publish,gitlab,production"
relevant_files:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/Core.lua"
  - "app/chat_tools.py"
  - "app/config.py"
  - "app/debug_log.py"
  - "app/detector.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/main.py"
  - "app/ocr_frame_diff.py"
  - "app/ocr_parse.py"
  - "app/overlay_gtk.py"
  - "app/overlay_reply.py"
  - "app/pipeline.py"
  - "app/runtime.py"
  - "app/session_chat.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/translation_stage.py"
  - "app/translators/base.py"
  - "app/translators/deepl_provider.py"
  - "app/translators/gigachat_provider.py"
  - "app/translators/microsoft_provider.py"
  - "app/translators/mymemory_provider.py"
  - "app/translators/service.py"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
  - "packaging/windows/BabelChat.iss"
  - "tests/test_addon_commands.py"
  - "tests/test_addon_config_settings.py"
  - "tests/test_alpha_chat.py"
  - "tests/test_custom_channel_and_quiet_chat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_qt.py"
scope_paths: []
scope_tools: []
assurance_profiles:
  - executable
assurance_impact: "{\"blast_radius\":\"bounded\",\"data_change\":\"none\",\"governance_boundary\":false,\"level\":\"medium\",\"owner_escalation\":false,\"privileged\":false,\"reversibility\":\"conditional\",\"security_boundary\":false}"
depends_on: []
completed_at: "2026-12-26T23:19:27Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: sonnet
started_model_version: null
done_model_id: sonnet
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

Проверить продукт целиком, устранить подтверждённые дефекты и добавить поведенческие регрессии.

## Acceptance Criteria

1. При отказе в доступе и смене настроек не уходит запрещённый текст. 2. Распознавание, доставка, словарь и оба интерфейса проверены по воспроизводимым случаям. 3. Проверены аддон, упаковка и документация, автопроверки проходят, ограничения перечислены.

## Plan

[{"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0440\u0435\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u044e \u0438 \u0432\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 \u0434\u0435\u0444\u0435\u043a\u0442\u044b", "done": true}, {"step": "\u0412\u043d\u0435\u0441\u0442\u0438 \u0438\u0441\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f \u0438 \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0440\u0435\u0430\u043b\u044c\u043d\u044b\u0435 \u0441\u0446\u0435\u043d\u0430\u0440\u0438\u0438", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0434\u0438\u0444\u0444, \u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u044e \u0438 \u043f\u043e\u043b\u043d\u0443\u044e \u0441\u0431\u043e\u0440\u043a\u0443 \u0442\u0435\u0441\u0442\u043e\u0432", "done": true}]

## Rollback

## Journal

- 2026-12-26T22:44:43Z [implementation] — Reproduced retry after cancellation, whisper tag misclassification, lost commands and mismatched language mapping.
- 2026-12-26T22:46:27Z [implementation] — Scoped retries to service cancellation, reused live client for manual translation, protected private tags and DEBUG output, separated channels, extended command and language matching, fixed Lua log and locale persistence.
- 2026-12-26T22:52:00Z [implementation] — 210 targeted cases passed including Lua 5.1 and HTTP cancellation. Draft settings, atomic replace, stale clipboard protection, GTK request identity, and Windows addon path handling implemented. Full regressions started.
- 2026-12-26T23:13:06Z [implementation] — RapidOCR replay on bundled models: 12/12 commands, 0 duplicates/forbidden. Added queued toggle revocation, guild override, redacted OCR metadata trace and UI regression tests.
- 2026-12-26T23:15:17Z [implementation] — Fixed DeepL SDK retries confirmed with HTTP 503; vanished private OCR badge now retains private identity while explicit party rows remain distinct. All 119 OCR parser cases passed. Added EN/RU changelogs and source setup documentation.
- 2026-12-26T23:17:20Z [implementation] — SDK 1.28.0 and 2.1.0 both returned simulated translation and made just one request on 503 plus cancel. Final RapidOCR replay 12/12, 0 duplicates or forbidden. Temp config locked replacement kept original, cleaned temp and reloaded after retry.
- 2026-12-26T23:19:15Z [implementation] — Diff and documentation reviewed. Verify #376 passed 8/8 gates, 1395 passed, 6 skipped (gi/PyGObject and generated CLAUDE.md). git diff --check and Ruff clean.
- 2026-12-26T23:19:16Z [implementation] — AC verified: 1. ✓ Revocation checked via requests mocks on SDK 1.28 and 2.1, manual and queued work, OCR badge loss and diagnostics. 2. ✓ 12/12 synthetic RapidOCR commands, 0 duplicates/forbidden. Qt settings failure, clipboard, guild overrides and 22 language round trips pass. GTK code reviewed only. 3. ✓ Lua 5.1 tests, packaging and multilingual docs reviewed, verify #376 green. No live WoW, Linux, installer or provider acceptance. Root cause: retries outside the cancellation boundary, ambiguous OCR identity, eager settings mutation and SDK API drift.
