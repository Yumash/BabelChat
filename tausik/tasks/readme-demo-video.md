---
slug: readme-demo-video
title: "Новое демо в README: полная запись видеоплеером"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 20
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - README.md
  - README_ru.md
  - README_es.md
scope_paths:
  - README.md
  - README_ru.md
  - README_es.md
  - "assets/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-24T13:26:28Z"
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

В трёх README вместо устаревшей гифки от марта стоит полная свежая запись, воспроизводимая плеером GitHub, и лежит кадр для страниц магазинов

## Acceptance Criteria

1. В каждом из трёх README демо вставлено тегом video с controls, и этот тег проходит рендерер GitHub — проверено через API markdown, а не предположением. 2. Негативный случай: устаревший assets/demo.webp от марта удалён и ни один документ на него больше не ссылается — проверено поиском по дереву. 3. Файл демо весит меньше прежних 8 МБ при читаемом тексте перевода.

## Plan

[{"step": "\u041f\u043e\u043b\u043e\u0436\u0438\u0442\u044c \u0432\u0438\u0434\u0435\u043e \u0438 \u043a\u0430\u0434\u0440 \u0432 assets", "done": true}, {"step": "\u0417\u0430\u043c\u0435\u043d\u0438\u0442\u044c \u0432\u0441\u0442\u0430\u0432\u043a\u0443 \u0432 \u0442\u0440\u0451\u0445 README", "done": true}]

## Rollback

git revert; старый demo.webp восстанавливается из истории git

## Journal

- 2026-08-24T13:26:27Z [implementation] — AC-1: ✓ во всех трёх README демо вставлено тегом <video ... controls muted width=900> с запасной ссылкой внутри; проверено не предположением, а рендерером GitHub — gh api markdown вернул тег целиком. Та же проверка показала, что санитайзер выбрасывает poster и playsinline, поэтому эти атрибуты убраны, а не оставлены для вида; первым кадром служит открытый оверлей поверх игры, не чёрный экран. AC-2: ✓ assets/demo.webp от марта удалён, поиск по всем .md в дереве не находит ни одной ссылки на него. AC-3: ✓ 1,21 МБ против прежних 8,02 МБ, при этом запись длиннее (33 с против 15 с), а текст перевода читается при двукратном увеличении — проверено вырезкой кадра. Дополнительно положен assets/screenshot-overlay.png — тот же кадр как неподвижная картинка для страниц магазинов, где видео не принимают.
- 2026-08-24T13:26:28Z [implementation] — Root cause: documentation: демонстрация в README устарела на два переписывания интерфейса, а формат анимированной картинки не давал управления. AC verified: 1. ✓ gh api markdown подтвердил, что тег переживает санитайзер, и он же выявил вычищаемые атрибуты. 2. ✓ поиск по дереву: ссылок на demo.webp нет. 3. ✓ 1.21 МБ против 8.02 МБ при вдвое большей длительности. Domain: читатель видит настоящую работу приложения и может поставить на паузу — в записи есть открытие, свёртывание, перетаскивание и перевод.
