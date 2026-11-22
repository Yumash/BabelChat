---
slug: release-bump-3-3-0
title: "Согласовать версию до 3.3.0 во всех местах + CHANGELOG"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: null
tier: light
call_budget: 15
defect_of: null
scope: "pyproject.toml, app/about_dialog.py, addon/BabelChat/BabelChat.toc, CHANGELOG.md — ветка release-3.3.0 от origin/main, доставка через MR"
scope_exclude: "Код продукта, build-*, .github/ — только версии и changelog"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-25T05:53:59Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 0
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Привести версию к 3.3.0 одновременно в pyproject.toml (отстал на 3.1.0), about_dialog.py (3.2.0), addon TOC (3.2.0) — правило из convention #9 «бампать во всех местах разом». Дополнить незарелиженную секцию CHANGELOG [3.3.0] тем, что добавлено в эту сессию: deb/rpm-пакеты + install-tested CI, три фикса Linux-сборки, возврат тестов, CI-гард.

## Acceptance Criteria

1. pyproject.toml, app/about_dialog.py (VERSION), addon/BabelChat/BabelChat.toc — все три показывают 3.3.0.
2. CHANGELOG [3.3.0] дополнен изменениями сессии (deb/rpm + install-tested CI, три фикса сборки, возврат 124 тестов, CI-гард).
3. ruff чист.
НЕГАТИВНЫЙ КЕЙС / ГРАНИЦА: после бампа `grep -E '3\.(1|2)\.0' pyproject.toml app/about_dialog.py addon/BabelChat/BabelChat.toc` обязан вернуть ПУСТО (ненулевой grep exit). Если находит старую версию — рассинхрон не устранён, задача провалена. Именно рассинхрон (pyproject 3.1.0 против about_dialog 3.2.0) — исходная проблема.

## Plan

## Rollback

git checkout origin/main -- <files> или закрыть PR/удалить ветку. Ничего не тегируется — тег остаётся за пользователем.

## Journal

- 2026-07-25T05:53:53Z [implementation] — AC verified: 1. ✓ pyproject.toml=3.3.0, app/about_dialog.py VERSION=3.3.0, addon/BabelChat/BabelChat.toc Version=3.3.0. about_dialog — единый источник для UI (импортируется overlay.py, settings_dialog.py). 2. ✓ CHANGELOG [3.3.0] дополнен: Added — Linux-пакеты AppImage/deb/rpm с install-tested CI; Fixed — три дефекта сборки (GTK4 core typelibs, layer-shell soname+hook, graceful fallback); новая секция Tests — возврат 124 тестов (2%→18%) + CI-гард по числу тестов. Дата обновлена 2026-07-14 → 2026-07-25 (контент релиза стал полным). 3. ✓ ruff check app/about_dialog.py — All checks passed. НЕГАТИВ ✓ (исполнением): grep -E '3\.(1|2)\.0' по трём файлам → «OK: старых версий нет» (grep exit 1). Рассинхрон устранён — до правки pyproject 3.1.0 расходился с about_dialog 3.2.0 на две минорки. Domain: версия — контракт для пользователя (About-диалог, TOC аддона в WoW, метаданные пакета). Согласованность 3.3.0 во всех точках означает, что установленный deb/rpm, аддон в игре и окно About покажут одно и то же число, а не три разных. Тег остаётся за мейнтейнером — коммит ничего не тегирует.
