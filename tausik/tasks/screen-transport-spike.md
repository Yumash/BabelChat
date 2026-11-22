---
slug: screen-transport-spike
title: "Разведка: пиксельный транспорт буфера чата без хэндла на процесс (3.5.0)"
status: planning
epic: null
story: null
complexity: complex
role: architect
stack: python
tier: substantial
call_budget: 80
defect_of: null
scope: "Разведка: addon/BabelChat (новый файл кодировщика полоски), прототип захвата в app/ или в отдельном скрипте, тесты. Не трогать: memory_reader*, native_scanner, Rust-сканер, релизные тексты."
scope_exclude: null
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: null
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

Таймбоксированная проверка на живом WoW: аддон кодирует записи буфера в полоску пикселей (PixelUtil, блоки 2×2/4×4, якорь, CRC, пульс), компаньон снимает только эту область 4 раза в секунду (dxcam/mss на Windows) и декодирует. Ответить go/no-go по вопросам: borderless vs exclusive fullscreen, render scale и HDR, стоимость захвата, Wayland-портал, пропускная способность. При go — фича 3.5.0, закрывающая GitHub issue #16 по существу. Тикет в GitHub: milestone 3.5.0.

## Acceptance Criteria

1. На живом WoW (Windows) аддон рисует полоску с якорём, заголовком (длина+CRC), пульсом и записями буфера; компаньон снимает только эту область 4 раза в секунду и декодирует их без единого OpenProcess. 2. Измерено: работает ли в borderless и в exclusive fullscreen; поведение при render scale 50/100/200 % и UI scale; HDR вкл/выкл; стоимость захвата (CPU компаньона и frame time игры). 3. Пропускная способность: кольцо последних N записей помещается в один кадр при ≤255 UTF-8 символов на строку. 4. Вердикт go/no-go записан решением (tausik decide) с числами; при go — задача на фичу 3.5.0. 5. Negative: тест по исходнику, что путь захвата экрана не импортирует и не вызывает ничего из memory_reader*/native_scanner/pymem/OpenProcess. 6. GitHub issue #17 (milestone 3.5.0) обновлён результатами разведки.

## Plan

## Rollback

Разведка не мержится в main до вердикта go; ветка удаляется при no-go

## Journal

- 2026-09-24T09:07:48Z [planning] — GitHub: issue #17 https://github.com/Yumash/BabelChat/issues/17, milestone 3.5.0 https://github.com/Yumash/BabelChat/milestone/1. Мотивация — issue #16 (EULA/ACA: чтение памяти и хэндл на процесс). Prior art: LibSerpix (MIT) — якорный столбец #2a0045, 3 байта/пиксель, CBOR, 512 пикселей; gotchas: столбец иногда рисуется в 2 px, пиксель между состояниями.
