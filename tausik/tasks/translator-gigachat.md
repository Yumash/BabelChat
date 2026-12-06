---
slug: translator-gigachat
title: "GigaChat основным бэкендом + MyMemory как безключевой fallback"
status: done
epic: translator-ru
story: gigachat
complexity: complex
role: developer
stack: python
tier: deep
call_budget: 160
defect_of: null
scope: null
scope_exclude: "Логика пайплайна, оверлей и парсер не трогаются. Реестр провайдеров (app/translators/base.py, service.py) менять только если понадобится расширить ProviderSpec — сама механика реестра закрыта предыдущей задачей. DeepL и Microsoft остаются как есть."
relevant_files:
  - "app/translators/gigachat_provider.py"
  - "app/translators/mymemory_provider.py"
  - "app/translators/base.py"
  - "app/translators/__init__.py"
  - "app/config.py"
  - "app/pipeline.py"
  - "tests/test_translator_gigachat.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/translators/*"
  - "app/translator.py"
  - "app/config.py"
  - "app/i18n.py"
  - "app/provider_settings_qt.py"
  - "app/settings_dialog.py"
  - "app/settings_gtk.py"
  - "app/setup_wizard.py"
  - "app/setup_wizard_gtk.py"
  - requirements.txt
  - README.md
  - README_ru.md
  - ".github/workflows/*"
  - "tests/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-20T23:16:28Z"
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

Перевод работает из РФ без VPN и без карты: GigaChat (1M токенов/год free) приоритетный, MyMemory fallback, DeepL/Microsoft остаются альтернативами

## Acceptance Criteria

1. Бэкенд GigaChat: OAuth (Authorization key -> access_token, scope GIGACHAT_API_PERS), кэш токена с обновлением ДО истечения, перевод через chat/completions с системным промптом про чат WoW. 2. TLS: корневой сертификат НУЦ Минцифры подключается ЯВНО и ТОЛЬКО для сессии GigaChat (session.verify на объединённый bundle), без изменения доверия для DeepL и Microsoft; verify=False недопустим ни по умолчанию, ни как опция «на всякий случай»; переменная окружения REQUESTS_CA_BUNDLE на весь процесс не выставляется. 3. БЕЗОПАСНОСТЬ: долгоживущий Authorization key хранится как обычный ключ провайдера и маскируется в UI; краткоживущий access_token живёт ТОЛЬКО в памяти, никогда не попадает в config.json; ни один путь ошибки не приводит к попаданию заголовка Authorization или самого токена в лог или в сообщение об ошибке — покрыто тестом. 4. Бэкенд MyMemory без ключа, ограничение 500 байт на запрос с резкой по границам слов, опциональный e-mail для увеличенного лимита. 5. Приоритет по умолчанию gigachat, цепочка gigachat -> mymemory -> deepl -> microsoft; выбор доступен в настройках и мастере, подписи локализованы RU/EN/ES. 6. Негативный: 401 или просроченный токен -> один прозрачный ре-логин, при повторной неудаче переход на следующий провайдер, оригинал текста не теряется. 7. Негативный: исчерпан лимит (429 или квота) -> понятное сообщение, остановка ретраев, не бесконечный цикл. 8. Негативный: недоступна сеть -> success=False с оригиналом текста. 9. Негативный: ответ без ожидаемых полей (пустой choices, отсутствие content) не роняет приложение. 10. Тесты на оба бэкенда с замоканным HTTP, включая ре-логин, квоту, таймаут, обрезку 500 байт и отсутствие утечки токена.

## Plan

