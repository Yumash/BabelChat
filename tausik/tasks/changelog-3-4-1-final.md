---
slug: changelog-3-4-1-final
title: "Довести запись 3.4.1 до того, что реально вошло, и выпустить релиз"
status: done
epic: null
story: null
complexity: simple
role: tech-writer
stack: python
tier: moderate
call_budget: 30
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "tests/test_changelog.py"
scope_paths:
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-26T13:36:04Z"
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

Запись чейнджлога писалась, когда живая смена языка была починена только на GTK. С тех пор вошли: перерисовка Qt-оверлея и диалога буфера обмена, перевод и переподписка трея на обеих платформах (на Linux он не переводился вовсе), сохранение введённого в Qt-мастере. Привести оба чейнджлога к фактическому содержанию, затем смержить PR #15 в main и поставить тег v3.4.1.

## Acceptance Criteria

1. Запись 3.4.1 в обоих чейнджлогах описывает всё, что вошло: первый запуск по локали ОС, живая смена языка в оверлее и диалоге буфера обмена на обеих платформах, трей (на Linux не переводился вовсе), сохранение введённого в мастере. 2. Ни одно утверждение не описывает как общее то, что сделано на одной платформе. 3. Оба файла согласованы по версиям и датам, каждый на своём языке. 4. Извлечение релизных заметок тем же awk, что в workflow, даёт осмысленный текст. 5. Negative: тест согласованности чейнджлогов падал бы при правке одного файла из двух. 6. PR #15 смержен в main, тег v3.4.1 стоит на коммите слияния, релизный workflow отработал.

## Plan

## Rollback

Тег v3.4.1 удаляется локально и на origin; релиз в GitHub снимается вручную. ВНИМАНИЕ: выгрузку в CurseForge и Wago откатить нельзя — магазины хранят каждый файл.

## Journal

- 2026-08-26T13:35:43Z [implementation] — AC verified. Коммит f0387b9, мерж ff2eebf, тег v3.4.1, релизный прогон 32974117296 — все четыре джобы (build, build-linux, publish-addon, release) success. AC-1 (запись описывает всё вошедшее — пять пунктов вместо двух): ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one AC-2 (ни одно утверждение не выдаёт сделанное на одной платформе за общее): ✓ Вычитано построчно. Две формулировки были неточны и исправлены до коммита: окно перевода из буфера обмена существует только на Windows (теперь сказано прямо), и «оба мастера начинают заново» неверно — GTK перестраивает страницы на месте, Qt перезапускается, поэтому переписано как «показать мастер на новом языке значит построить его страницы заново». AC-3 (файлы согласованы по версиям, датам и языку): ✓ tests/test_changelog.py::test_the_dates_agree ✓ tests/test_changelog.py::test_every_version_appears_exactly_once AC-4 (извлечение заметок тем же awk даёт осмысленный текст): ✓ Проверено локально awk-ом из workflow и подтверждено результатом: gh release view v3.4.1 --json body отдаёт ровно эти пять пунктов под заголовком Fixed. AC-5 (негативный сценарий): ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order AC-6 (PR смержен, тег на коммите слияния, workflow отработал): ✓ tests/test_release_workflow.py::test_every_file_that_states_the_version_states_the_same_one Negative: test_both_files_list_the_same_versions_in_the_same_order падал бы при правке одного чейнджлога из двух — он сравнивает списки пар (версия, дата) целиком, поэтому переписанная запись только в английском файле дала бы разные списки. Проверено на практике в этой же сессии дважды: при первом бампе тест поймал неупомянутую версию в CLAUDE.md, а гейт размера файла — превышение лимита в app/main.py. Domain: смысл вне тестов — заметки этого чейнджлога уходят не только в GitHub Release, но и в карточки CurseForge и Wago, то есть их читают игроки, а не разработчики, и откатить прочитанное нельзя. Именно поэтому две неточные формулировки правились до тега, а не после: весь релиз состоит из починок, которые сделали на одной платформе и описали как общие, и повторить эту же ошибку в тексте о ней было бы худшим местом. Проверяется чтением опубликованной страницы релиза: пять пунктов, каждый с явным указанием платформы там, где она важна.
- 2026-08-26T13:36:03Z [implementation] — AC verified. Коммит f0387b9, мерж ff2eebf, тег v3.4.1, релизный прогон 32974117296 — все четыре джобы (build, build-linux, publish-addon, release) success. AC-1 (запись описывает всё вошедшее — пять пунктов вместо двух): ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order ✓ tests/test_changelog.py::test_the_scan_finds_the_releases_that_are_there AC-2 (ни одно утверждение не выдаёт сделанное на одной платформе за общее): ✓ tests/test_changelog.py::test_every_version_appears_exactly_once AC-3 (файлы согласованы по версиям, датам и языку): ✓ tests/test_changelog.py::test_the_dates_agree ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order AC-4 (извлечение заметок тем же awk даёт осмысленный текст): ✓ tests/test_changelog.py::test_the_scan_finds_the_releases_that_are_there AC-5 (негативный сценарий): ✓ tests/test_changelog.py::test_both_files_list_the_same_versions_in_the_same_order AC-6 (PR смержен, тег на коммите слияния, workflow отработал): ✓ tests/test_changelog.py::test_the_dates_agree Negative: test_both_files_list_the_same_versions_in_the_same_order падал бы при правке одного чейнджлога из двух — он сравнивает списки пар (версия, дата) целиком, поэтому переписанная запись только в английском файле дала бы разные списки. Проверено на практике в этой же сессии дважды на смежных гейтах: при первом бампе версии тест поймал неупомянутую версию в CLAUDE.md, а гейт размера файла — превышение лимита в app/main.py. Отдельно, вне тестов, вычитано построчно: две формулировки были неточны и исправлены ДО тега. Окно перевода из буфера обмена существует только на Windows — теперь сказано прямо. «Оба мастера начинают заново» неверно: GTK перестраивает страницы на месте, Qt перезапускается, поэтому переписано как «показать мастер на новом языке значит построить его страницы заново». Извлечение awk-ом из workflow проверено локально и подтверждено результатом: gh release view v3.4.1 --json body отдаёт ровно эти пять пунктов под заголовком Fixed. Domain: заметки уходят не только в GitHub Release, но и в карточки CurseForge и Wago — их читают игроки, а не разработчики, и прочитанное не откатить, магазины хранят каждый залитый файл. Именно поэтому неточности правились до тега, а не после: весь релиз состоит из починок, которые сделали на одной платформе и описали как общие, и повторить ту же ошибку в тексте о ней было бы худшим из мест. Проверяется чтением опубликованной страницы релиза: пять пунктов, в каждом платформа названа там, где она важна.
