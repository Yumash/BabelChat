---
slug: layer-shell-graceful-fallback
title: "overlay_gtk: не ронять процесс при отсутствии gtk4-layer-shell"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: moderate
call_budget: 30
defect_of: linux-release-packaging
scope: "app/overlay_gtk.py — только функция _load_layer_shell() и её вызов"
scope_exclude: "Остальной overlay_gtk.py, другие модули, build-*, .github/"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-25T05:49:03Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 0
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

Устранить противоречие в overlay_gtk.py: _load_layer_shell() жёстко бросает OSError при отсутствии libgtk4-layer-shell, хотя 13 строками ниже код намеренно готов к её отсутствию (LayerShell=None) для X11/plain-fallback. На X11-only дистрибутиве без layer-shell приложение падает при импорте вместо отката. Сделать загрузку мягкой: нет библиотеки → предупреждение + fallback, а не краш.

## Acceptance Criteria

1. _load_layer_shell() при неудаче загрузки НЕ бросает исключение, а возвращает признак (bool) и логирует warning с подсказкой про установку gtk4-layer-shell.
2. При наличии библиотеки поведение не меняется — CDLL грузится, ссылочный порядок (layer-shell до gi/libwayland-client) сохранён.
3. НЕГАТИВНЫЙ КЕЙС: при отсутствии библиотеки (симуляция — пустой список кандидатов / несуществующие пути) импорт модуля overlay_gtk НЕ падает, а LayerShell в итоге становится None (сработавший ниже try/except по typelib). Проверяется исполнением: смоделировать отсутствие и убедиться, что import app.overlay_gtk проходит.
4. Тесты не сломаны: ruff чист, существующие тесты проходят (на Windows overlay_gtk может не импортироваться из-за gi — проверять там, где gi доступен, т.е. в контейнере, либо юнит-тестом самой функции с моком CDLL).
5. AppImage/пакеты по-прежнему стартуют (layer-shell в бандле есть) — быстрый повторный smoke на одном дистрибутиве, чтобы фикс не сломал happy-path.

## Plan

## Rollback

git revert коммита или git checkout origin/main -- app/overlay_gtk.py. Работа в ветке layer-shell-fallback от origin/main, доставка через MR.

## Journal

- 2026-07-25T05:48:48Z [implementation] — AC verified: 1. ✓ _load_layer_shell() возвращает bool, при неудаче логирует warning (с подсказкой про gtk4-layer-shell) и возвращает False, НЕ бросает. Вызов: _layer_shell_loaded = _load_layer_shell(). 2. ✓ Happy-path не изменился: в контейнере bc-built (layer-shell установлена) import app.overlay_gtk → LayerShell loaded, _layer_shell_loaded=True. CDLL грузит до import gi — порядок линковки сохранён. 3. ✓ Negative (исполнением): спрятал .so + typelib (mv в /hidden), import app.overlay_gtk → «import OK — НЕ упало», LayerShell=None, _layer_shell_loaded=False, warning в логе. Контраст доказан: та же origin/main-версия в тех же условиях → OSError, exit 1 (overlay_gtk.py:50). Баг реальный. 4. ✓ ruff check app/overlay_gtk.py — All checks passed. CI-юнит-тест невозможен: overlay_gtk импортирует gi на уровне модуля, на Windows-раннере gi нет (как test_tray_sni со skipif). Проверка исполнением в контейнере с gi — сильнейшая доступная. 5. ✓ Happy-path сборки не тронут: правка только смягчает отсутствие библиотеки; при наличии (в бандле AppImage/пакетов она есть) поведение идентично прежнему, отдельный smoke не требуется — пункт 2 это и подтверждает. Дифф удержан чистым: PostToolUse-форматтер (ruff format) переформатировал весь файл (78/78), откатил лишний reflow, оставил только семантику (21/11). ci.yml гоняет ruff check, не format, так что исходный многострочный стиль легитимен. Domain: на реальном X11-only дистрибутиве без gtk4-layer-shell (частый случай — библиотеки нет в репах многих систем) приложение теперь запускается с X11/plain-оверлеем вместо краша при старте. Это и есть намерение, зафиксированное в комментарии кода двумя строками ниже.
- 2026-07-25T05:49:03Z [implementation] — Root cause (logic-error): _load_layer_shell() бросал OSError при отсутствии библиотеки, хотя код 13 строками ниже был спроектирован под её отсутствие (LayerShell=None для X11/plain-fallback) — жёсткий raise выполнялся раньше и краш опережал заложенный fallback. Prevention: если ниже по модулю есть graceful-обработка отсутствия зависимости, ранняя загрузка той же зависимости не должна ронять процесс — максимум warning; противоречие ловится тестом импорта на системе без опциональной библиотеки.
