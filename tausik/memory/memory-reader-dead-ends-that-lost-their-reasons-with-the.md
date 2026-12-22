---
slug: memory-reader-dead-ends-that-lost-their-reasons-with-the
title: "Memory reader dead ends that lost their reasons with the hand-written CLAUDE.md"
type: dead_end
tags:
  - claude-md
  - dead-end
  - memory-reader
task: null
edges: []
---

Three dead ends of the hand-written CLAUDE.md survived only as phrases in tests/test_documentation_facts.py::test_claude_md_records_what_was_tried_and_failed: aligning the buffer length; searching where the buffer lived recently; a pointer to the string itself. All three were learned in one session of the memory reader. Their reasons were never copied into memory, docs or a Claude transcript, and TAUSIK 1.17.0 overwrote the hand-written file; the owner has no other copy (2026-12-07). Do not retry these approaches blindly; if the reason for one is recalled, write it here. The test that pinned them skips on the generated CLAUDE.md.
