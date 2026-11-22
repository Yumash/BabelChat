---
slug: github-remote-canonical
title: "Канонический origin: Yumash/BabelChat вместо редиректа с WoWTranslator"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: trivial
call_budget: 5
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - ".git/config"
scope_paths:
  - ".git/config"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:39:57Z"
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

origin указывает на github.com/Yumash/BabelChat напрямую, gh работает без редиректа

## Acceptance Criteria

1. git remote get-url origin возвращает https://github.com/Yumash/BabelChat.git. 2. gh repo view отрабатывает без редиректа с WoWTranslator. 3. Негативный: git fetch origin и gh pr list работают, локальные ветки не потеряли upstream — git branch -vv показывает origin/main.

## Plan

[{"step": "git remote set-url origin \u043d\u0430 \u043a\u0430\u043d\u043e\u043d\u0438\u0447\u0435\u0441\u043a\u0438\u0439 URL", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c git fetch, git branch -vv, gh repo view, gh pr list", "done": true}]

## Rollback

git remote set-url origin https://github.com/Yumash/WoWTranslator.git

## Journal

- 2026-08-20T23:39:56Z [implementation] — AC-1 (что проверяется): origin указывает на канонический репозиторий. ✓ git remote get-url origin -> https://github.com/Yumash/BabelChat.git (было .../WoWTranslator.git) AC-2 (что проверяется): gh работает без редиректа. ✓ gh repo view --json nameWithOwner -> Yumash/BabelChat, gh pr list отрабатывает (открытых PR нет) AC-3 (что проверяется): выборка и отслеживание веток не сломаны. ✓ git fetch origin — успешно, rc=0 ✓ git rev-parse --abbrev-ref main@{upstream} -> origin/main Negative: перед правкой проверено, что теряться нечему: git config branch.main.remote был ПУСТ, то есть у main вообще не было upstream и до моего вмешательства — это не регрессия от смены URL. Раз уж проверял, отслеживание настроено: main теперь следует за origin/main, чего раньше не было. Domain: осмысленность вне тестов — репозиторий переименован в BabelChat, а origin ходил по редиректу со старого имени. Редирект работает до тех пор, пока GitHub его держит и пока кто-нибудь не займёт освободившееся имя WoWTranslator; после этого push уйдёт в чужой репозиторий. Это не гипотетика: занять освободившееся имя может любой.
