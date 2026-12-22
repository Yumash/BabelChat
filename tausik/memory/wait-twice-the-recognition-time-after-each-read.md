---
slug: wait-twice-the-recognition-time-after-each-read
title: "wait twice the recognition time after each read"
type: dead_end
tags: []
task: ocr-cadence-honours-interval
edges: []
---

Approach: wait twice the recognition time after each read
Reason: made the period about 2 s where the setting says 1 s; replaced by max(interval - took, took / 2)
