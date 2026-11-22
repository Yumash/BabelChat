---
slug: pre-release-review
title: "Большое ревью ветки перед релизом, с починкой найденного"
status: done
epic: null
story: null
complexity: complex
role: architect
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/CompanionBuffer.lua"
  - "app/memory_reader_linux.py"
  - "app/memory_reader_windows.py"
  - "app/overlay.py"
  - "app/translators/base.py"
  - "app/translators/gigachat_provider.py"
  - "app/translators/service.py"
  - "babelchat_scanner_win/src/anchor.rs"
  - "babelchat_scanner_win/src/process.rs"
  - "babelchat_scanner_win/src/scan.rs"
  - "docs/tech/addon.md"
  - "docs/tech/architecture.md"
  - "docs/tech/memory-reader.md"
  - store-description.md
  - "tausik/gates.json"
  - "tests/test_anchor_path.py"
  - "tests/test_buffer_pulse.py"
  - "tests/test_documentation_facts.py"
  - "tests/test_refusal_and_stall.py"
  - "tests/test_reload_suppression.py"
scope_paths:
  - "app/*"
  - "addon/BabelChat/*"
  - "babelchat_scanner_win/src/*"
  - "tests/*"
  - "docs/*"
  - "README*.md"
  - "CHANGELOG*.md"
  - CLAUDE.md
  - store-description.md
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T18:31:48Z"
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

Ветка addon-update-3.4 пригодна к релизу: найденные дефекты исправлены, а не только перечислены, каждое исправление покрыто тестом и проверено мутацией

## Acceptance Criteria

1. Просмотрены все изменения ветки против main по областям: сканер на Rust, Lua аддона, чтение памяти, конвейер, провайдеры, оверлей, конфиг, тесты. 2. Каждый найденный дефект либо исправлен с тестом, либо записан с обоснованием, почему не чинится сейчас. 3. Ошибка при слабом тесте: тесты, которые не могут упасть, найдены и переписаны — проверяется мутацией на каждом. 4. Полный прогон зелёный, CI зелёный, ruff чист, Rust собирается с -D warnings.

## Plan

## Rollback

git revert коммитов задачи; каждое исправление отдельным коммитом, чтобы откатывалось поштучно

## Journal

- 2026-08-23T18:31:24Z [implementation] — AC-1: ✓ Просмотрены по областям: сканер на Rust (пять модулей), Lua аддона, чтение памяти Windows и Linux, цепочка провайдеров, конфиг с миграциями, оверлей, тесты. AC-2: ✓ Найдено и исправлено шесть дефектов, каждый с тестом: утечка дескрипторов процесса в обоих параллельных сканах (по четыре на скан, у прежнего непрерывно сканировавшего читателя — тысячи в час до отказа OpenProcess); раскрутка на четыре попытки в секунду после неудачной сборки буфера, потому что lastRebuild ставится в конце той сборки, которая не дошла до конца; пульс, увеличиваемый до склейки, из-за чего после /reload он шёл назад; список подавления после перезагрузки, очищаемый ПОСЛЕ фильтрации по нему, из-за чего первое сообщение за границей окна всё равно терялось; отказ провайдера, терявшийся в цепочке, потому что возвращалась ошибка последнего, а последний — беcключевой запасной; константа provider_refused, объявленная в двух модулях. AC-3: ✓ Ошибка при слабом тесте: два теста не могли упасть и переписаны (порядок фиксируется по исходнику там, где поведение под offscreen-платформой его не воспроизводит); отдельно просканированы все тесты без assert — три остались как осознанные дымовые проверки «не падает» с объяснением. Мутаций по этому заходу: 5+4+3, все пойманы. AC-4: ✓ 1006 тестов проходят, ruff чист, крейт собирается с -D warnings. Domain: утечку дескрипторов и раскрутку нашли чтением, а не отладкой, — оба проявились бы только в долгой сессии у пользователя.
