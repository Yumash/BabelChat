---
slug: architecture-multi-tier-translation-pipeline
title: "Architecture: Multi-tier translation pipeline"
type: context
tags:
  - architecture
  - deepl
  - pipeline
  - translation
task: null
edges: []
---

Translation goes through 6 tiers to minimize API calls:
1. Abbreviations (glossary.py) — 80 safe WoW abbrevs, instant, no API
2. Phrasebook (phrasebook.py) — 100+ phrases in 5 langs, instant
3. Cache (cache.py) — LRU memory (1000) + SQLite persistent (7-day TTL)
4. Slang expansion (slang.py) — gaming slang→plain English before API
5. WoW term expansion (glossary.py) — context-gated (2+ terms required), 102 terms
6. DeepL API (translator.py) — last resort, with context hint "World of Warcraft raid group chat"
