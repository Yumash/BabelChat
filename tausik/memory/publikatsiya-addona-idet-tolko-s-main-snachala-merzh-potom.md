---
slug: publikatsiya-addona-idet-tolko-s-main-snachala-merzh-potom
title: "Публикация аддона идёт только с main: сначала мерж, потом тег"
type: convention
tags:
  - addon
  - ci
  - release
task: null
edges: []
---

.github/workflows/release.yml срабатывает на тег v*. Джоба publish-addon перед выгрузкой в CurseForge и Wago проверяет ancestry: git merge-base --is-ancestor <checked-out sha> origin/main, и падает с 'Addons are published from main only — merge first, then tag the merge'. Поэтому тег на ветке PR (даже на форке с зелёным CI) не выпустит аддон. Порядок один: смержить PR в main, затем поставить тег на коммит слияния. Тег без -beta/-rc/-alpha означает боевой выпуск в оба магазина, а они хранят каждый залитый файл навсегда — откатить нельзя. Релизные заметки берутся awk-ом из первой секции CHANGELOG.md и уходят и в GitHub Release, и в магазины.
