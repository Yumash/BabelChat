---
slug: addon-gloss-hover-tooltip
title: "Словарь аддона: подсказка термина при наведении вместо пословного хвоста в строке"
status: done
epic: null
story: null
complexity: medium
role: developer
stack: python
tier: null
call_budget: null
defect_of: null
scope: "addon/BabelChat/**, tests/test_addon_*.py, tests/test_dict_coverage.py, README.md, README_ru.md, README_es.md, store-description.md"
scope_exclude: "app/**, tools/**, CHANGELOG*, .tausik/**, tausik/**"
relevant_files:
  - "addon/BabelChat/DictEngine.lua"
  - "addon/BabelChat/GlossTooltip.lua"
  - "addon/BabelChat/Core.lua"
  - "addon/BabelChat/Commands.lua"
  - "addon/BabelChat/Locales.lua"
  - "addon/BabelChat/BabelChat.toc"
  - "addon/BabelChat/BabelChat_Camelot.toc"
  - "addon/BabelChat/README.md"
  - "tests/test_addon_gloss_tooltip.py"
  - "tests/test_addon_dict_engine.py"
  - "tests/test_addon_dict_corpus.py"
  - "tests/test_dict_coverage.py"
  - "tests/test_addon_commands.py"
  - "tests/test_addon_toc_and_libs.py"
  - README.md
  - README_ru.md
  - README_es.md
  - store-description.md
  - CHANGELOG.md
  - "docs/tech/addon.md"
  - "docs/tech/dictionary.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
scope_paths:
  - "addon/BabelChat/*"
  - "addon/BabelChat/Data/*"
  - "tests/test_addon_*.py"
  - "tests/test_dict_coverage.py"
  - README.md
  - README_ru.md
  - README_es.md
  - store-description.md
  - "docs/tech/addon.md"
  - "docs/tech/dictionary.md"
  - "docs/user/faq.md"
  - "docs/user/faq_ru.md"
  - CHANGELOG.md
scope_tools: []
assurance_profiles: []
assurance_impact: null
depends_on: []
completed_at: "2026-12-06T22:02:29Z"
resolution: null
resolution_reason: null
tracker_refs: []
started_model_id: glm-5.4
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

Глосс словаря больше не дописывает в конец строки чата пары «термин = перевод». Известные термины лишь подкрашиваются цветом глосса, а перевод показывается вспывающей подсказкой при наведении (клик — запасной путь). Видимый текст строки не меняется, поэтому OCR на Forever читает исходную строку без примеси глосса.

## Acceptance Criteria

1. Видимый текст строки не меняется: после удаления вставленных кодов цвета и ссылки строка байт-в-байт равна исходной. 2. Каждый показанный термин (первые 3 различных, в порядке сообщения, каждое вхождение) обёрнут в |cff<цвет глосса>|Hbabel:<ключ>|h<термин>|h, и цвет, который охватывал термин, восстановлен после него. 3. Наведение или клик на термине в любом окне чата показывает подсказку с переводом и, если он отличается, с английской расшифровкой; уход курсора прячет подсказку. 4. /babel test печатает размеченную строку и по одной строке «термин = перевод» на каждый показанный термин. 5. НЕГАТИВНЫЙ СЛУЧАЙ: строка без совпадений, с выключенным словарём или с подавлением компаньоном возвращается байт-в-байт и не размечается; термин внутри ссылки предмета не размечается; чужая или неизвестная ссылка не показывает подсказку и не прячет чужую; более 3 различных терминов — размечены только первые 3. 6. Тесты lupa (Lua 5.1) зелёные; README аддона, оба TOC, 3 локали и описания в README/store-description обновлены.

## Plan

## Rollback

git checkout ocr-forever -- addon/BabelChat tests README.md README_ru.md README_es.md store-description.md (no commit is made before the owner's review); a player who dislikes the marks unticks the dictionary in /babel config

## Journal

- 2026-12-06T20:53:14Z [implementation] — Engine rewritten: TranslateChat marks up to 3 distinct terms as |cff<chatColor>|Hbabel:<key>|h<term>|h|r and restores the open colour chain; GlossEntries and LookupTerm added; new GlossTooltip.lua hooks ChatFrame_OnHyperlinkShow/Enter/Leave with per-frame fallback, installed from the Core.lua login handler; both TOCs list it; RunTest lists term = meaning under the marked line. Tests: test_addon_gloss_tooltip.py (26) and rewritten test_addon_dict_engine.py (63) green under lupa 5.1. Named-colour code end (colon, not next control char) was a real bug caught by the new tests.
- 2026-12-06T20:57:39Z [implementation] — AC evidence (pytest, lupa 5.1, review venv): AC1 visible text byte-exact — test_addon_dict_engine.py::test_a_marked_line_keeps_its_words_byte_for_byte, test_addon_dict_corpus.py::test_a_marked_line_still_reads_as_what_was_typed (x3, shipped dictionary: "no lock", "who need 123", "123"). AC2 — test_every_marked_term_is_wrapped_in_a_tint_and_a_link, test_a_mark_gives_back_the_colour_that_was_open_around_it, test_two_open_colours_are_given_back_in_order, test_a_named_colour_code_is_given_back_around_a_mark. AC3 — test_addon_gloss_tooltip.py (26 tests: hover, click, frame-script fallback, foreign and unknown links). AC4 — test_addon_commands.py::test_the_self_test_lists_each_marked_term_with_its_meaning, ::test_the_list_names_exactly_what_the_line_marks. AC5 negative — test_the_translation_is_nowhere_in_the_line, test_a_fourth_distinct_term_is_left_as_it_was_typed, test_nothing_inside_an_item_link_is_marked, test_a_link_that_is_not_ours_shows_nothing (x6), test_leaving_a_foreign_link_hides_nothing, test_a_disabled_dictionary_marks_nothing. AC6 docs — test_addon_toc_and_libs.py::test_no_document_still_sells_the_gloss_format_that_was_removed (20 docs) extended with the appended-list format, CHANGELOG excepted as history. Totals for the 9 addon/doc test files: 442 passed, 6 failed, none of the 6 from this task: 1 external (installed client 12.1.7 vs TOC 120100), 5 in test_documentation_facts.py reading the local generated CLAUDE.md (git-ignored; absent in the old worktree, so they skipped there). tausik verify #210 refused: test_dedupe needs tausik/gates.json baseline added to main in 4cf4320, which the branch (base feadee7) lacks; plus the fork's 5 in-flight app/ files are outside this task's scope. Not proven by tests: which handler the Forever client answers — live run.
- 2026-12-06T21:56:50Z [implementation] — AC verified: 1. [ok] test_addon_dict_engine.py::test_a_marked_line_keeps_its_words_byte_for_byte, test_addon_dict_corpus.py::test_a_marked_line_still_reads_as_what_was_typed (3 lines of the shipped dictionary). 2. [ok] test_every_marked_term_is_wrapped_in_a_tint_and_a_link, test_the_colour_that_was_open_around_a_mark_is_given_back. 3. [ok] test_addon_gloss_tooltip.py (26 tests: hover, click, frame-script fallback). 4. [ok] test_addon_commands.py::test_the_self_test_lists_each_marked_term_with_its_meaning. 5. [ok] test_the_translation_is_nowhere_in_the_line, test_a_fourth_distinct_term_is_left_as_it_was_typed, test_a_link_that_is_not_ours_shows_nothing, test_a_disabled_dictionary_marks_nothing. 6. [ok] 20 documents under test_no_document_still_sells_the_gloss_format_that_was_removed. Domain: which handler the Forever client answers is confirmed only in the live run. Committed in 90a9451 and cecc8ed.
