---
slug: pipe-unicode-changelog-replacements-using-the-default
title: "Pipe Unicode changelog replacements using the default PowerShell output encoding"
type: dead_end
tags: []
task: publish-350-alpha-3
edges: []
---

Approach: Pipe Unicode changelog replacements using the default PowerShell output encoding
Reason: Non-ASCII text was altered on stdin; the Python assertion protected both changelogs. Use explicit UTF-8 output.
