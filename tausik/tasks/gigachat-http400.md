---
slug: gigachat-http400
title: "Разобрать http_400 у GigaChat на настоящем ключе"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: null
scope_exclude: null
relevant_files:
  - ".github/workflows/ci.yml"
  - ".gitignore"
  - "app/config.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/provider_settings_qt.py"
  - "app/translators/gigachat_credential.py"
  - "app/translators/gigachat_provider.py"
  - "docs/user/gigachat.md"
  - "docs/user/gigachat_ru.md"
  - "tests/test_gigachat_certificate.py"
  - "tests/test_gigachat_credential.py"
  - "tests/test_gigachat_credential_shape.py"
scope_paths:
  - "app/translators/*"
  - "app/provider_settings_qt.py"
  - "app/locales/*"
  - "tests/*"
  - ".gitignore"
  - "docs/user/*"
  - ".github/workflows/ci.yml"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T14:03:13Z"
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

Понять, почему валидация ключа GigaChat возвращает http_400 на реальных учётных данных пользователя, и сделать так, чтобы приложение называло причину, а не код

## Acceptance Criteria

1. Причина http_400 названа точно: воспроизведена на реальных значениях пользователя и на контрольных, различающих некорректную форму учётных данных и отказ сервера.

## Plan

[{"step": "\u0417\u0430\u0438\u0433\u043d\u043e\u0440\u0438\u0442\u044c .gc \u0438 \u0443\u0431\u0435\u0434\u0438\u0442\u044c\u0441\u044f, \u0447\u0442\u043e \u043a\u043b\u044e\u0447\u0430 \u043d\u0435\u0442 \u0432 \u0438\u0441\u0442\u043e\u0440\u0438\u0438", "done": true}, {"step": "\u0412\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0441\u0442\u0438 http_400 \u043d\u0430 \u0440\u0435\u0430\u043b\u044c\u043d\u044b\u0445 \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u044f\u0445 \u0438 \u043d\u0430 \u043a\u043e\u043d\u0442\u0440\u043e\u043b\u044c\u043d\u044b\u0445", "done": true}, {"step": "\u0418\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u043f\u0440\u0438\u0447\u0438\u043d\u0443 \u0438 \u043d\u0430\u0437\u0432\u0430\u0442\u044c \u0435\u0451 \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044e", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b \u0438 \u043c\u0443\u0442\u0430\u0446\u0438\u0438", "done": true}]

## Rollback

git revert коммита задачи; правка локальная и не затрагивает данные — конфиг пользователя не переписывается, .gc остаётся вне git в любом случае

## Journal

- 2026-08-21T13:59:57Z [implementation] — Step 1 done
- 2026-08-21T13:59:58Z [implementation] — Step 2 done
- 2026-08-21T13:59:58Z [implementation] — Step 3 done
- 2026-08-21T13:59:59Z [implementation] — Step 4 done
- 2026-08-21T14:00:48Z [implementation] — AC-1: ✓ Причина установлена на настоящем ключе пользователя из .gc. Живые ответы ngw.devices.sberbank.ru: два документированных значения — 200; base64(id + ":" + ключ_авторизации) — 400 code 4 "Can't decode 'Authorization' header"; корпоративный scope — 400 code 7; корректная по форме, но чужая пара — 401. То есть 400 почти никогда не значит «ключ не тот», и на скриншоте пользователя ключ авторизации был вставлен в поле Client Secret.
- 2026-08-21T14:00:49Z [implementation] — Root cause (affordance): на странице проекта три значения, и самое длинное из них — ключ авторизации — выглядит «ключее» остальных, поэтому попадает в поле с надписью secret. Приложение кодировало его повторно и получало нечитаемый заголовок. Диагностику это не пережило: и «данные не той формы», и «проект не на том тарифе» приходят как 400, а показывался голый http_400, из-за чего читатель шёл проверять единственное, что было в порядке, — сам ключ. Prevention: если поле принимает значение из набора похожих, принимать все различимые варианты, а не только канонический; и не показывать пользователю код состояния там, где сервер прислал разбираемую причину.
