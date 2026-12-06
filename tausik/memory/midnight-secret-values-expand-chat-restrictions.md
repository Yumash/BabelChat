---
slug: midnight-secret-values-expand-chat-restrictions
title: "Midnight: Secret Values expand chat restrictions"
type: gotcha
tags:
  - addon
  - midnight
  - secret-values
  - taint
task: null
edges: []
---

In TWW, GetMessageInfo() returns tainted strings in instances (M+, PvP, boss encounters). Addon handles this with pcall-wrapped concat and per-frame filtering. In Midnight, these restrictions may expand — need to verify which chat channels are affected and whether GetMessageInfo() still works as read-only. WoWChatLog.txt is NOT affected by Secret Values — fallback path remains viable.
