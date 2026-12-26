---
slug: alpha5
title: "BabelChat 3.5.0-alpha.5 — единый выпуск без живой приёмки"
status: done
epic: null
story: null
complexity: complex
role: developer
stack: python
tier: deep
call_budget: 80
defect_of: null
scope: "app,tests,docs,tools,packaging,addon,README.md,README_ru.md,README_es.md,CHANGELOG.md,CHANGELOG_ru.md,pyproject.toml,.gitignore"
scope_exclude: "main,stores"
relevant_files:
  - ".gitignore"
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - README.md
  - README_es.md
  - README_ru.md
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/Config.lua"
  - "app/about_dialog.py"
  - "app/chat_tools.py"
  - "app/config.py"
  - "app/fonts_gtk.py"
  - "app/history_gtk.py"
  - "app/history_qt.py"
  - "app/locales/en.py"
  - "app/locales/es.py"
  - "app/locales/ru.py"
  - "app/main.py"
  - "app/main_gtk.py"
  - "app/ocr_capture.py"
  - "app/ocr_frame_diff.py"
  - "app/ocr_parse.py"
  - "app/ocr_reader.py"
  - "app/ocr_report.py"
  - "app/overlay.py"
  - "app/overlay_chrome.py"
  - "app/overlay_gtk.py"
  - "app/overlay_reply.py"
  - "app/overlay_widgets.py"
  - "app/party.py"
  - "app/pipeline.py"
  - "app/privacy_gtk.py"
  - "app/privacy_qt.py"
  - "app/provider_settings_qt.py"
  - "app/runtime.py"
  - "app/screen_guard.py"
  - "app/session_chat.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - "app/translation_delivery.py"
  - "app/translation_stage.py"
  - "app/translators/service.py"
  - "app/wizard_pages_qt.py"
  - "docs/ocr-replay.md"
  - "docs/user/configuration.md"
  - "docs/user/configuration_ru.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - "docs/user/gigachat.md"
  - "docs/user/gigachat_ru.md"
  - "docs/user/quickstart.md"
  - "docs/user/quickstart_ru.md"
  - "packaging/windows/README.md"
  - pyproject.toml
  - "tests/test_alpha_chat.py"
  - "tests/test_ocr_diagnostics.py"
  - "tests/test_ocr_parse.py"
  - "tests/test_ocr_qt.py"
  - "tests/test_refusal_and_stall.py"
  - "tools/replay_chat.py"
scope_paths: []
scope_tools: []
assurance_profiles:
  - executable
assurance_impact: "{\"blast_radius\":\"bounded\",\"data_change\":\"none\",\"governance_boundary\":false,\"level\":\"medium\",\"owner_escalation\":false,\"privileged\":false,\"reversibility\":\"conditional\",\"security_boundary\":false}"
depends_on: []
completed_at: "2026-12-26T22:25:44Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: sonnet
started_model_version: null
done_model_id: sonnet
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

Собрать все согласованные изменения в один GitHub prerelease на alpha-ocr. Живую проверку оставить отдельной.

## Acceptance Criteria

1. Общие настройки, смена провайдера и приватность проверены без отправки постороннего текста. 2. Мастер, диагностика, фильтры, повтор кадров, боевые команды, ответы, история и словарь работают в автоматических сценариях. 3. Обновлены обе документации, changelog и версии. 4. Нет автоматической отправки в игру, релиз только alpha с явным предупреждением об отсутствии живой приёмки.

## Plan

