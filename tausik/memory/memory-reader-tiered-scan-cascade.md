---
slug: memory-reader-tiered-scan-cascade
title: "Memory reader: tiered scan cascade"
type: context
tags:
  - architecture
  - memory-reader
  - pymem
task: null
edges: []
---

memory_reader.py (850 LOC) scans WoW process for addon buffer markers:
1. History scan: previous 16 regions (~30ms)
2. Heap scan: regions ≤8MB (~2.5s)
3. Full scan: all regions (~7s, last resort)
Tracks seq numbers to prevent re-translation after /reload.
Adaptive rescan intervals: 2s→5s→10s→30s when stable, resets on new messages.
Exponential backoff for stale reads (2→4→8→16).
Requires admin (SeDebugPrivilege) — UAC in build.spec.
