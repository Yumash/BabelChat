---
slug: pipeline-ocr-falls-back-to-file
title: "OCR без области, движка или захвата не откатывается на WoWChatLog.txt"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: null
tier: null
call_budget: null
defect_of: screen-transport-spike
scope: "app/pipeline.py, app/ocr_reader.py, tests/test_ocr_source.py"
scope_exclude: "app/setup_wizard.py, app/setup_wizard_gtk.py, addon"
relevant_files:
  - "app/pipeline.py"
  - "app/ocr_reader.py"
  - "tests/test_ocr_source.py"
scope_paths:
  - "app/pipeline.py"
  - "app/ocr_reader.py"
  - "tests/test_ocr_source.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T22:08:06Z"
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

TranslationPipeline._start_source в режиме OCR всегда возвращает True. Когда экранному источнику нечего читать (нет области, нет движка распознавания, захват экрана недоступен), он молчит вечно, файловый вотчер не запускается, и мастер настройки позволяет сохранить источник без области, после которого чат не идёт вообще. Сделать так: источник по-прежнему сообщает о проблеме через .problem, а пока проблема не даёт ему читать, его подменяет WoWChatLog.txt; как только источник снова может читать, подмена снимается, чтобы сообщение не приходило дважды.

## Acceptance Criteria

1. НЕГАТИВНЫЙ СЦЕНАРИЙ: при источнике OCR с работающей областью файловый вотчер не запускается, сообщения идут только с экрана, и на проблемы ocr_unrecognised и ocr_black файл не подменяет источник. 2. Когда вотчер экрана сообщает ocr_no_region, ocr_no_engine или ocr_capture, файловый вотcher запускается и сообщение из WoWChatLog.txt доставляется; когда сообщение о проблеме снято, файловый вотчер останавливается. 3. Реальный поток: конвейер запущен с OCR без области читает файл и показывает статус ocr_no_region; после выбора области в настройках файл останавливается и новое сообщение доставляется с экрана ровно один раз. 4. Вотчер источника, который уже заменён, не может запустить или остановить файловый вотчер.

## Plan

[{"step": "OcrChatWatcher \u0441\u043e\u043e\u0431\u0449\u0430\u0435\u0442 \u043e \u043f\u0440\u043e\u0431\u043b\u0435\u043c\u0430\u0445 \u0447\u0435\u0440\u0435\u0437 callback", "done": true}, {"step": "\u041a\u043e\u043d\u0432\u0435\u0439\u0435\u0440 \u043f\u043e\u0434\u043c\u0435\u043d\u044f\u0435\u0442 \u0444\u0430\u0439\u043b\u043e\u043c \u0438\u0441\u0442\u043e\u0447\u043d\u0438\u043a, \u043a\u043e\u0442\u043e\u0440\u044b\u0439 \u043d\u0435 \u043c\u043e\u0436\u0435\u0442 \u0447\u0438\u0442\u0430\u0442\u044c", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b: \u0441 \u043e\u0431\u043b\u0430\u0441\u0442\u044c\u044e \u0444\u0430\u0439\u043b \u043d\u0435 \u0437\u0430\u043f\u0443\u0441\u043a\u0430\u0435\u0442\u0441\u044f, \u0431\u0435\u0437 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043f\u043e\u0434\u043c\u0435\u043d\u044f\u0435\u0442, \u043f\u0435\u0440\u0435\u0434\u0430\u0447\u0430 \u043f\u0440\u0438 \u0432\u044b\u0431\u043e\u0440\u0435 \u043e\u0431\u043b\u0430\u0441\u0442\u0438", "done": true}]

## Rollback

git checkout dea679a -- app/ocr_reader.py; откатить правки app/pipeline.py и tests/test_ocr_source.py этой задачи

## Journal

- 2026-12-06T20:55:05Z [implementation] — Fixed: OcrChatWatcher gained on_problem (app/ocr_reader.py), called with the problem name when it is set and "" when cleared, muted once the reader is stopped. TranslationPipeline._on_ocr_problem starts the file watcher while the problem is ocr_no_region, ocr_no_engine or ocr_capture and stops it when the problem clears; gated by the source token. 6 tests added and 1 updated in tests/test_ocr_source.py, incl. a real-thread handover. Scoped run 112 passed; test_ocr_source.py green 3 times in a row.
- 2026-12-06T21:54:03Z [implementation] — AC verified: 1. [ok] 2. [ok] 3. [ok] 4. [ok] tests/test_ocr_source.py: 6 tests added and 1 updated, including a real-thread handover when an area is chosen in Settings; 8 fail without the on_problem callback. The wizard is deliberately not blocked: finishing without an area gives the file stand-in and the ocr_no_region status. Committed in b9a1630.
- 2026-12-06T22:03:59Z [implementation] — Root cause: _start_source returned True unconditionally in OCR mode, so no fallback to WoWChatLog.txt existed and the wizard could finish with OCR and no region. Fix: the watcher reports each problem as it is set or cleared, and while it is ocr_no_region, ocr_no_engine or ocr_capture the pipeline runs WoWChatLog.txt as a stand-in. Domain: a user who finishes the wizard without an area still gets chat from the file and a named status.
- 2026-12-06T22:05:08Z [implementation] — AC verified: 1. ✓ 2. ✓ 3. ✓ 4. ✓ Root cause: _start_source returned True unconditionally in OCR mode. tests/test_ocr_source.py: 6 tests added and 1 updated, including a real-thread handover when an area is chosen in Settings; verify run #270 green, 155 tests passed. The wizard is deliberately not blocked.
- 2026-12-06T22:07:28Z [implementation] — NO-DEAD-END: the red verify runs were test_dedupe without a baseline on the branch until main was merged in 1f7e913; the fix itself passed from its first run.
