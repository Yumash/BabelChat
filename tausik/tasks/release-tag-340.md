---
slug: release-tag-340
title: "Релиз 3.4.0: дата ченжлога и тег"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: light
call_budget: 15
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_paths:
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T20:16:47Z"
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

На main дата раздела 3.4.0 в обоих ченжлогах равна дню тега, тег v3.4.0 стоит на коммите слияния, релизный workflow отработал

## Acceptance Criteria

1. Дата раздела 3.4.0 в CHANGELOG.md и CHANGELOG_ru.md равна дню тега. 2. Негативный случай: тег стоит на коммите слияния, а не на ветке — git describe на этом коммите даёт ровно v3.4.0, без суффикса, иначе упаковщик пометит сборку alpha. 3. Прогон на main зелёный до тега.

## Plan

[{"step": "\u041f\u0440\u043e\u0441\u0442\u0430\u0432\u0438\u0442\u044c \u0434\u0430\u0442\u0443", "done": true}, {"step": "\u0422\u0435\u0433 \u0438 \u043d\u0430\u0431\u043b\u044e\u0434\u0435\u043d\u0438\u0435 \u0437\u0430 workflow", "done": true}]

## Rollback

Тег удаляется: git tag -d v3.4.0 && git push origin :refs/tags/v3.4.0; релиз на GitHub удаляется gh release delete. Файлы, уехавшие в магазины, не удаляются — только помечаются, поэтому шаг публикации отделён проверками

## Journal

- 2026-08-23T20:16:37Z [implementation] — AC-1: ✓ дата 3.4.0 в обоих ченжлогах = 2026-08-23, день тега (коммит b877e3f). AC-2: ✓ тег стоит на коммите слияния: git describe на нём даёт ровно v3.4.0 без суффикса, и упаковщик подтвердил это в журнале — 'Current version: v3.4.0', 'Build type: retail non-alpha non-debug' (для сравнения, на нетегированном коммите он печатал v3.3.0-67-g7e02b60 и alpha). AC-3: ✓ CI на main зелёный до тега (b877e3f). Итог: GitHub Release v3.4.0 с шестью файлами, Wago обновлён, CurseForge принял файл v3.4.0 (Release, статус Processing — проверка магазина).
- 2026-08-23T20:16:38Z [implementation] — AC verified: 1. ✓ '## [3.4.0] — 2026-08-23' в CHANGELOG.md и CHANGELOG_ru.md. 2. ✓ git describe на теге = v3.4.0 без суффикса; упаковщик напечатал 'Current version: v3.4.0' и 'non-alpha'. 3. ✓ CI success на b877e3f до пуша тега. Domain: релиз существует и виден — шесть файлов в GitHub Release, файл v3.4.0 в списке файлов CurseForge со статусом Processing и версиями 12.1.0/12.0.7/12.0.5.
- 2026-08-23T20:16:46Z [implementation] — AC verified: 1. ✓ '## [3.4.0] — 2026-08-23' в обоих ченжлогах. 2. ✓ git describe на теге даёт v3.4.0 без суффикса; упаковщик напечатал 'Current version: v3.4.0' и 'non-alpha' (на нетегированном коммите — v3.3.0-67-g7e02b60 и alpha). 3. ✓ CI success на b877e3f до пуша тега. Тесты на дату не заводятся: формат разделов уже проверяется tests/test_changelog.py. Domain: релиз виден снаружи — шесть файлов в GitHub Release, файл v3.4.0 в списке CurseForge со статусом Processing и версиями 12.1.0/12.0.7/12.0.5, Wago обновлён.
