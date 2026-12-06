---
slug: project-structure-and-module-map
title: "Project structure and module map"
type: convention
tags:
  - build
  - conventions
  - structure
task: null
edges: []
---

23 Python modules in app/ (7,148 LOC) + 1 Lua addon (339 LOC) = 7,487 total.
Entry: app/main.py. Build: pyinstaller build.spec → single .exe (uac_admin).
Tests: pytest, 103 tests in tests/ (cache, parser, phrasebook, glossary, text_utils).
Dependencies: PyQt6, pymem, lingua-py, deepl, watchdog, python-dotenv.
Python 3.12+. Lint: ruff (100 char lines). Config: pyproject.toml.
