---
slug: overlay-pyqt6-click-through-smart-overlay
title: "Overlay: PyQt6 click-through smart overlay"
type: context
tags:
  - gui
  - overlay
  - pyqt
task: null
edges: []
---

overlay.py (865 LOC) — WoW-themed chat overlay:
- WS_EX_TRANSPARENT + WS_EX_LAYERED + WS_EX_TOPMOST for click-through
- Qt.FramelessWindowHint with custom resize grip
- Channel colors: orange=Raid, blue=Party, green=Guild, white=Say, pink=Whisper
- Tab filters per channel
- Dual-line format: Original | [Translated]
- Reply widget for outgoing translation (clipboard-based, ToS compliant)
- Settings persistence: position, size, opacity, font size
