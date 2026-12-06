---
slug: merge-github-restore-tests
title: "Слить origin/main и вернуть 124 потерянных теста"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 40
defect_of: null
scope: "Ветка restore-tests от origin/main: tests/ (восстановление 6 файлов + conftest + __init__, правка фикстуры канала). Доставка — через PR в GitHub, а не прямой коммит в main."
scope_exclude: "app/ — код контрибьютора не правим; .github/workflows/ — CI-гард и Linux-сборка отдельными задачами; .tausik-lib/, .claude/"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-24T15:09:53Z"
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

Подтянуть Linux-порт контрибьютора из GitHub в локальный main и восстановить 6 тестовых файлов, молча удалённых коммитом d9f8f9f («Ash local state from zip») и незамеченных на мерже f179861, вернув покрытие ядра пайплайна перевода.

## Acceptance Criteria

1. Локальный main содержит все 29 коммитов origin/main (Linux-порт: overlay_gtk, settings_gtk, setup_wizard_gtk, main_gtk, tray_sni, x11_window, overlay_theme, memory_reader_linux, build-linux.*).
2. Восстановлены tests/test_parser.py, test_pipeline.py, test_cache.py, test_glossary.py, test_phrasebook.py, test_dedup.py + tests/conftest.py + tests/__init__.py.
3. `pytest` — 163 passed (0 failed). Фикстура test_unknown_channel_returns_none приведена к новому набору каналов: [Trade] теперь валидный канал, для проверки «неизвестный канал → None» нужен канал, отсутствующий в _CHANNEL_MAP.
4. `ruff check app/ tests/` — All checks passed.
5. НЕГАТИВНЫЙ КЕЙС: test_unknown_channel_returns_none обязан по-прежнему ловить регрессию — при подстановке в него имени канала, ОТСУТСТВУЮЩЕГО в _CHANNEL_MAP, parse_line возвращает None; если временно добавить этот канал в карту, тест обязан упасть. Тест не должен превратиться в assert, который проходит всегда.
6. Файлы app/reply_widget.py и app/lang_selector.py НЕ восстанавливаются — подтверждено, что это мёртвый код (ни одного импорта в HEAD), фича живёт в overlay.py (ReplyTranslateWorker/set_translator), build.spec контрибьютором поправлен корректно.

## Plan

## Rollback

Ничего не льётся в main напрямую: работа идёт в ветке restore-tests от origin/main, откат = закрыть PR и удалить ветку (git push origin --delete restore-tests). Локальный main остаётся на 8b350d4 до мержа PR; бэкап-ветка backup/pre-merge-8b350d4 создаётся перед началом.

## Journal

- 2026-07-24T15:08:51Z [implementation] — AC verified: 1. ✓ Ветка restore-tests создана от origin/main (все 29 коммитов Linux-порта: overlay_gtk, settings_gtk, setup_wizard_gtk, main_gtk, tray_sni, x11_window, overlay_theme, memory_reader_linux, build-linux.*). Локальный main намеренно оставлен на 8b350d4 — доставка через PR #7, а не прямой мерж. 2. ✓ Восстановлены tests/test_parser.py, test_pipeline.py, test_cache.py, test_glossary.py, test_phrasebook.py, test_dedup.py, conftest.py, __init__.py — 8 файлов, +1007 строк, коммит 822b972. 3. ✓ pytest → 168 passed, 1 skipped (skip = test_tray_sni, нет dbus-daemon на Windows). 0 failed. Фикстура test_unknown_channel_returns_none переведена с [Trade] (стал валидным каналом) на [Bloodlust], отсутствующий в _CHANNEL_MAP. 4. ✓ ruff check app/ tests/ → All checks passed. Побочную правку ruff format в двух чужих файлах (test_tray_sni.py, test_text_utils.py) откатил через git restore --source=origin/main — чужие файлы в PR о восстановлении не форматируем. 5. ✓ НЕГАТИВНЫЙ КЕЙС: тест защищён строкой `assert "Bloodlust" not in _CHANNEL_MAP`. Проверено исполнением: baseline проходит; после `p._CHANNEL_MAP['Bloodlust'] = Channel.TRADE` тот же тест падает с AssertionError. Вырождение в always-pass невозможно — добавление канала в карту роняет тест. 6. ✓ app/reply_widget.py и app/lang_selector.py НЕ восстановлены. Подтверждено: git grep по HEAD не находит импортов ни того, ни другого; фича исходящего перевода живёт в overlay.py (ReplyTranslateWorker, set_translator, строки 225/374/964); build.spec контрибьютором поправлен — hiddenimports обоих модулей удалены. Удаление корректное. Дополнительно: добавлен TestParsePublicChannels (5 параметризованных кейсов) на Trade/General/Services/LookingForGroup/LFG — каналы приехали с Linux-портом без единого теста. Domain: восстановленные тесты проверяют реальный тракт перевода на настоящих строках чат-лога WoW (EN+RU клиенты, шёпот, гиперссылки, системные сообщения), а не абстракции — покрытие ядра выросло с 2% до 18% по app/.
