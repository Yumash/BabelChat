---
slug: obnovil-tausik-1-16-3-1-17-0-teg-v1-17-0-snapshot-f260c94
task: null
date: "2026-12-06"
edges: []
---

## Decision

Обновил TAUSIK 1.16.3 -> 1.17.0 (тег v1.17.0, снапшот f260c94): checkout тега в .tausik-lib, затем bootstrap --ide all

## Rationale

Автор фреймворка выпустил 1.17.0 фиксом 2026-12-06; doctor до обновления давал FAIL по Cursor attestation, после обновления FAIL нет. Схема БД переехала 90 -> 93. Хост (VS Code с MCP-процессом 1.16.3) перезапустить после обновления: запущенный процесс MCP отвечает версией 1.16.3
