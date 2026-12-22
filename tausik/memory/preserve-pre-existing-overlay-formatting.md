---
slug: preserve-pre-existing-overlay-formatting
title: "Preserve pre-existing overlay formatting"
type: dead_end
tags: []
task: overlay-translation-on-its-own-line
edges: []
---

Approach: Preserve pre-existing overlay formatting
Reason: Project ruff_format gate checks each touched file and rejects its old formatting. Restored required formatting for both overlays.
