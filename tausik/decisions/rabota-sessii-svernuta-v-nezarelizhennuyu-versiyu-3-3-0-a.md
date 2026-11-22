---
slug: rabota-sessii-svernuta-v-nezarelizhennuyu-versiyu-3-3-0-a
task: release-bump-3-3-0
date: "2026-07-25"
edges: []
---

## Decision

Работа сессии свёрнута в незарелиженную версию 3.3.0, а не в новую 3.4.0.

## Rationale

Последний тег — v3.2.0, а CHANGELOG уже держал открытую секцию [3.3.0] под Linux/GTK-работу контрибьютора. Наши изменения (deb/rpm-пакеты, три фикса сборки, возврат тестов, CI-гард) — продолжение того же Linux-релиза, а не отдельный цикл. pyproject отставал на 3.1.0, about_dialog/TOC на 3.2.0 — свели всё к 3.3.0 разом (convention #9).
