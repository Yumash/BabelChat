---
slug: companion-i18n-gaps
title: "Смешанный язык в настройках компаньона"
status: done
epic: midnight-prep
story: companion-defects
complexity: medium
role: developer
stack: python
tier: moderate
call_budget: 60
defect_of: null
scope: null
scope_exclude: "GTK-ветка не трогается: она не проходит через i18n вовсе, это отдельная и более крупная задача. Lua-сторона не трогается."
relevant_files:
  - "app/i18n.py"
  - "app/setup_wizard.py"
  - "app/provider_settings_qt.py"
  - "app/translators/base.py"
  - "app/translators/gigachat_provider.py"
  - "app/translators/mymemory_provider.py"
  - "app/translators/deepl_provider.py"
  - "app/translators/microsoft_provider.py"
  - "tests/test_i18n_completeness.py"
  - ".github/workflows/ci.yml"
scope_paths:
  - "app/i18n.py"
  - "app/settings_dialog.py"
  - "app/setup_wizard.py"
  - "app/provider_settings_qt.py"
  - "app/about_tab_qt.py"
  - "app/wizard_pages_qt.py"
  - "app/translators/*"
  - "tests/*"
  - ".github/workflows/*"
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-21T00:10:56Z"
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

Все пользовательские строки настроек проходят через i18n; на русском UI нет английских вкраплений

## Acceptance Criteria

1. Нет строк, захардкоженных мимо i18n, в Qt-настройках и мастере: пользователь на русском UI не видит английских вкраплений. Проверяется тестом, который ищет литералы в вызовах виджетов, а не глазами. 2. Ключи, которых нет в таблице, обнаруживаются: сейчас tr возвращает сам ключ при промахе, поэтому опечатка уезжает в интерфейс как settings_tab_general и выглядит как строка. 3. Полнота: каждый ключ определён во всех трёх языках; отсутствие перевода не маскируется английским. 4. Негативный: ключ, которого нет в таблице, обнаруживается тестом, а не глазами пользователя. 5. Негативный: строка с подстановкой, вызванная без нужного параметра, не роняет интерфейс. 6. Заметки провайдеров (ProviderSpec.note) и подписи полей проходят через i18n, иначе новый провайдер приносит английский текст в русский интерфейс.

## Plan

[{"step": "\u041d\u0430\u043f\u0438\u0441\u0430\u0442\u044c \u0430\u0443\u0434\u0438\u0442 \u043f\u043e\u043b\u043d\u043e\u0442\u044b \u0442\u0430\u0431\u043b\u0438\u0446\u044b \u0441\u0442\u0440\u043e\u043a \u043a\u0430\u043a \u0442\u0435\u0441\u0442", "done": true}, {"step": "\u041f\u0435\u0440\u0435\u0432\u0435\u0441\u0442\u0438 \u043a\u043e\u043f\u0438\u0440\u0430\u0439\u0442 \u043f\u0440\u043e\u0432\u0430\u0439\u0434\u0435\u0440\u043e\u0432 \u0432 \u043a\u043b\u044e\u0447\u0438", "done": true}, {"step": "\u0423\u0431\u0440\u0430\u0442\u044c \u0437\u0430\u0445\u0430\u0440\u0434\u043a\u043e\u0436\u0435\u043d\u043d\u044b\u0439 \u0430\u0431\u0437\u0430\u0446 \u0438\u0437 \u043c\u0430\u0441\u0442\u0435\u0440\u0430", "done": true}, {"step": "\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0434\u0443\u0431\u043b\u0438\u043a\u0430\u0442 \u043a\u043b\u044e\u0447\u0430", "done": true}, {"step": "\u041f\u0440\u043e\u0433\u043d\u0430\u0442\u044c \u0438 \u0437\u0430\u0444\u0438\u043a\u0441\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0445\u0440\u0430\u043f\u043e\u0432\u0438\u043a", "done": true}]

## Rollback

git revert коммита

## Journal

- 2026-08-21T00:10:53Z [implementation] — AC-1: ✓ tests/test_i18n_completeness.py::test_no_user_facing_string_is_written_straight_into_a_widget — параметризован по пяти Qt-модулям, ищет строковые литералы в конструкторах виджетов и в setText/setToolTip/setPlaceholderText, отсеивая то, что языком не является: бренды, ссылки, имена файлов, примеры путей. Найденное и исправленное: абзац-пояснение на странице ключей в мастере. AC-2: ✓ tests/test_i18n_completeness.py::test_every_key_the_code_asks_for_exists и ::test_a_missing_key_is_visible_rather_than_silent — tr при промахе возвращает сам ключ, поэтому опечатка уезжает в интерфейс как правдоподобная подпись; теперь несуществующий ключ ловится тестом. AC-3: ✓ tests/test_i18n_completeness.py::test_every_key_exists_in_every_language (три языка) и ::test_no_translation_is_blank — все 186 ключей определены на RU, EN и ES. AC-4: ✓ tests/test_i18n_completeness.py::test_every_key_the_code_asks_for_exists — см. AC-2. AC-5: ✓ tests/test_i18n_completeness.py::test_a_missing_placeholder_argument_does_not_crash_the_interface и ::test_a_placeholder_is_present_in_every_language_that_has_the_key. Второй важнее, чем кажется: поле подстановки, потерянное в ОДНОМ переводе, роняет интерфейс только при выборе этого языка, то есть дефект достаётся ровно одной аудитории и не виден разработчику. AC-6: ✓ tests/test_i18n_completeness.py::test_provider_notes_and_labels_go_through_the_table — заметки и подписи полей всех четырёх провайдеров переведены в ключи (provider.*), UI резолвит их через tr. Это моя собственная свежая ошибка: реестр провайдеров, сделанный сегодня, приносил английский текст в русский интерфейс при каждом добавлении провайдера, а GigaChat и MyMemory уже принесли. ПОБОЧНО: найден и удалён дубликат ключа wizard.api.explain — старая версия осталась от времён, когда мастер переписали на захардкоженный английский, и описывала страницу, которой больше нет. Оставлена новая формулировка, соответствующая тому, что страница делает сейчас. Negative: негативные пути — несуществующий ключ, пустой перевод, расхождение полей подстановки, вызов без аргумента — покрыты тестами, а не осмотром. Сам аудит и был написан как тест: первый прогон дал 4 падения на реальных дефектах, после починки 17/17. Domain: осмысленность вне тестов — пользователь прислал скриншот настроек, где половина подписей по-русски, половина по-английски, и это первое, что видно при открытии окна. Теперь смесь ловится сборкой, а не глазами.
