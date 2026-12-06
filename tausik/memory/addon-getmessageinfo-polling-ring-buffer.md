---
slug: addon-getmessageinfo-polling-ring-buffer
title: "Addon: GetMessageInfo polling + ring buffer"
type: context
tags:
  - addon
  - core
  - lua
  - tww
task: null
edges: []
---

Core.lua (339 LOC) captures chat via GetMessageInfo() polling (NOT AddMessage hooks — taint in TWW).
- Polls all 10 ChatFrames every 200ms
- Ring buffer 50 messages with markers __WCT_BUF__ / __WCT_END__
- Format: SEQ|RAW|timestamp [Channel] Author-Server: text
- Flush every 1.5s (creates new Lua string address for memory reader)
- Secret value handling: pcall-wrapped concat for instance chat (tainted strings)
- Null-byte detection: truncates at first \x00 (taint corruption)
- SavedVariable: ChatTranslatorHelperDB.wctbuf
- TOC Interface: 120001 (TWW)