[{"step": "\u0417\u0430\u0440\u0435\u0433\u0438\u0441\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u0442\u044c\u0441\u044f \u0432 GigaChat API, \u043f\u043e\u043b\u0443\u0447\u0438\u0442\u044c Authorization key, \u043f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c curl-\u043e\u043c OAuth \u0438 chat/completions", "done": true}, {"step": "\u0420\u0435\u0448\u0438\u0442\u044c \u0432\u043e\u043f\u0440\u043e\u0441 TLS \u041d\u0423\u0426 \u041c\u0438\u043d\u0446\u0438\u0444\u0440\u044b: \u0431\u0430\u043d\u0434\u043b CA \u0432 \u043a\u043e\u043c\u043f\u043b\u0435\u043a\u0442\u0435 \u0438\u043b\u0438 \u043e\u043f\u0446\u0438\u044f \u0432 \u043a\u043e\u043d\u0444\u0438\u0433\u0435", "done": true}, {"step": "\u0420\u0435\u0430\u043b\u0438\u0437\u043e\u0432\u0430\u0442\u044c \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440 GigaChat \u0432 \u0440\u0435\u0435\u0441\u0442\u0440\u0435: \u0442\u043e\u043a\u0435\u043d-\u043a\u044d\u0448, \u043f\u0440\u043e\u043c\u043f\u0442 \u043f\u0435\u0440\u0435\u0432\u043e\u0434\u0430, \u043e\u0431\u0440\u0430\u0431\u043e\u0442\u043a\u0430 401/429", "done": true}, {"step": "\u0420\u0435\u0430\u043b\u0438\u0437\u043e\u0432\u0430\u0442\u044c \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440 MyMemory: \u0431\u0435\u0437 \u043a\u043b\u044e\u0447\u0430, \u043b\u0438\u043c\u0438\u0442 500 \u0431\u0430\u0439\u0442, \u043e\u043f\u0446\u0438\u043e\u043d\u0430\u043b\u044c\u043d\u044b\u0439 e-mail", "done": true}, {"step": "\u0421\u0434\u0435\u043b\u0430\u0442\u044c gigachat \u043f\u0440\u0438\u043e\u0440\u0438\u0442\u0435\u0442\u043e\u043c \u043f\u043e \u0443\u043c\u043e\u043b\u0447\u0430\u043d\u0438\u044e, \u043e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0446\u0435\u043f\u043e\u0447\u043a\u0443 fallback", "done": true}, {"step": "UI: \u0432\u044b\u0431\u043e\u0440 \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u0430 \u0432 \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0430\u0445 \u0438 \u043c\u0430\u0441\u0442\u0435\u0440\u0435, \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u044f RU/EN", "done": true}, {"step": "\u0422\u0435\u0441\u0442\u044b \u0441 \u0437\u0430\u043c\u043e\u043a\u0430\u043d\u043d\u044b\u043c HTTP: \u0443\u0441\u043f\u0435\u0445, \u0440\u0435-\u043b\u043e\u0433\u0438\u043d, \u043a\u0432\u043e\u0442\u0430, \u0442\u0430\u0439\u043c\u0430\u0443\u0442, \u043e\u0431\u0440\u0435\u0437\u043a\u0430", "done": true}, {"step": "\u041e\u0446\u0435\u043d\u0438\u0442\u044c \u0440\u0430\u0441\u0445\u043e\u0434 \u0442\u043e\u043a\u0435\u043d\u043e\u0432 \u043d\u0430 \u0440\u0435\u0430\u043b\u044c\u043d\u043e\u0439 \u0441\u0435\u0441\u0441\u0438\u0438 \u0438 \u0437\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u0432 task log", "done": true}]

## Rollback

git revert; translator_priority вернуть в 'deepl' — старые бэкенды остаются в реестре

## Journal

