---
slug: architecture-dual-path-message-delivery
title: "Architecture: Dual-path message delivery"
type: context
tags:
  - addon
  - architecture
  - file-watcher
  - memory-reader
task: null
edges: []
---

WoWTranslator uses two paths to receive chat messages:
1. PRIMARY: Addon memory buffer — addon writes CHAT_MSG_* to Lua string with markers (__WCT_BUF__/__WCT_END__), companion reads via ReadProcessMemory every 500ms. Latency &lt; 1s.
2. FALLBACK: File watcher — polls WoWChatLog.txt every 1s. WoW buffers this file with ~4KB buffer = 1-5 min delay.
Pipeline deduplicates via (author, text) TTL 30s. Only one source active at a time (memory reader disables file watcher).
