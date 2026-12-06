---
slug: readme-demo-fallback
title: "Демо в README пропало: тег video вырезается рендерером README"
status: active
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: light
call_budget: 20
defect_of: readme-demo-video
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
completed_at: null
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

Демо снова видно в README на странице репозитория, и это проверено тем самым эндпоинтом, который его рендерит

## Acceptance Criteria

1. В отрендеренном README (gh api repos/Yumash/BabelChat/readme, Accept html) присутствует изображение демо и ссылка на запись — проверка идёт по этому эндпоинту, а не по gh api markdown. 2. Негативный случай: тега video в отрендеренном README нет и быть не должно; проверка ищет именно картинку и ссылку, поэтому вернуть video обратно она не позволит незаметно. 3. Обложка показывает кадр с переводом и знак воспроизведения, чтобы было понятно, что это видео.

## Plan

[{"step": "\u0421\u0434\u0435\u043b\u0430\u0442\u044c \u043e\u0431\u043b\u043e\u0436\u043a\u0443", "done": false}, {"step": "\u0417\u0430\u043c\u0435\u043d\u0438\u0442\u044c \u0432\u0441\u0442\u0430\u0432\u043a\u0443 \u0438 \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043d\u0430 \u043d\u0443\u0436\u043d\u043e\u043c \u044d\u043d\u0434\u043f\u043e\u0438\u043d\u0442\u0435", "done": false}]

## Rollback

git revert

## Journal
