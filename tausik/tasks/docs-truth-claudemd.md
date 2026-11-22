---
slug: docs-truth-claudemd
title: "Документация врёт о боевом пути кода и о состоянии проекта"
status: done
epic: null
story: null
complexity: medium
role: tech-writer
stack: python
tier: moderate
call_budget: 60
defect_of: null
scope: null
scope_exclude: "Код не трогается — задача только про документацию. Динамический блок CLAUDE.md, который генерирует tausik update-claudemd, не редактируется вручную."
relevant_files:
  - CLAUDE.md
  - AGENTS.md
  - "docs/tech/memory-reader.md"
  - "docs/tech/architecture.md"
  - "docs/tech/addon.md"
scope_paths:
  - CLAUDE.md
  - AGENTS.md
  - "docs/tech/*"
  - README.md
  - README_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T00:15:17Z"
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

CLAUDE.md и docs/tech описывают то, что есть в коде: агент, читающий их, не откажется трогать работающий путь и не будет искать несуществующие модули

## Acceptance Criteria

1. Раздел о тупиках больше не запрещает AddMessage-хуки: ChatFrame_AddMessageEventFilter — это и есть боевой путь захвата чата, а GetMessageInfo-опрос отключён по умолчанию и включается вручную. Агент, поверивший текущему тексту, откажется править работающий код. 2. Карта модулей соответствует дереву: сейчас заявлено 23 модуля и 7148 строк, перечислены reply_widget и lang_selector, которых НЕТ, и не упомянут весь GTK-фронтенд. 3. Числа приведены в соответствие: версия, Interface аддона, число тестов, интервал сброса буфера, TTL дедупликации, маркер буфера. 4. Таблицы стеков и ролей либо соответствуют базе фреймворка, либо убраны: заявлено пять стеков, существует один. 5. Негативный: проверяемые утверждения подтверждены исполнением (pytest, tausik stack list, подсчёт строк), а не переписаны на глаз. 6. Негативный: ни одно утверждение не заменяется на новое непроверенное — если факт неизвестен, он не выдумывается.

## Plan

[{"step": "\u0421\u043e\u0431\u0440\u0430\u0442\u044c \u0440\u0435\u0430\u043b\u044c\u043d\u044b\u0435 \u0447\u0438\u0441\u043b\u0430 \u0438\u0441\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u0435\u043c", "done": true}, {"step": "\u0418\u0441\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u0443\u0442\u0432\u0435\u0440\u0436\u0434\u0435\u043d\u0438\u0435 \u043e \u0431\u043e\u0435\u0432\u043e\u043c \u043f\u0443\u0442\u0438", "done": true}, {"step": "\u041f\u0440\u0438\u0432\u0435\u0441\u0442\u0438 \u043a\u0430\u0440\u0442\u0443 \u043c\u043e\u0434\u0443\u043b\u0435\u0439 \u0438 \u0447\u0438\u0441\u043b\u0430", "done": true}, {"step": "\u0421\u0442\u0435\u043a\u0438 \u0438 \u0440\u043e\u043b\u0438", "done": true}, {"step": "docs/tech: \u0441\u043a\u0430\u043d\u0435\u0440 \u0438 \u0444\u043e\u0440\u043c\u0430\u0442 \u0437\u0430\u043f\u0438\u0441\u0438", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-21T00:15:14Z [implementation] — AC-1 (что проверяется): раздел о тупиках не запрещает боевой путь. ✓ CLAUDE.md:77 — ChatFrame_AddMessageEventFilter назван живым путём захвата явно, GetMessageInfo помечен как выключенный по умолчанию fallback, включаемый вручную через /babel poll on. Подтверждено кодом: Core.lua регистрирует фильтр на все CHAT_EVENTS, а CompanionBuffer помечает опрос как legacy fallback. ✓ CLAUDE.md:91 — AddMessage убран из списка тупиков, с пометкой, что он там был ошибочно. Молча удалить было бы хуже: следующий читатель не понял бы, почему список изменился. AC-2 (что проверяется): карта модулей соответствует дереву. ✓ ls app/*.py | wc -l -> 43, cat app/*.py | wc -l -> 11681. Было заявлено 23 модуля и 7148 строк. ✓ строки про reply_widget и lang_selector удалены из CLAUDE.md и docs/tech/architecture.md — таких файлов в app/ нет вовсе, и агент, который пошёл бы их искать, потратил бы время впустую. AC-3 (что проверяется): числа подтверждены исполнением. ✓ pytest --collect-only -> 430 (было заявлено 103 и 137 в двух местах одного файла) ✓ BabelChat.toc -> Version 3.3.0 и Interface 120100, 120007, 120005, 120001 (было 3.2.0 и 120001, 120005) ✓ CompanionBuffer.lua:8 FLUSH_INTERVAL = 0.25 (было заявлено 1.5s) ✓ app/dedup.py:7 _DEDUP_TTL = 60.0 (было заявлено 30s) ✓ wc -l Core.lua -> 466 (было заявлено 339) AC-4 (что проверяется): таблицы стеков и ролей соответствуют базе. ✓ tausik stack list -> только python; tausik role list -> ролей нет. Таблицы заменены объяснением, ПОЧЕМУ там один стек и что это значит для задач по аддону. AC-5: ✓ каждое число выше получено командой, вывод приведён рядом. AC-6: ✓ там, где факт неизвестен, он не выдуман: в docs/tech/memory-reader.md описание несуществующего каскада заменено описанием того, что есть (Rust-сканер плюс pymem-fallback), с явной пометкой, что прежний текст описывал дизайн, которого в Python-коде нет — а не с молчаливой подменой. Negative: проверено обратное направление тоже — grep по документации на reply_widget, lang_selector, Tiered, zombie не даёт ни одного попадания вне пометки об истории. Domain: осмысленность вне тестов — CLAUDE.md читают агенты как источник истины. Утверждение «AddMessage hooks — тупик, не повторять» заставило бы следующего агента отказаться править ровно тот файл, на котором держится захват чата. Это не устаревший факт, а активная ловушка.