[{"step": "\u041e\u0431\u0449\u0438\u0439 runtime, \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u043e\u0432, \u043f\u0440\u0438\u0432\u0430\u0442\u043d\u043e\u0441\u0442\u044c", "done": true}, {"step": "\u0418\u0433\u0440\u043e\u0432\u044b\u0435 \u043a\u043e\u043c\u0430\u043d\u0434\u044b, \u0441\u043b\u043e\u0432\u0430\u0440\u044c, \u0438\u0441\u0442\u043e\u0440\u0438\u044f \u0438 \u043e\u0442\u0432\u0435\u0442\u044b", "done": true}, {"step": "\u041c\u0430\u0441\u0442\u0435\u0440, \u0441\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435 OCR, \u0444\u0438\u043b\u044c\u0442\u0440\u044b, \u0432\u043e\u0441\u043f\u0440\u043e\u0438\u0437\u0432\u0435\u0434\u0435\u043d\u0438\u0435 \u043a\u0430\u0434\u0440\u043e\u0432", "done": true}, {"step": "\u0414\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u044f, \u0432\u0435\u0440\u0441\u0438\u0438, \u0442\u0435\u0441\u0442\u044b, \u0440\u0435\u0432\u044c\u044e \u0438 \u0441\u0431\u043e\u0440\u043a\u0430", "done": true}]

## Rollback

## Journal

- 2026-12-26T22:03:37Z [implementation] — Объединены live-provider-switch, shared-runtime, ocr-privacy, raid-phrasebook, quick-replies, guild-glossary, session-history, ocr-replay-corpus, ocr-onboarding, ocr-health и задачи оверлея. Исключены живые прогоны, возврат к чтению памяти и публикация на площадках аддонов.
- 2026-12-26T22:06:43Z [implementation] — Объединены настройки runtime Qt/GTK. Исключено скрытое чтение файла и загрузка чужой истории в приложении, введены ограничители отправки, проверки окна Windows и отбрасывание устаревших переводов.
- 2026-12-26T22:11:23Z [implementation] — Добавлены настройки приватности и алфавита, локальные команды RU/ES, быстрые ответы EN/RU/ES, история 100 строк с повторным переводом, проверяемый импорт словаря и статистика за пять минут в Qt и GTK.
- 2026-12-26T22:14:18Z [implementation] — Ревью: исправлены распознавание лички [W]/[Whisper], отзыв клиентов, язык ответов MyMemory, приоритет сервисов, выбор алфавита и отказ на некорректном JSON. Воспроизведение OCR использует локальный clean-venv и комплект ONNX.
- 2026-12-26T22:21:10Z [implementation] — Проверены смена провайдера и ключа, очередь старого клиента, языки MyMemory, сеть только после включения, личные каналы, без скрытого перехода к файлу.
- 2026-12-26T22:21:12Z [implementation] — Тесты на команды и отрицания, импорт и отклонение неверного JSON, историю, копирование и лимит 100.
- 2026-12-26T22:21:13Z [implementation] — Вкладки фильтра оверлея убраны ранее, вместо них добавлен поиск в истории. Повтор 20 синтетических кадров с моделями latin/eslav, 12 из 12 без дублей. Цель P95 не достигнута на части кадров. Живых последовательностей нет.
- 2026-12-26T22:21:15Z [implementation] — Обновлены RU/EN changelog, руководства и FAQ, три README, метаданные alpha.5. 265 профильных тестов прошли.
- 2026-12-26T22:23:14Z [implementation] — Второе ревью: закрыты утечки через compact-теги лички и смену доступа во время повторного перевода. FAQ и инструкции GigaChat согласованы, восстановлено объяснение Mythic+. Добавлена инструкция повторения теста.
- 2026-12-26T22:25:27Z [implementation] — Проверены версия alpha.5 и предупреждение на первом месте changelog. Ревью в два прохода. 8/8 Verify #371, 1360 passed, 6 skipped. Сборка GitHub запускается тегом.
- 2026-12-26T22:25:28Z [implementation] — AC verified: 1. ✓ tests/test_alpha_chat.py, отмена очереди, офлайн, проверки лички и смены настроек. 2. ✓ История, словарь, команды, мастер и настройки покрыты тестами Qt и общей логики, повтор 12/12 на синтетических кадрах. GTK и живой захват не принимались. 3. ✓ Три README, девять документов, changelog RU/EN, версия alpha.5. 4. ✓ Только копирование, предусловия GitHub prerelease проверены tests/test_release_workflow.py. Контроль публикации после тега.
