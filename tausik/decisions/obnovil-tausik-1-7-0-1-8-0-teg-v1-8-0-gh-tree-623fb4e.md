---
slug: obnovil-tausik-1-7-0-1-8-0-teg-v1-8-0-gh-tree-623fb4e
task: null
date: "2026-08-20"
edges: []
---

## Decision

Обновил Tausik 1.7.0 → 1.8.0 (тег v1.8.0-gh, tree 623fb4e).

## Rationale

Шесть breaking changes 1.8, но по проекту прошли безвредно: changes 1/4 авто; change 2 (store→~/.tausik-knowledge) уже на новом месте, усыновлять нечего; change 3 (config tier only-tighten) — наш config гейты не отключает, doctor: 'no project-scope key weakens enforcement'; change 6 (TAUSIK_HOME validated) — переменная не задана, дефолт не тронут. Change 5 (verify без --relevant-files ничего не сертифицирует) меняет рабочий процесс: закрытие задач на verify-green теперь требует 'tausik verify --task X --relevant-files ...'. Миграция БД: 512→1004 KB, данные целы (36 задач/10 решений/15 памяти совпали). Родительский репо чист — .claude/.tausik/.tausik-lib вне отслеживания, коммитить нечего. Побочно: ~/.tausik/ содержит случайный проект (tausik.db+config.json), созданный запуском из домашней папки — маскируется под проект (change 2), но это вне репозитория и не трогалось.
