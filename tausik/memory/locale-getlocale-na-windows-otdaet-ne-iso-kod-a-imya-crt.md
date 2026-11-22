---
slug: locale-getlocale-na-windows-otdaet-ne-iso-kod-a-imya-crt
title: "locale.getlocale() на Windows отдаёт не ISO-код, а имя CRT-локали"
type: gotcha
tags:
  - i18n
  - locale
  - testing
  - windows
task: null
edges: []
---

Замерено на Windows 11: locale.getlocale() -> ('Russian_Russia','1252'), getdefaultlocale() -> ('ru_RU','cp1252') (но он deprecated и удаляется), ctypes.windll.kernel32.GetUserDefaultUILanguage() -> 1049, а locale.windows_locale[1049] -> 'ru_RU'. locale.normalize() имена вида 'Russian_Russia' НЕ разбирает. Любой разбор локали по шаблону xx_YY на Windows молча даёт мимо и уходит в дефолт. Правильный вопрос — GetUserDefaultUILanguage через locale.windows_locale: он к тому же про язык ИНТЕРФЕЙСА, а не про локаль форматов (в Windows это разные настройки). См. app/i18n.py::_windows_ui_language. Ловушка усугубляется тем, что тест с моком POSIX-формы ('es_ES','UTF-8') остаётся зелёным при полностью нерабочем поведении.
