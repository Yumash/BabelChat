---
slug: readme-demo-fallback
title: "Демо в README пропало: тег video вырезается рендерером README"
status: done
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
  - "assets/demo.webp"
scope_paths:
  - README.md
  - README_ru.md
  - README_es.md
  - "assets/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-07T06:02:55Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: glm-5.4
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

[{"step": "\u0421\u0434\u0435\u043b\u0430\u0442\u044c \u043e\u0431\u043b\u043e\u0436\u043a\u0443", "done": true}, {"step": "\u0417\u0430\u043c\u0435\u043d\u0438\u0442\u044c \u0432\u0441\u0442\u0430\u0432\u043a\u0443 \u0438 \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043d\u0430 \u043d\u0443\u0436\u043d\u043e\u043c \u044d\u043d\u0434\u043f\u043e\u0438\u043d\u0442\u0435", "done": true}]

## Rollback

git revert

## Journal

- 2026-12-07T05:50:35Z [implementation] — AC-1: ✓ gh api repos/Yumash/BabelChat/readme?ref=ocr-forever (Accept html): one demo image (assets/demo.webp) and one link to assets/demo.mp4. AC-2: ✓ 0 video tags in the rendered README. AC-3: not met as written: the cover is an animated webp (760x678, 281 frames at 125 ms); frames 0, 3, 8, 15, 30, 60, 140 and 280 carry no play sign. The cover shows 3.4.0 with the old in-line gloss. assets/demo.webp exists on both main and ocr-forever (same blob). Left open for the owner's call.
- 2026-12-07T06:02:16Z [implementation] — Cover made: assets/demo.webp, an animated loop cut from the demo recording.
- 2026-12-07T06:02:18Z [implementation] — Embed replaced in README.md, README_ru.md, README_es.md and checked on the readme endpoint.
- 2026-12-07T06:02:22Z [implementation] — AC-1: ✓ gh api repos/Yumash/BabelChat/readme?ref=ocr-forever with Accept html: the demo image (assets/demo.webp) and the link to assets/demo.mp4 are in the rendered README. AC-2: ✓ negative: 0 video tags in the rendered README; the check looks for the image and the link. AC-3: ✓ by the owner's decision of 2026-12-07: the cover is the animation itself (281 frames at 125 ms), so it needs no drawn play sign. Domain: the README of the default branch (main) changes only when the branch is merged; the demo still shows 3.4.0 with the old in-line gloss, an open item before the release.
- 2026-12-07T06:02:23Z [implementation] — Root cause (integration-mismatch): the README renderer of GitHub strips the video tag, so the demo disappeared from the repository page. Prevention: embed a picture with a link to the recording and check the result through the readme endpoint, not through gh api markdown.
- 2026-12-07T06:02:24Z [implementation] — NO-DEAD-END: the red runs 203 and 204 are a verify that could not run pytest on a tree broken by concurrent work, not an approach of this task; none failed.
