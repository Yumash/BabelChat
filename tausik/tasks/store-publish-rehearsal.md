---
slug: store-publish-rehearsal
title: "Репетиция публикации в магазины без загрузки"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 20
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "docs/publishing.md"
scope_paths:
  - ".release/*"
  - RELEASE_NOTES.md
  - "docs/publishing.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T19:20:49Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 1
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Джоба publish-addon, которая ни разу не запускалась, прогнана локально в контейнере в режиме -d: упаковщик читает .pkgmeta и TOC, собирает архив, и видно, что именно уехало бы в магазины

## Acceptance Criteria

1. Упаковщик BigWigsMods отрабатывает с -d -c -o на том же дереве, что стажирует CI, и завершается успешно. 2. Негативный случай: в собранном архиве нет ни config.json, ни файлов приложения — проверено перечислением содержимого, а не доверием к чёрному списку. 3. Записка релиза, которую увидят магазины, — это раздел 3.4.0, а не весь ченжлог.

## Plan

[{"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c \u0443\u043f\u0430\u043a\u043e\u0432\u0449\u0438\u043a \u0432 \u043a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440\u0435 \u0441 -d", "done": true}, {"step": "\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u043e\u0434\u0435\u0440\u0436\u0438\u043c\u043e\u0435 \u0430\u0440\u0445\u0438\u0432\u0430 \u0438 \u0437\u0430\u043f\u0438\u0441\u043a\u0443", "done": true}]

## Rollback

Удалить .release/ и RELEASE_NOTES.md — оба в .gitignore, в репозиторий не попадают

## Journal

- 2026-08-23T19:20:39Z [implementation] — AC-1: ✓ Упаковщик BigWigsMods (release.sh, 3351 строк, взят с master) отработал в ubuntu:24.04 с теми же аргументами, что в CI (-d -c -o -r .release), на дереве, стажированном тем же способом: прочитал .pkgmeta и TOC, определил CurseForge ID 1491616, Wago ID 96d2BEGO, версии игры 12.1.0/12.0.7/12.0.5/12.0.1, собрал архив. AC-2: ✓ Негативная проверка перечислением: в архиве 57 файлов, единственный корневой каталог BabelChat, ни config.json, ни .gc, ни .env, ни файлов app/, ни .exe. AC-3: ✓ Записка релиза — 58 строк, начинается с '### Added' раздела 3.4.0, а не с заголовка всего ченжлога; упаковщик подтвердил 'Using manual changelog RELEASE_NOTES.md'. Наблюдение: без тега упаковщик метит сборку как alpha и версией v3.3.0-67-g7e02b60 — тип выпуска в магазине определяется наличием тега на коммите, поэтому тег обязателен, иначе в CurseForge уедет alpha.
- 2026-08-23T19:20:49Z [implementation] — Root cause: other: джоба publish-addon написана на этой ветке и ни разу не исполнялась, а её отказ — это не красная сборка, а несмываемый файл в двух магазинах. AC verified: 1. ✓ упаковщик отработал в контейнере, прочитал .pkgmeta, TOC, оба ID магазинов и версии игры. 2. ✓ перечисление архива: 57 файлов, только каталог BabelChat, запрещённого нет. 3. ✓ записка — раздел 3.4.0 (58 строк), упаковщик подтвердил использование manual changelog. Domain: то, что уехало бы в CurseForge и Wago, перечислено пофайлово, а не выведено из чёрного списка.
