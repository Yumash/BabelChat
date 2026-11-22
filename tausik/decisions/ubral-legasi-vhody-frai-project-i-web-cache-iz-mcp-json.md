---
slug: ubral-legasi-vhody-frai-project-i-web-cache-iz-mcp-json
task: null
date: "2026-08-20"
edges: []
---

## Decision

Убрал легаси-входы frai-project и web-cache из .mcp.json — свёл к каноническому дереву 1.8 (codebase-rag + tausik-project + tausik-brain).

## Rationale

После апгрейда self_check показывал sibling_mcp_count=1: каждый MCP-сервер стартовал дважды. Причина — два доупгрейдных входа старого стиля (системный C:/Python311, захардкоженный абсолютный путь): frai-project дублировал tausik-project, а web-cache указывал на несуществующий server.py. bootstrap их не убирает — generate_mcp_json делает merge (сохраняет пользовательские серверы). Устойчивость правки проверена: повторный bootstrap --init легаси не воскресил. .mcp.json gitignored, репозиторий не затронут. Эффект (нет дублей процессов) — со следующего перезапуска IDE.
