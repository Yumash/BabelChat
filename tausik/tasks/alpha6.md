---
slug: alpha6
title: "BabelChat 3.5.0-alpha.6"
status: done
epic: null
story: null
complexity: medium
role: null
stack: python
tier: null
call_budget: null
defect_of: null
scope: "app,tests,addon,packaging,docs,README.md,README_ru.md,README_es.md,CHANGELOG.md,CHANGELOG_ru.md,pyproject.toml"
scope_exclude: "main,gitlab,QWEN.md"
relevant_files:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/Config.lua"
  - "addon/BabelChat/Core.lua"
  - "app/about_dialog.py"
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
  - "docs/ocr-replay.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
  - "packaging/windows/BabelChat.iss"
  - "packaging/windows/README.md"
  - pyproject.toml
  - "tests/test_addon_commands.py"
  - "tests/test_addon_config_settings.py"
  - "tests/test_alpha_chat.py"
  - "tests/test_custom_channel_and_quiet_chat.py"
  - "tests/test_debug_log_privacy.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_qt.py"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-27T08:00:36Z"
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

Подготовить единую альфу с правками review-alpha5 и проверяемым комплектом для публикации на GitHub

## Acceptance Criteria

1. Версии, документация и changelog совпадают. 2. Сборка отмечена НЕ ПРОВЕРЕНО В ИГРЕ, не объявлена стабильной. 3. Тесты, проверка состава и gates проходят.

## Plan

[{"step": "\u0421\u0438\u043d\u0445\u0440\u043e\u043d\u0438\u0437\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0432\u0435\u0440\u0441\u0438\u0438 \u0438 \u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u044e", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043a\u043e\u043c\u043f\u043b\u0435\u043a\u0442, \u0442\u0435\u0441\u0442\u044b \u0438 gates", "done": true}]

## Rollback

## Journal

- 2026-12-27T07:59:13Z [implementation] — Versioned companion, TOCs, fallback, packaging examples, EN/RU/ES README, OCR guide and bilingual changelog. GitHub alpha from alpha-ocr, no main/store publish.
- 2026-12-27T08:00:31Z [implementation] — AC verified: 1. ✓ pyproject, both TOCs, changelogs, README links checked. 2. ✓ Both release entries include НЕ ПРОВЕРЕНО В ИГРЕ, workflow detects alpha and skips stores. 3. ✓ #378 all gates passed; git diff --check clean.
- 2026-12-27T08:00:31Z [implementation] — Verify #378 all 8 gates, 1395 passed 6 skipped. Version and target files validated.