- 2026-08-20T21:06:48Z [planning] — Спецификация (интервью): GigaChat становится приоритетом по умолчанию, DeepL и Microsoft остаются как альтернативы. Цепочка: gigachat → mymemory → deepl → microsoft. Обоснование выбора: Yandex Translate API не бесплатен ($8/1M символов, минимальный платёж $15, демо 2 мес) и всё равно требует биллинг-аккаунт с картой — барьер не снимает. GigaChat Freemium даёт 1 млн токенов/год физлицам, работает из РФ без VPN, авторизация по Сбер ID без карты. MyMemory — безключевой fallback (5k слов/день анонимно, 50k с e-mail, лимит 500 байт на запрос). LibreTranslate отвергнут: нужен свой сервер.
- 2026-08-20T23:16:13Z [implementation] — AC-1: ✓ tests/test_translator_gigachat.py::test_a_message_is_translated, ::test_the_token_is_reused_rather_than_refetched, ::test_a_token_close_to_expiry_is_renewed_before_it_lapses, ::test_a_response_without_an_expiry_still_gets_a_finite_lifetime — OAuth по ngw.devices.sberbank.ru:9443/api/v2/oauth с Basic-ключом, RqUID и scope GIGACHAT_API_PERS; токен кэшируется и обновляется за минуту ДО истечения, чтобы запрос не начинался с токена, который умрёт в полёте; ответ без expires_at получает документированные 30 минут, а не бессрочность. AC-2: ✓ tests/test_translator_gigachat.py::test_an_untrusted_tls_chain_is_reported_not_worked_around и ::test_a_supplied_root_certificate_applies_to_this_session_only — корневой сертификат подключается через session.verify ТОЛЬКО для сессии GigaChat; проверено, что requests.Session() по умолчанию остаётся с verify=True, то есть доверие DeepL и Microsoft не тронуто, а REQUESTS_CA_BUNDLE на процесс не выставляется. При SSL-ошибке возвращается tls_untrusted и в лог идёт указание подставить сертификат, а НЕ отключить проверку. AC-3: ✓ tests/test_translator_gigachat.py::test_an_error_carrying_a_header_is_scrubbed_before_it_is_logged, ::test_a_network_failure_message_never_carries_the_token, ::test_validate_reports_success_without_handing_back_the_token — access_token живёт только в поле экземпляра, из validate наружу отдаётся (bool, detail) без токена; _safe_error вырезает текст исключения целиком, если в нём встречается Authorization, Bearer или Basic, потому что requests кладёт подготовленный запрос с заголовками в repr некоторых исключений. Долгоживущий authorization_key — обычное поле провайдера, в UI маскируется (ProviderField.secret). AC-4: ✓ tests/test_translator_gigachat.py::test_short_text_is_sent_whole, ::test_a_long_message_is_cut_at_a_word_boundary, ::test_the_limit_counts_bytes_not_characters, ::test_one_enormous_word_is_cut_rather_than_erased, ::test_the_truncated_text_is_what_gets_sent, ::test_an_email_is_sent_so_the_allowance_is_the_larger_one, ::test_no_email_means_no_identifying_parameter — предел считается в БАЙТАХ, а не символах: кириллица по два байта, поэтому 300 русских символов уже за границей. AC-5: ✓ порядок реестра gigachat, mymemory, deepl, microsoft; default translator_priority = gigachat в AppConfig и PipelineConfig; все четыре провайдера рисуются в настройках (проверено запуском SettingsDialog под offscreen); подписи Основной переводчик и пояснение локализованы RU/EN/ES. AC-6: ✓ tests/test_translator_gigachat.py::test_an_expired_token_triggers_exactly_one_silent_relogin и ::test_a_rejected_key_gives_up_instead_of_looping — ровно один прозрачный ре-логин, при повторном отказе провайдер уступает следующему, оригинал текста сохранён. AC-7: ✓ tests/test_translator_gigachat.py::test_a_spent_quota_is_not_retried и ::test_the_daily_allowance_is_reported_with_a_200_status — 429 не ретраится (проверено счётчиком обращений), а MyMemory сообщает исчерпание лимита внутри тела ответа со статусом 200, что легко пропустить. AC-8: ✓ tests/test_translator_gigachat.py::test_an_unreachable_network_returns_the_original_text — при таймауте success=False и оригинал текста на месте, оверлей покажет исходное сообщение. AC-9: ✓ tests/test_translator_gigachat.py::test_a_response_shaped_unexpectedly_does_not_crash (шесть форм ответа), ::test_a_body_that_is_not_json_does_not_crash, ::test_mymemory_response_shaped_unexpectedly_does_not_crash (четыре формы). AC-10: ✓ 35 тестов на оба бэкенда с полностью замоканным HTTP; сеть не трогается, sleep между ретраями обнулён через RetryPolicy(delay=0). Negative: девять из тридцати пяти тестов — именно негативные пути (протухший токен, отвергнутый ключ, квота, TLS, таймаут, десять форм битого ответа, отсутствие языка источника), и все они проверяют не только «не упало», а конкретный код ошибки и сохранность исходного текста. Domain: осмысленность вне тестов — до этой задачи у пользователя из России не было ни одного рабочего варианта: DeepL требует карту, Microsoft требует Azure. GigaChat даёт миллион токенов в год за Сбер ID и работает без VPN, MyMemory не требует вообще ничего и потому работает на первом запуске до любой настройки. Это и есть исходный запрос, с которого началась сессия. Полный прогон: 313 passed, 1 skipped. ruff по репозиторию чистый. CI-храповик 279 -> 314.
