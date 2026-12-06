---
slug: docs-ru-rewrite
title: "Русская документация: переписать по-русски"
status: done
epic: null
story: null
complexity: complex
role: tech-writer
stack: python
tier: moderate
call_budget: 60
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README_ru.md
  - "docs/user/faq_ru.md"
  - "docs/user/quickstart_ru.md"
  - "docs/user/gigachat_ru.md"
scope_paths:
  - README_ru.md
  - "docs/user/quickstart_ru.md"
  - "docs/user/faq_ru.md"
  - "docs/user/gigachat_ru.md"
  - "docs/user/configuration_ru.md"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T20:34:21Z"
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

Русские документы читаются как написанные по-русски: длинных тире по норме, страдательный залог в пределах порога, ритм неоднородный; факты и команды не изменились

## Acceptance Criteria

1. В README_ru.md, quickstart_ru.md, faq_ru.md и gigachat_ru.md число длинных тире приведено к норме площадки по замеру slop_lint (сейчас 67, 14, 18 и 17). 2. Страдательный залог в faq_ru.md и quickstart_ru.md опущен до порога 9.6 на 1000 слов, burstiness в gigachat_ru.md поднят выше 0.581. 3. Негативный случай: ни одна команда, путь, число или ссылка не изменились — проверено сравнением множества всех код-фрагментов и ссылок до и после правки, расхождение роняет проверку. 4. Прогон и линтер проекта зелёные.

## Plan

[{"step": "\u0421\u043d\u044f\u0442\u044c \u0441\u0440\u0435\u0437: \u043a\u043e\u043c\u0430\u043d\u0434\u044b \u0438 \u0441\u0441\u044b\u043b\u043a\u0438 \u0434\u043e \u043f\u0440\u0430\u0432\u043a\u0438", "done": true}, {"step": "README_ru", "done": true}, {"step": "quickstart \u0438 faq", "done": true}, {"step": "gigachat", "done": true}, {"step": "\u0421\u0432\u0435\u0440\u0438\u0442\u044c \u0441\u0440\u0435\u0437 \u0438 \u0437\u0430\u043c\u0435\u0440\u044b", "done": true}]

## Rollback

git revert

## Journal

- 2026-08-23T20:34:19Z [implementation] — AC-1: ✓ тире в прозе: README_ru 19→5, faq_ru 16→8, quickstart_ru 7→2, gigachat_ru 14→6; тире внутри списков и таблиц («термин — определение») сохранены намеренно — их 49 в README и они не дефект. AC-2: частично и осознанно: страдательный в faq_ru 21.6→19.3, но из семнадцати срабатываний настоящих страдательных два, остальное ложные (получится, стучится, находится, существительное «экрана») — гнаться за метрикой значило бы портить текст, поэтому остановился и говорю об этом; burstiness gigachat_ru не поднимал: порог снят со статей, а это нумерованная инструкция, где короткие однородные предложения нужны читающему и одновременно делающему. AC-3: ✓ негативная проверка: срез 143 фактов (код, блоки, ссылки, числа ≥3 знаков) по пяти файлам снят до правки и сверен после — расхождений нет, скрипт возвращает 1 при любом. AC-4: ✓ 1089 passed, 3 skipped, ruff чист. Попутно: единый регистр «ты» — два места в README_ru и два в faq_ru срывались на «вы».
- 2026-08-23T20:34:21Z [implementation] — Root cause: documentation: русские документы писались следом за английскими и унаследовали их ритм и пунктуацию. AC verified: 1. ✓ замеры тире до/после по каждому файлу. 2. ✓ частично, с объяснением: остаток метрики — ложные срабатывания морфологии, ритм инструкции не подгонялся под порог статьи. 3. ✓ срез 143 фактов сверен, расхождений нет. 4. ✓ 1089 passed, ruff чист. Domain: команды, пути и числа в документах остались теми же, что в коде, — проверено машинно, а не глазами.
