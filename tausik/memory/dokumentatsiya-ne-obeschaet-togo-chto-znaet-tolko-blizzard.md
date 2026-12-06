---
slug: dokumentatsiya-ne-obeschaet-togo-chto-znaet-tolko-blizzard
title: "Документация не обещает того, что знает только Blizzard"
type: convention
tags:
  - docs
  - eula
  - legal
  - readme
  - store
task: null
edges: []
---

После issue #16 из README (3 языка), store-description.md, FAQ и README аддона убраны все утверждения о безопасности и соответствии: «Warden does not flag read-only access», заголовок «ToS Compliance», «Allowed, same as Discord Overlay» (Discord Overlay инжектит в игру), «Same approach as WeakAuras Companion» (фактически неверно: WA Companion пишет файлы и процесс не трогает). Правило: писать только то, что программа делает ровно (права OpenProcess — PROCESS_VM_READ|PROCESS_QUERY_INFORMATION, хэндл кэшируется между опросами, 4 опроса/с, только чтение, оверлей в своём окне), цитировать EULA (Data Mining: «reads» назван) и Anti-Cheating Agreement (процессы с хэндлом на игру проверяются) со ссылками, и «на свой риск». Граница: аддон — обычный UI-аддон под политикой аддонов, риск живёт в компаньоне. Чат-лог — фолбэк с задержкой в минуты, не «безопасный режим». Секция README: «What it does to the game, and what we can't promise» (RU: «Что компаньон делает с игрой и чего мы не обещаем»). Настоящий ответ на риск — пиксельный транспорт без хэндла, GitHub #17, milestone 3.5.0.
