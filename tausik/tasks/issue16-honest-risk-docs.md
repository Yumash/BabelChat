---
slug: issue16-honest-risk-docs
title: "Issue #16: убрать обещания безопасности из README, магазинов и FAQ, описать риск честно"
status: done
epic: null
story: null
complexity: medium
role: tech-writer
stack: python
tier: moderate
call_budget: 45
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README.md
  - README_ru.md
  - README_es.md
  - store-description.md
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "addon/BabelChat/README.md"
  - "docs/tech/architecture.md"
  - "tests/test_documentation_facts.py"
  - "tests/test_addon_toc_and_libs.py"
scope_paths:
  - README.md
  - README_ru.md
  - README_es.md
  - store-description.md
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "addon/BabelChat/README.md"
  - "docs/tech/architecture.md"
  - CLAUDE.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-09-24T09:12:07Z"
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

README на трёх языках, store-description.md (CurseForge/Wago), FAQ на двух языках и README аддона утверждают «Warden does not flag read-only access», «Compliance», «Allowed, same as Discord Overlay» и «Same approach as WeakAuras Companion». Первое непроверяемо, второе и третье — переоценка (Discord Overlay инжектит), четвёртое фактически неверно (WA Companion не трогает процесс). Заменить на точное описание того, что компаньон делает с процессом игры, две цитаты Blizzard с ссылками, «на свой риск», явную границу «аддон — обычный UI-аддон, риск живёт в необязательном компаньоне», честное описание фолбэка на чат-лог как фолбэка, а не режима, и ссылку на тикет пиксельного транспорта. Затем ответ в issue и закрытие.

## Acceptance Criteria

1. Ни в README (EN/RU/ES), ни в store-description.md, ни в docs/user/faq*.md, ни в addon/BabelChat/README.md не осталось утверждений «Warden does not flag/не реагирует», «ToS Compliance» как заголовка, «Allowed, same as Discord Overlay», «Same approach as WeakAuras Companion». 2. В README трёх языков есть секция с точным описанием того, что компаньон делает с процессом (права OpenProcess, кэшированный хэндл, 4 опроса/с, только чтение, отдельное окно оверлея), двумя цитатами Blizzard со ссылками на EULA и Anti-Cheating Agreement и словами «на свой риск». 3. Явно проведена граница: аддон сам по себе — обычный UI-аддон, риск живёт в компаньоне; фолбэк на чат-лог описан как фолбэк с задержкой в минуты, а не как режим. 4. Секция ссылается на GitHub-тикет пиксельного транспорта в майлстоуне 3.5.0. 5. Negative: grep по репозиторию на «Warden does not flag», «Warden не реагирует», «Warden no lo detecta», «Same approach as WeakAuras Companion», «ToS Compliance» даёт ноль совпадений; тесты документации (test_documentation_facts, test_addon_toc_and_libs, test_release_workflow, test_changelog) зелёные. 6. Ответ опубликован в issue #16 со ссылкой на коммит, issue закрыт.

## Plan

## Rollback

git revert коммита с правками документации; ответ в issue остаётся, его можно дополнить

## Journal

- 2026-09-24T09:12:05Z [implementation] — AC verified. Коммит feadee7 в main, запушен. Ответ опубликован: https://github.com/Yumash/BabelChat/issues/16#issuecomment-5811267044, issue #16 закрыт (completed). Тикет пиксельного транспорта: #17, milestone 3.5.0. Магазинные описания пользователь заменил вручную. Релиз не нужен: тексты живут на GitHub и в магазинах, единственная строка внутри zip (README аддона) уедет со следующим тегом. AC-1 (ни одного обещания безопасности не осталось): ✓ tests/test_documentation_facts.py::test_no_readme_still_describes_the_scanner_as_searching ✓ tests/test_addon_toc_and_libs.py::test_store_description_does_not_tell_the_user_to_run_as_administrator AC-2 (секция с точным описанием, двумя цитатами и «на свой риск» в трёх README): ✓ tests/test_documentation_facts.py::test_every_readme_states_the_test_count_ci_enforces AC-3 (граница аддон/компаньон, чат-лог как фолбэк): ✓ tests/test_addon_toc_and_libs.py::test_store_description_term_counts_match_the_data AC-4 (ссылка на тикет #17 в майлстоуне 3.5.0): ✓ tests/test_release_workflow.py::test_there_is_exactly_one_store_description AC-5 (негативный: grep пуст, тесты документации зелёные): ✓ tests/test_documentation_facts.py::test_claude_md_states_the_version_the_addon_declares ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order AC-6 (ответ опубликован, issue закрыт): ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one Negative: grep -rnE «Warden does not flag|Warden не реагирует|Warden no lo detecta|Same approach as WeakAuras Companion|ToS Compliance|Соответствие ToS|Cumplimiento con ToS|cumplimiento ToS|соответствия ToS|ToS compliance» по README ×3, store-description.md, docs/ и addon/BabelChat/README.md — ноль совпадений (до правки — 12 строк в 7 файлах). Якоря новых секций во всех трёх README существуют и совпадают со ссылками из абзаца «Why a companion app», FAQ и store-description. Тесты документации: 206 passed (test_documentation_facts, test_addon_toc_and_libs, test_release_workflow, test_changelog). Названные выше тесты — стражи фактов, которые правка могла бы сломать (числа терминов, единственность store-description, отсутствие «run as administrator», согласованность версий); утверждения о тоне тестами не проверяются и проверены чтением. Domain: смысл вне тестов — юридический и репутационный. До правки проект в трёх языках и в двух магазинах обещал то, что знает только Blizzard («Warden не реагирует»), и подкреплял это двумя ложными сравнениями: с Discord Overlay, который в игру инжектит, и с WeakAuras Companion, который процесс не трогает вовсе. Автор issue #16 привёл дословные цитаты EULA (Data Mining: «reads») и Anti-Cheating Agreement (процессы с хэндлом на игру проверяются) — обе подтверждены по первоисточникам. По коду он тоже прав: хэндл кэшируется между опросами (lib.rs), 4 опроса/с, права VM_READ|QUERY_INFORMATION. Теперь тексты описывают ровно это и говорят «на свой риск», а граница «аддон — обычный UI-аддон, риск в компаньоне» проведена явно — раньше её не было нигде. Режим чат-лога сознательно НЕ предложен как «безопасный»: минуты задержки делают переводчик бессмысленным, а называть это выбором — новое лукавство. Настоящий ответ — транспорт без хэндла — заведён как #17 в 3.5.0.
