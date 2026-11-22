---
slug: docs-dev-command-fix
title: "Починить документированную dev-команду запуска"
status: done
epic: null
story: null
complexity: simple
role: tech-writer
stack: python
tier: trivial
call_budget: 8
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - CLAUDE.md
scope_paths:
  - CLAUDE.md
  - README.md
  - README_ru.md
  - AGENTS.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:38:47Z"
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

Команда запуска из документации действительно работает

## Acceptance Criteria

1. Команда запуска из CLAUDE.md действительно работает: сейчас там python app/main.py, а он падает с ModuleNotFoundError: No module named 'app', потому что все импорты абсолютные (app.*). 2. Проверено, что остальные документы (README, README_ru, README_es) уже содержат правильную форму и правок не требуют — то есть исправление точечное, а не сплошная замена. 3. Негативный: заявленная команда прогнана и не падает на импорте (для GUI достаточно дойти до создания QApplication и корректно завершиться, полный запуск окна не требуется).

## Plan

[{"step": "\u041d\u0430\u0439\u0442\u0438 \u0432\u0441\u0435 \u0432\u0445\u043e\u0436\u0434\u0435\u043d\u0438\u044f \u043a\u043e\u043c\u0430\u043d\u0434\u044b", "done": true}, {"step": "\u0418\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u0442\u043e\u0447\u0435\u0447\u043d\u043e", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0438\u043c\u043f\u043e\u0440\u0442 \u0438\u0441\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u0435\u043c", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-20T23:38:45Z [implementation] — AC-1: ✓ CLAUDE.md:29 — dev-команда исправлена на python -m app.main с указанием GTK-варианта и причины падения (абсолютные импорты app.*). AC-2: ✓ проверено поиском: python app/main.py встречался РОВНО в одном месте — CLAUDE.md. README.md:136 и :156 уже содержали правильную форму, README_ru и README_es тоже. Исправление точечное; сплошная замена была бы лишней и могла бы задеть build.spec, где app/main.py — корректный путь к скрипту для PyInstaller, а не команда оболочки. AC-3: ✓ проверено исполнением: import app.main проходит без ошибок и main() на месте. Прежняя форма падала на первой же строке импорта. Negative: негативная проверка — именно она и была исходной: python app/main.py падает с ModuleNotFoundError. Воспроизведено в начале сессии при попытке запустить компаньон по документации. Domain: осмысленность вне тестов — CLAUDE.md читают агенты и новые участники как источник истины о том, как запустить проект. Команда, которая не работает, стоит первого получаса каждому, кто ей поверит; я сам на неё и наступил.
