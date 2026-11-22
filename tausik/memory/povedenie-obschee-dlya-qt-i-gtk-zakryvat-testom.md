---
slug: povedenie-obschee-dlya-qt-i-gtk-zakryvat-testom
title: "Поведение, общее для Qt и GTK, закрывать тестом, параметризованным по обоим модулям"
type: pattern
tags:
  - architecture
  - gtk
  - i18n
  - qt
  - testing
task: null
edges: []
---

У BabelChat два фронтенда с независимыми реализациями одного интерфейса, и починка раз за разом делалась на одном. За релиз 3.4.1 это повторилось четырежды: применение сохранённого языка (было на Qt, не было на GTK), живая перерисовка при смене языка (GTK, не Qt), перенос введённого в мастере при смене языка (GTK, не Qt), перевод пунктов трея (Qt, не GTK). Каждую следующую половину находило ревью, а не тесты. Приём: тест, который проходит по обоим модулям сразу — for module in ('overlay.py','overlay_gtk.py') / ('main.py','main_gtk.py') — и утверждает наличие метода или вызова через ast по ИСХОДНИКУ, потому что app.main_gtk и app.overlay_gtk тянут gi и на CI не импортируются, а ChatOverlay под pytest вообще убивает интерпретатор (см. [[Конструирование ChatOverlay под pytest убивает интерпретатор]]). Примеры: tests/test_overlay_language_refresh.py::test_both_overlays_can_relabel_themselves, ::test_both_entry_points_call_it_when_settings_are_saved, tests/test_ui_language_guess.py::test_both_entry_points_ask_the_same_question.
