---
slug: konstruirovanie-chatoverlay-pod-pytest-ubivaet-interpretator
title: "Конструирование ChatOverlay под pytest убивает интерпретатор"
type: gotcha
tags:
  - overlay
  - pytest
  - qt
  - testing
task: null
edges: []
---

Qt-оверлей строится нормально в обычном python (даже с QT_QPA_PLATFORM=offscreen), но под pytest процесс умирает молча: ни трассировки, ни падения теста — прогон просто обрывается после 'collected N items', exit code 0. Воспроизводится на изолированном файле с одним тестом и с -s. Поэтому ни один тест в наборе не инстанцирует ChatOverlay: test_memory_reader_diagnosis читает только классовый атрибут _WOW_STATES. Практика: поведение оверлея проверять отдельным скриптом (QT_QPA_PLATFORM=offscreen PYTHONIOENCODING=utf-8 python - <<EOF), а тестами держать инварианты по исходнику через ast/regex — например, что каждый ключ tr() из overlay_chrome.py встречается в теле ChatOverlay.apply_language. PYTHONIOENCODING обязателен: без него кириллица в print падает на cp1252.
