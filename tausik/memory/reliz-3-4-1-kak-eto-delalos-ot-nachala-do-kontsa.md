---
slug: reliz-3-4-1-kak-eto-delalos-ot-nachala-do-kontsa
title: "Релиз 3.4.1: как это делалось от начала до конца"
type: convention
tags:
  - ci
  - release
task: null
edges: []
---

Порядок, отработанный на практике: ветка форка с зелёным CI -> gh pr merge --merge -> дождаться CI на коммите слияния -> git tag -a v3.4.1 <merge sha> -F файл_с_сообщением -> tausik push-ok -> git push origin v3.4.1. Тег запускает release.yml: build (Windows exe), build-linux (AppImage/deb/rpm), release (GitHub Release, заметки awk-ом из первой секции CHANGELOG.md), publish-addon (CurseForge и Wago, только если тег не -beta/-rc/-alpha И коммит является предком origin/main). Прогон ~9 минут, все четыре джобы зелёные. Проверять после: gh release view v<версия> --json assets — должно быть шесть файлов (zip, addon zip, AppImage, deb, rpm, checksums).
