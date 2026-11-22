---
slug: custom-channel-and-false-alarm
title: "Ложная жалоба на буфер и выключенные свои каналы"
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
  - CHANGELOG.md
  - CHANGELOG_ru.md
  - "app/config.py"
  - "app/memory_reader_windows.py"
  - "app/pipeline.py"
  - "tests/test_channel_classification.py"
  - "tests/test_custom_channel_and_quiet_chat.py"
scope_paths:
  - "app/*.py"
  - "app/locales/*"
  - "tests/*"
  - ".github/workflows/ci.yml"
  - CHANGELOG.md
  - CHANGELOG_ru.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-08-23T12:14:38Z"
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

Свой канал, в который игрок зашёл сам, переводится без похода в настройки; жалоба на отсутствие буфера не появляется, когда буфер есть и просто молчит чат

## Acceptance Criteria

1. Свои каналы включены по умолчанию и у новой установки, и при обновлении конфига без этого ключа. 2. Ошибка при пустом буфере: жалоба no_buffer возникает, только если буфер ни разу не находился с момента подключения; тихий чат при найденном буфере жалобы не даёт. 3. Тест на ложное срабатывание падает, если условие вернуть к прежнему. 4. Торговля и Общий остаются выключенными — правка не должна включить спамные каналы заодно.

## Plan

## Rollback

git revert коммита задачи

## Journal

- 2026-08-23T12:13:40Z [implementation] — AC-1: ✓ tests/test_custom_channel_and_quiet_chat.py::test_a_player_made_channel_is_translated_by_default, ::test_an_upgraded_config_gets_custom_channels_even_with_general_off, ::test_the_enabled_set_actually_contains_it. AC-2: ✓ ::test_a_lull_after_a_message_is_not_reported_as_a_missing_addon и ::test_a_buffer_that_was_never_there_is_still_reported — жалоба сохранена для настоящего случая и снята для тихого чата; ::test_reattaching_forgets_that_the_buffer_was_ever_seen. AC-3: ✓ Ошибка при возврате прежнего условия ловится: мутация «a quiet chat counts as a broken addon again» CAUGHT. AC-4: ✓ ::test_the_firehoses_stay_off и tests/test_channel_classification.py::test_leaving_a_channel_off_keeps_it_out_of_the_pipeline_set — Торговля и Общий остались выключенными; мутация «the trade channel is swept on too» CAUGHT. Negative: девять мутаций, все пойманы. Domain: обе находки взяты из живого прогона у пользователя — в журнале видно «New line (50 chars)» и «Channel Channel.CUSTOM not enabled» через 0.4 секунды после отправки, то есть захват работал, а сообщение отбрасывал фильтр; и ложное «No addon buffer after 45s» при уже прочитанном из этого буфера имени персонажа.
