---
slug: verify-before-main-was-merged-into-the-branch-2
title: "verify before main was merged into the branch"
type: dead_end
tags: []
task: ocr-reader-survives-foreign-errors
edges: []
---

Approach: verify before main was merged into the branch
Reason: test_dedupe had no baseline on the branch (it was added on main in 4cf4320), so every run was red until 1f7e913
