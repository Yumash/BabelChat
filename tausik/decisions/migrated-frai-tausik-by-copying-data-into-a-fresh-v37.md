---
slug: migrated-frai-tausik-by-copying-data-into-a-fresh-v37
task: release-tausik-v312
date: "2026-06-15"
edges: []
---

## Decision

Migrated frai->Tausik by copying data into a fresh v37 schema instead of migration replay

## Rationale

frai.db was schema_version=7 but diverged; replay errored. Data-copy preserved 24 tasks/9 memory/6 decisions/5 epics/7 stories/66 events. .tausik-lib kept as gitignored local clone (not committed submodule) to match repo's local-dev-tools convention.
