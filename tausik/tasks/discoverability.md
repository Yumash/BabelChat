---
slug: discoverability
title: "Привлекательность в поиске: GitHub, CF, Wago"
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
scope_paths:
  - README.md
  - README_ru.md
  - README_es.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T20:35:57Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: null
started_model_version: null
done_model_id: null
done_model_version: null
model_mismatch: 0
no_file_changes_declared: 1
token_budget: null
cost_budget_usd: null
blocked_question: null
unblock_criteria: null
unblocked_by: null
unblocked_at: null
---

## Goal

У репозитория заполнены описание, темы и сайт так, чтобы его находили по словам, которыми ищут; для CF и Wago подготовлено то, что может сделать только владелец

## Acceptance Criteria

1. Описание репозитория содержит слова, по которым ищут (World of Warcraft, translator, addon), поле Website ведёт на страницу CurseForge, тем не меньше десяти и все по делу. 2. Негативный случай: в темах нет мусорных значений — wow-addon-snippet удалена, потому что этот репозиторий не сниппет. 3. Для CF и Wago выписан конкретный список полей со значениями, готовыми к вставке.

## Plan

[{"step": "\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u043c\u0435\u0442\u0430\u0434\u0430\u043d\u043d\u044b\u0435 \u0440\u0435\u043f\u043e\u0437\u0438\u0442\u043e\u0440\u0438\u044f", "done": true}, {"step": "\u0412\u044b\u043f\u0438\u0441\u0430\u0442\u044c \u043f\u043e\u043b\u044f \u0434\u043b\u044f CF \u0438 Wago", "done": true}]

## Rollback

gh repo edit возвращает прежние значения: описание и темы записаны в задаче до изменения

## Journal

- 2026-08-23T20:34:43Z [implementation] — Состояние до изменения (для отката): description='Real-time chat translation with a smart overlay — companion app + WoW addon', homepage='', topics=game, game-development, wow, wow-addon-snippet.
- 2026-08-23T20:35:56Z [implementation] — AC-1: ✓ описание репозитория теперь содержит 'Translate World of Warcraft chat in real time' с ключевыми словами addon/translate/overlay; Website ведёт на страницу CurseForge; тем 16 (было 4). AC-2: ✓ wow-addon-snippet и game-development удалены — первая врала (это не сниппет), вторая слишком общая; проверено gh repo view. AC-3: список полей для CF и Wago выписан в ответе владельцу.
- 2026-08-23T20:35:57Z [implementation] — Root cause: other: метаданные репозитория заполнялись один раз при создании и с тех пор не пересматривались. AC verified: 1. ✓ gh repo view показывает новое описание, homepage и 16 тем. 2. ✓ мусорные темы удалены. 3. ✓ список для магазинов передан владельцу. Domain: по словам 'world of warcraft translator' репозиторий теперь имеет шанс найтись — раньше в темах не было ни 'translator', ни 'world-of-warcraft'.
