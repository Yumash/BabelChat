---
slug: rejected-adopting-prat-s-chat-capture-and-historybuffer
task: null
date: "2026-06-15"
edges: []
---

## Decision

Rejected adopting Prat's chat capture and historyBuffer reading

## Rationale

historyBuffer is CircularBuffer(120) wiped on /reload (useless for backfill); author/GUID/channel already available cleaner at CHAT_MSG_ event time; reading it adds the same secret-value hazard during encounters for zero gain; Prat's RawHook capture is the taint path we avoid. Keep GetMessageInfo polling + persisted wctbuf.
