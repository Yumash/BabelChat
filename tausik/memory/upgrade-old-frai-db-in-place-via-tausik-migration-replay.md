---
slug: upgrade-old-frai-db-in-place-via-tausik-migration-replay
title: "Upgrade old frai.db in place via Tausik migration replay (run_migrations v7->v37)"
type: dead_end
tags:
  - migration
  - tausik
task: release-tausik-v312
edges: []
---

Approach: Upgrade old frai.db in place via Tausik migration replay (run_migrations v7->v37)
Reason: frai diverged as a sibling fork; replay fails with 'duplicate column receipt_json'. Instead copy rows into a fresh v37 DB — frai's data tables are a clean column-subset (preserve id for epics/stories/tasks; let decisions/memory/sessions/events autoincrement).
