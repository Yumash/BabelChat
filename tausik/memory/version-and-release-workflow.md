---
slug: version-and-release-workflow
title: "Version and release workflow"
type: convention
tags:
  - build
  - release
  - version
task: null
edges: []
---

Version tracked in pyproject.toml, addon TOC, and CHANGELOG.md. Current: 1.0.8.
Build: pyinstaller build.spec → dist2/WoWTranslator.exe (single file, admin required).
Release script: scripts/publish.py (builds .exe, pushes to remote).
Addon distributed as addon/ChatTranslatorHelper/ folder (copy to WoW Interface/AddOns/).
ALWAYS bump version in all 3 places simultaneously.
