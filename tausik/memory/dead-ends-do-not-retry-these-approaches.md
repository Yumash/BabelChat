---
slug: dead-ends-do-not-retry-these-approaches
title: "Dead ends: DO NOT retry these approaches"
type: gotcha
tags:
  - addon
  - dead-ends
  - memory-reader
  - taint
task: null
edges: []
---

These approaches were tried and failed — never revisit:
1. CRT FILE* buffer reading — WoW doesn't use stdio
2. LoggingChat toggle flush — doesn't close file handle
3. Chat ring buffer offsets — wrong for TWW 12.0+
4. AddMessage hooks — cause taint in TWW (switched to GetMessageInfo polling)
5. Addon HTTP/filesystem — WoW sandbox forbids all external I/O
