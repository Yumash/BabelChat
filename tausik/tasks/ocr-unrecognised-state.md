---
slug: ocr-unrecognised-state
title: "OCR: нераспознанная строка становится сообщением CHANNEL:0:OCR, состояние ocr_unrecognised недостижимо"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: null
call_budget: null
defect_of: screen-transport-spike
scope: "app/ocr_parse.py, tests/test_ocr_parse.py, tests/test_ocr_diagnostics.py"
scope_exclude: "app/ocr_reader.py, app/pipeline.py, addon"
relevant_files:
  - "app/ocr_parse.py"
  - "app/ocr_vocabulary.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_diagnostics.py"
  - "tests/test_ocr_never_opens_the_game.py"
scope_paths:
  - "app/ocr_parse.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_diagnostics.py"
  - "app/ocr_vocabulary.py"
  - "tests/test_ocr_never_opens_the_game.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T05:35:51Z"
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

frame_from_lines в app/ocr_parse.py превращает любую строку, которая не распознана как чат и не похожа на системную, в ScreenMessage CHANNEL:0:OCR от автора Unknown. Из-за этого условие any(e.msg is not None) всегда истинно: проблема ocr_unrecognised недостижима, отчёт теста области помечает всё как ✓, а системный и мусорный текст уходит в перевод. Вернуть контракт: нераспознанная строка остаётся записью кадра (якорь для сравнения кадров, строка ? в отчёте), но сообщением не становится.

## Acceptance Criteria

1. Кадр из строк, которые не чат и не системные уведомления, даёт записи с msg=None; отчёт теста области помечает каждую такую строку как ? и содержит wizard.source.test_none_chat (красный tests/test_ocr_diagnostics.py:62 становится зелёным). 2. После 3 проходов с 3 и более строками без чата OcrChatWatcher.problem равно ocr_unrecognised и сбрасывается, как только распознан чат (красные :180 и :185 зелёные). 3. НЕГАТИВНЫЙ СЦЕНАРИЙ: кадр только из настоящего чата доставляется в пайплайн, и вотчер, читающий только чат, никогда не сообщает ocr_unrecognised; неизвестная строка в кадре, где есть чат, не доставляется как сообщение Custom от Unknown и не попадает в перевод. 4. Оба теста контрибьютора, закреплявшие CHANNEL:0:OCR в tests/test_ocr_parse.py, переписаны под новый контракт, а не удалены.

## Plan

[{"step": "\u0423\u0431\u0440\u0430\u0442\u044c fallback CHANNEL:0:OCR \u0438 \u0432\u0435\u0440\u043d\u0443\u0442\u044c msg=None", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u043f\u0438\u0441\u0430\u0442\u044c \u0434\u0432\u0430 \u0442\u0435\u0441\u0442\u0430 \u043a\u043e\u043d\u0442\u0440\u0438\u0431\u044c\u044e\u0442\u043e\u0440\u0430 \u043d\u0430 \u043d\u0435\u0433\u0430\u0442\u0438\u0432\u043d\u044b\u0439 \u043a\u043e\u043d\u0442\u0440\u0430\u043a\u0442", "done": true}, {"step": "\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043d\u0435\u0433\u0430\u0442\u0438\u0432\u043d\u044b\u0439 \u0442\u0435\u0441\u0442: \u0447\u0430\u0442 \u0434\u043e\u0441\u0442\u0430\u0432\u043b\u044f\u0435\u0442\u0441\u044f, ocr_unrecognised \u043d\u0435 \u043f\u043e\u0434\u043d\u0438\u043c\u0430\u0435\u0442\u0441\u044f", "done": true}, {"step": "verify \u0438 \u0437\u0430\u043a\u0440\u044b\u0442\u044c \u0437\u0430\u0434\u0430\u0447\u0443", "done": true}]

## Rollback

git checkout dea679a -- app/ocr_parse.py tests/test_ocr_parse.py tests/test_ocr_diagnostics.py

## Journal

- 2026-12-06T20:38:23Z [implementation] — Root cause confirmed: frame_from_lines (app/ocr_parse.py:333-339) wrapped every unclassified non-system line into ScreenMessage CHANNEL:0:OCR, so any(e.msg is not None) in OcrChatWatcher._run was always true. Fallback removed. Formatter took ocr_parse.py to 546 lines, so the channel/verb vocabulary moves to app/ocr_vocabulary.py.
- 2026-12-06T20:40:05Z [implementation] — Fixed: fallback removed from frame_from_lines; vocabulary moved to app/ocr_vocabulary.py (ocr_parse.py 442 lines). tests/test_ocr_parse.py, test_ocr_diagnostics.py, test_ocr_never_opens_the_game.py: 165 passed. Negative: real chat still delivered, ocr_unrecognised not raised, unknown lines among chat not delivered. Mutation check: with dea679a app/ocr_parse.py the 3 formerly red tests and the 4 new/rewritten tests fail (7 failed).
- 2026-12-06T21:53:11Z [implementation] — AC verified: 1. [ok] 2. [ok] 3. [ok] 4. [ok] tests/test_ocr_diagnostics.py: the 3 formerly red tests are green, 2 tests added (chat is still delivered, ocr_unrecognised is not raised; unknown lines among chat are not delivered); tests/test_ocr_parse.py rewritten to the opposite contract, 1 added. OCR test files: 121 passed. Committed in e81aeda.
- 2026-12-06T22:04:03Z [implementation] — Root cause: frame_from_lines wrapped every unclassified, non-system line into a CHANNEL:0:OCR message, so the watcher's any(e.msg is not None) was always true and ocr_unrecognised was unreachable.
- 2026-12-07T05:35:30Z [implementation] — AC-1: ✓ tests/test_ocr_diagnostics.py — the three formerly red tests are green; a frame of non-chat lines gives msg=None entries, the report marks each as ?, after 3 passes the problem is ocr_unrecognised. AC-2: ✓ same file — the problem resets as soon as chat is recognised. AC-3: ✓ negative: tests added that a chat-only frame is delivered and ocr_unrecognised is not raised; unknown lines among chat are not delivered to the pipeline. AC-4: ✓ tests/test_ocr_parse.py rewritten to the new contract (1 added), none deleted. OCR test files: 121 passed. Verify run #291: full lane 1454 passed, 6 skipped. Commit e81aeda.
- 2026-12-07T05:35:31Z [implementation] — Root cause (logic defect): frame_from_lines wrapped every unclassified, non-system line into a CHANNEL:0:OCR message, so the watcher's any(e.msg is not None) was always true and ocr_unrecognised was unreachable.
- 2026-12-07T05:35:32Z [implementation] — NO-DEAD-END: no approach of this task failed; the only detour was the 500-line cap, solved by moving the vocabulary to app/ocr_vocabulary.py.
