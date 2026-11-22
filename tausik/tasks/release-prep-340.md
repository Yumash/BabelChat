---
slug: release-prep-340
title: "Подготовка к релизу 3.4.0: описание PR и сверка чек-листа"
status: done
epic: null
story: null
complexity: simple
role: developer
stack: python
tier: light
call_budget: 20
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - store-description.md
  - "docs/publishing.md"
  - "tests/test_documentation_facts.py"
scope_paths:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "docs/publishing.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - store-description.md
  - "tests/test_documentation_facts.py"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T19:11:47Z"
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

Описание PR #13 соответствует финальному состоянию ветки, чек-лист публикации пройден, дата релиза в обоих ченжлогах верна

## Acceptance Criteria

1. В описании PR названы транспорт через якорь, ограничение M+ и число тестов, совпадающее с прогоном. 2. Негативный случай: в описании не осталось устаревших чисел (798 тестов) — проверено поиском по тексту после правки. 3. Пункты docs/publishing.md «Before a release» пройдены и результат каждого записан.

## Plan

[{"step": "\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u043e\u043f\u0438\u0441\u0430\u043d\u0438\u0435 PR", "done": true}, {"step": "\u041f\u0440\u043e\u0439\u0442\u0438 \u0447\u0435\u043a-\u043b\u0438\u0441\u0442 \u043f\u0443\u0431\u043b\u0438\u043a\u0430\u0446\u0438\u0438", "done": true}]

## Rollback

Описание PR редактируется обратно через gh pr edit; правки ченжлогов откатываются git revert

## Journal

- 2026-08-23T19:11:35Z [implementation] — AC-1: ✓ Описание PR #13 переписано: добавлены разделы «Транспорт от аддона к компаньону» (якорь, пульс, 48% → 0,1% ядра, три тупика) и «Ключ Mythic+», число тестов 168 → 1085 совпадает с прогоном (1088 passed, 3 skipped). AC-2: ✓ негативная проверка в pr_patch.py: assert '798' not in body — устаревшее число не пережило правку; gh pr view подтверждает наличие 1085/Транспорт/Mythic. AC-3: ✓ чек-лист docs/publishing.md пройден: (1) версии 3.4.0 в TOC и about_dialog совпадают, тест зелёный; (2) test_the_interface_version_matches_the_client_that_is_installed PASSED — не пропущен: .build.info установленного клиента даёт 12.1.0, первым в TOC стоит 120100; (3) разделы 3.4.0 есть в обоих ченжлогах, в чек-лист добавлен пункт про дату по дню тега; (4) store-description перечитан — числа терминов сверяются тестами, добавлено про закрытый чат в ключе. Попутно: оба FAQ описывали старый механизм («сканирует память в поисках буфера») — исправлено, закреплено тестом.
- 2026-08-23T19:11:47Z [implementation] — Root cause: documentation: пользовательские документы описывали механизм, который релиз заменил, и молчали об ограничении игры, которое пользователь примет за поломку. AC verified: 1. ✓ Описание PR содержит разделы про транспорт и ключ M+, число тестов 1085 совпадает с прогоном. 2. ✓ tests/test_documentation_facts.py::test_no_faq_still_says_the_reader_searches_memory — устаревшая формулировка больше не проходит; assert '798' not in body при правке PR. 3. ✓ tests/test_addon_toc_and_libs.py::test_the_interface_version_matches_the_client_that_is_installed PASSED против .build.info (12.1.0 против 120100). Domain: игрок в ключе M+ читает в FAQ и на странице магазина, почему чат молчит, на своём языке — проверено параметризованным тестом по четырём парам документ/фраза.
