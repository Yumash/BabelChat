---
slug: pipeline-switch-stops-file-watcher
title: "Смена источника не останавливает файловый вотчер: OCR и WoWChatLog.txt дают дубли"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: null
call_budget: null
defect_of: screen-transport-spike
scope: "app/pipeline.py, tests/test_ocr_source.py"
scope_exclude: "app/ocr_reader.py, app/setup_wizard*, addon"
relevant_files:
  - "app/pipeline.py"
  - "app/watcher.py"
  - "tests/test_ocr_source.py"
scope_paths:
  - "app/pipeline.py"
  - "tests/test_ocr_source.py"
  - "app/watcher.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:44:11Z"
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

TranslationPipeline._switch_source останавливает только memory и OCR вотчеры. ChatLogWatcher (self._watcher), запущенный как запасной источник, продолжает работать после смены источника, и тогда OCR и WoWChatLog.txt доставляют одно сообщение дважды. Кроме того, результат повторного запуска игнорируется: если новый источник не стартовал, файловый вотчер не подхватывает работу и чат замолкает. Сделать смену источника атомарной: остановить всё, что доставляло, затем запустить то, что может работать, с откатом на файл.

## Acceptance Criteria

1. НЕГАТИВНЫЙ СЦЕНАРИЙ: конвейер, читавший файл (запасной режим), после смены источника на OCR с областью останавливает файловый вотчер и доставляет сообщение только из OCR; при обратной смене поток старого источника остановлен и файл не запущен, пока новый источник работает. 2. Если после смены новый источник не может стартовать, файловый вотчер запускается и сообщения идут из файла. 3. Устаревший источник, поток которого не успел остановиться, не может доставить сообщение после смены. 4. Существующие тесты tests/test_ocr_source.py проходят.

## Plan

[{"step": "\u041e\u0441\u0442\u0430\u043d\u0430\u0432\u043b\u0438\u0432\u0430\u0442\u044c \u0444\u0430\u0439\u043b\u043e\u0432\u044b\u0439 \u0432\u043e\u0442\u0447\u0435\u0440 \u043f\u0440\u0438 \u0441\u043c\u0435\u043d\u0435 \u0438\u0441\u0442\u043e\u0447\u043d\u0438\u043a\u0430 \u0438 \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0442\u044c \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442 \u0437\u0430\u043f\u0443\u0441\u043a\u0430", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0442\u0435\u0441\u0442\u044b \u043d\u0430 \u0441\u043c\u0435\u043d\u0443 \u0432 \u043e\u0431\u0435 \u0441\u0442\u043e\u0440\u043e\u043d\u044b \u0438 \u043d\u0430 \u043e\u0442\u043a\u0430\u0442", "done": true}, {"step": "verify", "done": true}]

## Rollback

Откатить правки app/pipeline.py и tests/test_ocr_source.py этой задачи: git checkout dea679a -- app/pipeline.py tests/test_ocr_source.py (после задачи pipeline-split-translation-stage вернуть и app/translation_stage.py)

## Journal

- 2026-12-06T20:51:11Z [implementation] — Fixed in app/pipeline.py: _switch_source stops the file watcher and routes through _start_sources (live source, else file); callbacks of a source are gated by a token so a thread outliving its stop cannot deliver. app/watcher.py: is_running, idempotent start, quiet stop. 4 tests added in tests/test_ocr_source.py; mutation check: old switch logic fails 1 test, gate removed fails 1 test. Scoped run: 104 passed.
- 2026-12-06T21:53:38Z [implementation] — AC verified: 1. [ok] 2. [ok] 3. [ok] 4. [ok] tests/test_ocr_source.py: 4 tests added (file to screen, failed start hands back to the file, screen to memory, a replaced source's late line is dropped); each fails against the old switch logic or without the token gate. Committed in b9a1630.
- 2026-12-06T22:03:59Z [implementation] — Root cause: _switch_source stopped only the memory and OCR watchers and ignored the result of the restart, so after a switch OCR and WoWChatLog.txt both delivered.
- 2026-12-07T05:38:51Z [implementation] — AC-1: ✓ negative: tests/test_ocr_source.py — after a switch from file to screen the file watcher is stopped and the message arrives once; the reverse switch stops the old source thread and does not start the file while the new source works. AC-2: ✓ a switch whose new source cannot start hands back to the file watcher and lines flow from the file. AC-3: ✓ a line delivered by a replaced source's late thread is dropped by the token gate. AC-4: ✓ tests/test_ocr_source.py green; full lane at HEAD: 1454 passed, 6 skipped. Commit b9a1630.
- 2026-12-07T05:38:52Z [implementation] — Root cause (race-condition): _switch_source stopped only the memory and OCR watchers and ignored the result of the restart, so after a switch OCR and WoWChatLog.txt both delivered, and a thread outliving its stop could still deliver. Prevention: _switch_source stops everything that delivered, routes through _start_sources (live source, else file), and gates every callback by a token that names the sources now in use.
- 2026-12-07T05:38:54Z [implementation] — NO-DEAD-END: no approach of this task failed; the token gate was part of the first design and the mutation check removed it to see the test go red.
