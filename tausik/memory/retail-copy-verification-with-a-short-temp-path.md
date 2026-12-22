---
slug: retail-copy-verification-with-a-short-temp-path
title: "Retail copy verification with a short temp path"
type: dead_end
tags: []
task: retail-alpha-ocr-local-install
edges: []
---

Approach: Retail copy verification with a short temp path
Reason: PowerShell returned long file paths for a short root alias, so the relative-path comparison differed. Restored Retail 3.4.1 and verified the staged copy with the full temp path.
