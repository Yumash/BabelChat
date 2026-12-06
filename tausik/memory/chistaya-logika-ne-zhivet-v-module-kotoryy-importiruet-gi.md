---
slug: chistaya-logika-ne-zhivet-v-module-kotoryy-importiruet-gi
title: "Чистая логика не живёт в модуле, который импортирует gi или PyQt"
type: convention
tags:
  - architecture
  - ci
  - gtk
  - testing
task: null
edges: []
---

app/main_gtk.py и app/overlay_gtk.py тянут gi на уровне модуля, поэтому на CI (Windows) не импортируются вовсе — всё, что туда положено, непокрываемо тестами по построению. Так в PR #15 приехали 173 строки без единого теста: угадывание языка по локали было чистой функцией, но лежало в main_gtk. Перенос в app/i18n.py дал 25 тестов и заодно убрал четвёртую копию списка поддерживаемых языков (UI_LANGUAGES уже там). Проверять правило можно так же, как test_i18n_completeness: читать исходник входа через ast и утверждать, какие функции он зовёт.
