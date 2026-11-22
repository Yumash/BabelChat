---
slug: tausik-upgrade-1-7-0
title: "Обновить фреймворк Tausik 1.5.8 → 1.7.0"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 30
defect_of: null
scope: ".tausik-lib/ (git checkout тега), .claude/ (регенерация bootstrap), .tausik/ (миграции БД), CLAUDE.md (версия фреймворка)"
scope_exclude: "app/, tests/, addon/, babelchat_scanner_*/ — код продукта не трогаем; git-операции по origin/main и GitLab — отдельные задачи"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-24T14:49:47Z"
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

Перевести .tausik-lib с detached v1.5.8 на тег v1.7.0 и перегенерировать .claude/ через bootstrap --init, чтобы проект работал на актуальном фреймворке (OpenCode-ветки, единое MCP-дерево, skill supply chain, doctor для 7 IDE).

## Acceptance Criteria

1. `git -C .tausik-lib describe --tags` показывает v1.7.0.
2. `python .tausik-lib/bootstrap/bootstrap.py --init` завершается кодом 0, .claude/ перегенерирован.
3. `.tausik/tausik.cmd status` возвращает корректный статус (28+ задач, сессия #5), БД не повреждена.
4. `.tausik/tausik.cmd doctor` не выдаёт FATAL.
5. НЕГАТИВНЫЙ КЕЙС: task-gate по-прежнему блокирует Write/Edit без активной задачи — после апгрейда попытка правки при отсутствии active task должна быть отклонена хуком, а не пройти молча.
6. Бэкап .tausik/tausik.db сделан до запуска bootstrap и лежит в scratchpad.

## Plan

## Rollback

git -C .tausik-lib checkout v1.5.8 && python .tausik-lib/bootstrap/bootstrap.py --init; восстановить .tausik/tausik.db из бэкапа в scratchpad (миграции схемы необратимы, поэтому только через бэкап).

## Journal

- 2026-07-24T14:49:32Z [implementation] — AC verified: 1. ✓ `git -C .tausik-lib describe --tags` → v1.7.0 (было v1.5.8, detached HEAD bf13a09). 2. ✓ `python .tausik-lib/bootstrap/bootstrap.py --init` → exit 0: 13 skills, 218 scripts, 3 MCP servers, 7 references, 5 roles, 3 sub-agents, venv переустановлен. Побайтовая сверка (CRLF-нормализованная) .claude/scripts/*.py и .claude/mcp/project/*.py с .tausik-lib — SAME по всем проверенным файлам. 3. ✓ `.tausik/tausik.cmd status` → Tasks 28/29 done, 1 active, Session #5, Epics 5. БД читается, миграции прошли. 4. ✓ `.tausik/tausik.cmd doctor` → "OK with 2 warning(s)", FATAL нет. WARN #1 "Bootstrap drift: could not compare" — ложное срабатывание: check_scripts_drift() в service_doctor_drift.py:143 ищет исходник в <project>/scripts, а в submodule-раскладке он в .tausik-lib/scripts → src не найден → None → WARN. WARN #2 CLAUDE.md drift 14 секций — ожидаемая кастомизация проекта. 5. ✓ НЕГАТИВНЫЙ КЕЙС: изолированная копия проекта в scratchpad с 0 active tasks; `echo '{"tool_name":"Write",...}' | CLAUDE_PROJECT_DIR=<test> python .tausik-lib/scripts/hooks/task_gate.py` → "BLOCKED: No active task ... (SENAR Rule 1)", exit=2. Тот же вызов с CLAUDE_PROJECT_DIR=реальный проект (активная задача есть) → exit=0. Гейт различает состояния, а не всегда пропускает. 6. ✓ Бэкапы до апгрейда: scratchpad/tausik.db.pre-1.7.0.bak (671 KB) + tausik.db-wal/-shm.pre-1.7.0.bak. 7. ✓ MCP self_check: drift_detected=false, stale_modules=[] (файлы watched-набора между 1.5.8 и 1.7.0 не менялись). sibling_mcp_count=1 (PID 28740) — не связано с апгрейдом.
