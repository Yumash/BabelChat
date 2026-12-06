---
slug: vopros-est-li-sohranennyy-konfig-zadaetsya-config-py-a-ne
title: "Вопрос «есть ли сохранённый конфиг» задаётся config.py, а не файловой системе"
type: convention
tags:
  - config
  - i18n
  - startup
task: null
edges: []
---

AppConfig.load читает config.json, затем config.json.bak, а при непарсящемся файле возвращает дефолты. Поэтому os.path.exists(CONFIG_FILE) врёт в обе стороны: файла нет, а сохранённые настройки есть (жив только бэкап); файл есть, а прочитано ничего не было (битый JSON). Цена ошибки не косметическая — на этом ui_language, восстановленный из бэкапа, объявлялся первым запуском и затирался угаданным по локали. Спрашивать app/config.py::saved_config_exists, который ходит по тому же списку кандидатов (_config_candidates), что и load, и парсит, а не статит. Мигрировать при этом нельзя: миграции пишут свои бэкапы, а вопрос не должен ничего менять на диске. В tests/test_ui_language_guess.py есть ast-страж, запрещающий обоим входам вернуться к os.path.exists.
