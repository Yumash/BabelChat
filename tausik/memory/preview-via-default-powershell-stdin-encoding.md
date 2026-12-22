---
slug: preview-via-default-powershell-stdin-encoding
title: "Preview via default PowerShell stdin encoding"
type: dead_end
tags: []
task: retail-ocr-replay-and-overlay-readability
edges: []
---

Approach: Preview via default PowerShell stdin encoding
Reason: PowerShell emitted non-ASCII test text and button glyphs as question marks. Use UTF-8 output for the synthetic preview and Unicode escapes for the two controls.
