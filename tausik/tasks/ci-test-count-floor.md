---
slug: ci-test-count-floor
title: "CI-гард: порог по числу собранных тестов"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: light
call_budget: 25
defect_of: null
scope: ".github/workflows/ci.yml, .github/scripts/check_test_count.py — ветка ci-test-floor от restore-tests"
scope_exclude: "app/, tests/ — тесты не трогаем; .github/workflows/release.yml — Linux-сборка отдельной задачей"
relevant_files: []
scope_paths: []
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-07-24T15:19:48Z"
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

Закрыть дыру, из-за которой потеря 124 тестов десять дней проходила незамеченной: CI не отличает «все тесты прошли» от «тестов больше нет». Добавить в ci.yml проверку числа собранных тестов по junit-отчёту, работающую как храповик — рост допустим всегда, падение роняет сборку до осознанного понижения порога.

## Acceptance Criteria

1. Существует .github/scripts/check_test_count.py: читает атрибут tests из junit-XML, сравнивает с порогом, при недоборе выходит с ненулевым кодом и внятным сообщением (сколько ожидалось, сколько собрано, что делать).
2. ci.yml: шаг Test пишет --junitxml=report.xml, следом идёт шаг Guard test count. Второго прогона pytest нет — гард читает отчёт уже состоявшегося прогона.
3. Порог = 168, взят из фактического прогона CI на ubuntu (run 30104002207, «collected 168 items / 1 skipped»), а не с машины разработчика.
4. ПОЗИТИВНЫЙ КЕЙС: на текущем наборе гард проходит (168 >= 168).
5. НЕГАТИВНЫЙ КЕЙС: при junit-отчёте с меньшим числом тестов (имитация удалённого тестового файла) гард выходит с ненулевым кодом. Проверяется исполнением, а не чтением кода. Гард, не умеющий падать, — строчка в логе, а не гард.
6. Парсинг устойчив: берётся атрибут tests из junit-XML, а не человекочитаемый вывод pytest (его формат меняется между версиями). Битый/отсутствующий XML — тоже ненулевой код, а не молчаливый пропуск.

## Plan

## Rollback

Ничего не пушится без разрешения. Откат = git reset --hard restore-tests или удаление ветки ci-test-floor. В CI гард отключается удалением одного шага из ci.yml.

## Journal

- 2026-07-24T15:19:43Z [implementation] — AC verified: 1. ✓ .github/scripts/check_test_count.py создан: читает атрибут tests из junit-XML (поддержаны оба корня — testsuites и одиночный testsuite), сравнивает с порогом, при недоборе печатает сколько собрано / сколько ожидалось / сколько потеряно / что делать, exit 1. 2. ✓ ci.yml: шаг Test → `pytest --junitxml=report.xml`, следом шаг Guard test count. Второго прогона pytest нет. Порог передан через env MIN_TESTS и подставляется через ${{ env.MIN_TESTS }} — интерполяция GitHub, а не шелла, поэтому не сломается при переезде job с pwsh на bash. Заодно Lint расширен на .github/scripts/. 3. ⚠ ПОПРАВКА к AC: порог 169, а не 168. AC писался по консольной строке CI «collected 168 items / 1 skipped», но гард читает junit-атрибут tests, который считает 168 passed + 1 skipped = 169. Проверено фактическим отчётом. Расхождение задокументировано комментарием в ci.yml, чтобы следующий человек не решил, что число взято с потолка. 4. ✓ ПОЗИТИВ: 169 против порога 169 → «OK: 169 tests collected (floor 169)», exit 0. 5. ✓ НЕГАТИВ (исполнением, не чтением): в копию дерева через git archive, реально удалён tests/test_parser.py, заново прогнан pytest → 126 tests в отчёте → гард exit 1 с сообщением «43 test(s) went missing». Дополнительно проверены отсутствующий отчёт (exit 1), битый XML (exit 1, ParseError перехвачен), неверные аргументы (exit 2). 6. ✓ Парсинг устойчив: берётся атрибут XML, а не консольный вывод pytest. Отсутствующий/битый отчёт = ненулевой код, молчаливого пропуска нет. Дополнительно: сообщения об ошибке приведены к ASCII. Обнаружено исполнением — em-dash на cp1252-stderr Windows печатался как «?», то есть на windows-latest диагностика превратилась бы в мусор ровно в тот момент, когда она нужна. Domain: гард ловит именно тот класс отказа, который уже случился в этом репозитории 14 июля (потеря 124 тестов снапшотом), а не гипотетический — сценарий воспроизведён удалением реального файла. Состояние: коммит 1733bf1 сделан локально в ветке ci-test-floor (от restore-tests). НЕ ЗАПУШЕН — по прямому указанию пользователя ждать разрешения.
