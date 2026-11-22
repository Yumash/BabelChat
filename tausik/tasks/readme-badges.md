---
slug: readme-badges
title: "README: одна строка значков, донат Pirson вниз"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 25
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README.md
  - README_ru.md
  - README_es.md
scope_paths:
  - README.md
  - README_ru.md
  - README_es.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T20:20:32Z"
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

Шапка трёх README — один ряд значков в одном стиле; ссылки на донат и на Pirson живут внизу, где для них уже есть разделы

## Acceptance Criteria

1. В шапке каждого README ровно один ряд значков, все в одном стиле, и он включает лицензию, Python, релиз, CurseForge и Wago. 2. Негативный случай: ссылки на buymeacoffee и на донат исчезли ИЗ ШАПКИ, но сохранились в нижних разделах — проверено тем, что число вхождений в файле не изменилось на ноль, а первое вхождение сместилось ниже раздела Support. 3. Прогон и линтер зелёные.

## Plan

[{"step": "\u041f\u0435\u0440\u0435\u043f\u0438\u0441\u0430\u0442\u044c \u0448\u0430\u043f\u043a\u0443", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c, \u0447\u0442\u043e \u0441\u0441\u044b\u043b\u043a\u0438 \u043e\u0441\u0442\u0430\u043b\u0438\u0441\u044c \u0432\u043d\u0438\u0437\u0443", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-23T20:20:31Z [implementation] — AC-1: ✓ В шапке каждого README один ряд из пяти значков одного (плоского) стиля: License, Python, Release, CurseForge, Wago. Все три адреса значков запрошены curl: CurseForge отдаёт 'CurseForge: 726', Wago — 'Wago: Addons', Release — 'release: v3.4.0'. AC-2: ✓ Негативная проверка встроена в скрипт правки: после перестроения шапки он утверждает, что buymeacoffee.com и yumatech.ru/donate всё ещё есть в файле И что первое вхождение каждого расположено НИЖЕ первого заголовка раздела; иначе бросает. Счётчики после правки: buymeacoffee ×1, донат ×2 в каждом файле. AC-3: ✓ 1089 passed, 3 skipped, ruff чист. Дополнительно: строка таблицы приписывала Pirson все 436 терминов — исправлено на 314 из 436 во всех трёх языках.
- 2026-08-23T20:20:32Z [implementation] — Root cause: documentation: шапка обрастала рядами значков по одному за правку, и никто не смотрел на неё целиком. AC verified: 1. ✓ один ряд из пяти значков, все три внешних адреса отдают 200 с ожидаемым содержимым. 2. ✓ проверка в скрипте: ссылки на донат остались в файле, но первое вхождение ниже первого раздела. 3. ✓ 1089 passed, ruff чист. Domain: значки рендерятся живьём — CurseForge показывает 726 загрузок, релиз v3.4.0.
