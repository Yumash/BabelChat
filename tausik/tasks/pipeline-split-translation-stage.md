---
slug: pipeline-split-translation-stage
title: "pipeline.py перерос лимит 500 строк: стадия перевода выносится в отдельный модуль"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: null
call_budget: null
defect_of: null
scope: "app/pipeline.py, app/translation_stage.py"
scope_exclude: "tests, addon"
relevant_files:
  - "app/pipeline.py"
  - "app/translation_stage.py"
scope_paths:
  - "app/pipeline.py"
  - "app/translation_stage.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:44:02Z"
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

app/pipeline.py на ветке ocr-forever занимает 575 строк, а после ruff format 619 при лимите 500. Гейт filesize откажет в закрытии любой задачи, которая его правит. Вынести вторую половину _on_new_line (от очистки текста до выдачи результата перевода) в app/translation_stage.py без изменения поведения.

## Acceptance Criteria

1. app/pipeline.py и app/translation_stage.py после ruff format содержат не более 500 строк каждый. 2. Поведение конвейера не меняется: тесты tests/test_pipeline*.py, tests/test_debug_log_privacy.py, tests/test_custom_channel_and_quiet_chat.py и остальные тесты конвейера проходят без правок. 3. НЕГАТИВНЫЙ СЦЕНАРИЙ: дедупликация, фильтр каналов, фильтр NPC и правило своих сообщений по-прежнему срабатывают до перевода, и сообщение на родном языке по-прежнему уходит без вызова переводчика. 4. Внешние имена app.pipeline (TranslatedMessage, PipelineConfig, TranslationPipeline) импортируются как раньше.

## Plan

[{"step": "\u0412\u044b\u043d\u0435\u0441\u0442\u0438 \u0441\u0442\u0430\u0434\u0438\u044e \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u0430 \u0432 app/translation_stage.py", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c \u0442\u0435\u0441\u0442\u044b \u043a\u043e\u043d\u0432\u0435\u0439\u0435\u0440\u0430 \u0438 \u043f\u043e\u043b\u043d\u0443\u044e \u043b\u0435\u043d\u0442\u0443", "done": true}]

## Rollback

git checkout dea679a -- app/pipeline.py и удалить app/translation_stage.py

## Journal

- 2026-12-06T20:47:58Z [implementation] — app/translation_stage.py created (234 lines): TranslatedMessage and run_translation(); app/pipeline.py is 414 lines after ruff format. Full suite in the review venv: 1292 passed, 60 failed, 3 skipped; 119 of the failures are 55 addon tests broken by concurrent work in addon/ (DictEngine.lua syntax error, not this task), 5 are tests/test_documentation_facts.py reading CLAUDE.md, 1 is test_qt_theme_paints (defect d).
- 2026-12-06T21:54:36Z [implementation] — AC verified: 1. [ok] 2. [ok] 3. [ok] 4. [ok] app/pipeline.py is 491 lines with app/translation_stage.py carrying run_translation(); TranslatedMessage, PipelineConfig and TranslationPipeline still import from app.pipeline; full suite green on the pipeline test files. Committed in b9a1630.
- 2026-12-07T05:38:44Z [implementation] — AC-1: ✓ app/pipeline.py 491 lines, app/translation_stage.py 234 lines after ruff format (wc -l at HEAD). AC-2: ✓ pipeline tests unchanged and green; full lane at HEAD: 1454 passed, 6 skipped. AC-3: ✓ negative: dedupe, channel, NPC and own-message filters run before the translator inside run_translation; a native-language line returns without a translator call; covered by the unchanged tests/test_pipeline*.py. AC-4: ✓ TranslatedMessage, PipelineConfig and TranslationPipeline still exported from app.pipeline. Commit b9a1630.
- 2026-12-07T05:38:46Z [implementation] — Root cause (other): app/pipeline.py grew past the 500-line cap because two sources (memory and screen) were added to a method written for one. Prevention: one stage per module — the translation stage lives in app/translation_stage.py, and the filesize gate runs in task done.
- 2026-12-07T05:38:47Z [implementation] — NO-DEAD-END: no approach of this task failed; the split landed on the first cut.
