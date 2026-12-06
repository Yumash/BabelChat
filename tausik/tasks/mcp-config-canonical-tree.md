---
slug: mcp-config-canonical-tree
title: "Убрать легаси MCP-входы из .mcp.json (одно каноническое дерево)"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: trivial
call_budget: 10
defect_of: null
scope: ".mcp.json (gitignored, пользовательский конфиг окружения)"
scope_exclude: ".claude/, .tausik/, исходники продукта, любые версионируемые файлы"
relevant_files:
  - ".mcp.json"
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T20:46:28Z"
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

После апгрейда на 1.8 self_check показывает sibling_mcp_count=1 — каждый MCP-сервер проекта стартует дважды. Причина: .mcp.json содержит два доупгрейдных входа старого стиля (системный Python, захардкоженный абсолютный путь): frai-project (полный дубль tausik-project) и web-cache (сервер-файла .claude/mcp/web-cache/server.py вообще нет). Релиз 1.7 свёл к одному каноническому MCP-дереву; bootstrap эти входы не убирает (generate_mcp_json делает merge). Убрать оба, оставив канонические codebase-rag + tausik-project + tausik-brain.

## Acceptance Criteria

1. В .mcp.json ровно три сервера: codebase-rag, tausik-project, tausik-brain — все канонического стиля (venv-Python + ${CLAUDE_PROJECT_DIR}, "type":"stdio").
2. Входы frai-project и web-cache удалены.
3. JSON валиден (парсится).
4. ПОВТОРНЫЙ bootstrap НЕ возвращает удалённые входы (merge сохраняет только оставшиеся + добавляет канонические) — проверить прогоном bootstrap после правки.
ОШИБКА/ГРАНИЦА (негативный кейс): если после правки .mcp.json не парсится как JSON, либо пропал любой из трёх канонических серверов, либо повторный bootstrap воскресил frai-project/web-cache — задача ПРОВАЛЕНА. Отдельно: web-cache указывал на несуществующий server.py — его удаление обязано быть безвредным (нечего ломать, файла и так нет).

## Plan

## Rollback

.mcp.json gitignored; бэкап .mcp.json.bak перед правкой. Откат = восстановить из .bak. Полное восстановление в любом случае: повторный bootstrap воссоздаёт канонические входы.

## Journal

- 2026-08-20T20:46:04Z [implementation] — AC verified исполнением: (1) .mcp.json парсится, ровно 3 сервера codebase-rag/tausik-project/tausik-brain, все venv-Python + type=stdio — assert прошёл. (2) frai-project и web-cache удалены — assert 'not in' прошёл. (3) JSON валиден — json.load без ошибок. (4) КЛЮЧЕВОЕ: повторный bootstrap --init прогнан после правки, servers остались {codebase-rag, tausik-brain, tausik-project}, легаси НЕ воскрешён — подтверждает, что generate_mcp_json делает merge (сохраняет оставшееся + добавляет каноническое), правка устойчива. web-cache указывал на несуществующий .claude/mcp/web-cache/server.py — удаление безвредно (ломать нечего). Бэкап .mcp.json.bak на месте. Файл gitignored — репозиторий не затронут, коммит не нужен. Эффект (устранение дублей MCP-процессов) вступит в силу при следующем перезапуске IDE.
