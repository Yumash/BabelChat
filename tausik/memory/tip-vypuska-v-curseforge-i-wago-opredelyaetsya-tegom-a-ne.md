---
slug: tip-vypuska-v-curseforge-i-wago-opredelyaetsya-tegom-a-ne
title: "Тип выпуска в CurseForge и Wago определяется тегом, а не workflow"
type: convention
tags:
  - packaging
  - release
task: null
edges: []
---

BigWigsMods/packager берёт версию из git describe. На коммите без тега это v3.3.0-67-g7e02b60 и тип сборки alpha — в магазин уедет альфа, даже если всё остальное верно. Тег v3.4.0 должен стоять НА ТОМ коммите, который собирается: сначала мерж в main, потом тег на коммите слияния. Проверено репетицией в ubuntu:24.04 (release.sh -d -c -o -r .release): упаковщик читает .pkgmeta и TOC, берёт оттуда CurseForge ID и Wago ID, а записку — из RELEASE_NOTES.md, куда workflow кладёт раздел текущей версии из CHANGELOG.md.
