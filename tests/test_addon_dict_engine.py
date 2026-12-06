"""The in-chat gloss: what it matches, in what order, and what it does to a line.

The engine's output was the project owner's headline complaint twice over. The
first shape put a second line under every message ("ty → Спасибо, ty →
Спасибо"), the second kept the line flat but appended a word list to it
("ty ty ty for the run  ty = Спасибо"). Either way a third of the dictionary —
ordinary words such as need, lock, summon — fired on most sentences a player
typed, and the screen-reading companion recognised the appended list as part of
the message.

Now a line keeps its text. A known term is tinted in the gloss colour and
wrapped in a link of the addon's own; the meaning is shown on hover (see
test_addon_gloss_tooltip.py). So the properties that matter are:

* the words of the message come back byte for byte,
* the translation is nowhere in the line,
* every marked term carries the key its tooltip needs.
"""

from __future__ import annotations

import re

import pytest

pytest.importorskip("lupa", reason="lupa provides the Lua 5.1 runtime the addon needs")

from tests.lua_harness import AddonHarness  # noqa: E402

TINT = "|cff808080|Hbabel:{key}|h{term}|h|r"

# What the engine inserts around a marked term whose line carries no colour of
# its own. The tint, the link and its closing |r are all ours; the term between
# them is the player's own text.
_MARK = re.compile(r"\|cff[0-9a-fA-F]{6}\|Hbabel:(?P<key>[^|]*)\|h(?P<term>[^|]*?)\|h\|r")


def build(dictionary: dict[str, str], *, babble: dict[str, str] | None = None, **db_overrides):
    """A harness with one synthetic category loaded and the engine rebuilt."""
    harness = AddonHarness()
    lua = harness.lua

    entries = lua.eval("{}")
    for term, translation in dictionary.items():
        entries[term] = lua.table_from({"enUS": translation})
    harness.addon_table.SocialDict = entries

    harness.load("DictEngine.lua")

    lua.execute(
        """
        BabelChatDB.dict = {
            enabled = true,
            targetLocale = "enUS",
            mode = "always",
            chatColor = "808080",
            settings = { showSocial = true, showZones = true, showSets = true },
        }
        BabelChatDB.companion = { enabled = false }
        """
    )
    for key, value in db_overrides.items():
        lua.globals().BabelChatDB.dict[key] = value

    _install_libbabble(harness, babble or {})
    harness.addon_table.InitLibBabble()
    harness.addon_table.RebuildMasterDict()
    return harness


def _install_libbabble(harness, zones: dict[str, str]) -> None:
    """A LibStub that answers the way the real one does.

    The engine asks LibStub for the library, asks the library for its unstrict
    lookup table, and indexes that. Stubbing LibStub to return nil — which the
    fixture used to do — leaves the index empty, so every babble test passed by
    exercising nothing at all.
    """
    lua = harness.lua
    table = lua.eval("{}")
    for english, localised in zones.items():
        table[english] = localised
    harness.lua.globals()._babble_zones = table
    lua.execute(
        """
        local library = {
            GetUnstrictLookupTable = function() return _babble_zones end,
        }
        LibStub = function(name, silent)
            if name == "LibBabble-SubZone-3.0" then return library end
            if silent then return nil end
            return nil
        end
        """
    )


def gloss(harness, text: str) -> tuple[str, bool]:
    result, changed = harness.addon_table.TranslateChat(text)
    return result, bool(changed)


def marks(text: str) -> list[tuple[str, str]]:
    """Every marked term in a rendered line, as (dictionary key, term as written)."""
    return [(match.group("key"), match.group("term")) for match in _MARK.finditer(text)]


def plain(text: str) -> str:
    """A rendered line with the engine's marks removed, in the case where the
    message itself carries no colour codes: what a reader, and a screen reader,
    sees."""
    return _MARK.sub(lambda match: match.group("term"), text)


def entries(harness, text: str) -> list[tuple[str, str]]:
    """GlossEntries as (term, cell) pairs."""
    result = harness.addon_table.GlossEntries(text)
    if result is None:
        return []
    return [(row.term, row.cell) for row in result.values()]


# ── what a marked line is ────────────────────────────────────────────────────


def test_a_marked_line_keeps_its_words_byte_for_byte():
    """The appended list was recognised — and translated — by the screen-reading
    companion as part of the message. Nothing may be added to the line."""
    message = "ty ty ty for the run"

    text, _ = gloss(build({"ty": "спасибо"}), message)

    assert plain(text) == message
    assert "\n" not in text


def test_the_translation_is_nowhere_in_the_line():
    """The negative half of the line above: a line that keeps its words but
    still shows the meaning has solved nothing."""
    h = build({"ty": "Спасибо/спс", "wts": "Продам"})

    text, _ = gloss(h, "wts ty")

    assert "Спасибо" not in text
    assert "спс" not in text
    assert "Продам" not in text
    assert " = " not in text


def test_every_marked_term_is_wrapped_in_a_tint_and_a_link():
    h = build({"ty": "спасибо"})

    text, changed = gloss(h, "ty")

    assert changed is True
    assert text == TINT.format(key="ty", term="ty")


def test_the_term_keeps_its_case_and_the_link_carries_the_lower_case_key():
    """The dictionary is keyed in lower case; the tooltip looks the key up, and
    the player reads the word as it was typed."""
    text, _ = gloss(build({"lfm": "looking for more"}), "LFM tank")

    assert marks(text) == [("lfm", "LFM")]


def test_a_repeated_term_is_marked_wherever_it_appears():
    """Each occurrence is a place the cursor can be. "ty ty ty" is still one
    term as far as the count of marked terms goes."""
    h = build({"ty": "спасибо"})

    text, _ = gloss(h, "ty ty ty for the run")

    assert text.count("|Hbabel:ty|h") == 3
    assert len(entries(h, "ty ty ty for the run")) == 1


def test_the_tint_is_the_colour_the_player_chose():
    text, _ = gloss(build({"ty": "спасибо"}, chatColor="00ff00"), "ty")

    assert text.startswith("|cff00ff00|Hbabel:ty|h")


def test_a_term_at_either_end_of_the_line_is_marked_whole():
    text, _ = gloss(build({"ty": "спасибо", "inv": "инвайт"}), "inv, ty")

    assert plain(text) == "inv, ty"
    assert marks(text) == [("inv", "inv"), ("ty", "ty")]


# ── the colour the message already had ───────────────────────────────────────


def test_a_mark_gives_back_the_colour_that_was_open_around_it():
    """The mark closes with |r. Without putting the enclosing code back, every
    coloured message — a yell, a channel name — went grey after its first
    marked word."""
    text, _ = gloss(build({"ty": "спасибо"}), "|cffFFFF00 ty and more")

    assert text == "|cffFFFF00 " + TINT.format(key="ty", term="ty") + "|cffFFFF00 and more"


def test_two_open_colours_are_given_back_in_order():
    message = "|cffFFFF00a |cff00FF00 ty b c"

    text, _ = gloss(build({"ty": "спасибо"}), message)

    assert text == "|cffFFFF00a |cff00FF00 " + TINT.format(key="ty", term="ty") + "|cffFFFF00|cff00FF00 b c"


def test_a_closed_colour_is_not_given_back():
    message = "|cffFFFF00a|r ty"

    text, _ = gloss(build({"ty": "спасибо"}), message)

    assert text == "|cffFFFF00a|r " + TINT.format(key="ty", term="ty")


def test_a_named_colour_code_is_given_back_around_a_mark():
    """|cnNAME: has no fixed length, and ends at its colon: read to the next
    control character instead, and a line that never closes the colour gets the
    rest of itself written back after the mark."""
    text, _ = gloss(build({"ty": "спасибо"}), "|cnRED_FONT_COLOR:warn ty now")

    assert text == "|cnRED_FONT_COLOR:warn " + TINT.format(key="ty", term="ty") + "|cnRED_FONT_COLOR: now"


# ── how many terms one line marks ────────────────────────────────────────────


def test_only_the_first_three_distinct_terms_are_marked():
    """Which three matters: they are the three the message says first, so a
    reader meets them in order."""
    h = build({"a": "1", "b": "2", "c": "3", "d": "4", "e": "5"})

    text, _ = gloss(h, "e d c b a")

    assert [key for key, _ in marks(text)] == ["e", "d", "c"]
    assert entries(h, "e d c b a") == [("e", "5"), ("d", "4"), ("c", "3")]


def test_a_fourth_distinct_term_is_left_as_it_was_typed():
    """The negative half: marking every known word is the word list again, in
    colour. "d c b a": d, c and b are the three, and "a" is left alone."""
    text, _ = gloss(build({"a": "1", "b": "2", "c": "3", "d": "4"}), "d c b a")

    assert plain(text) == "d c b a"
    assert [key for key, _ in marks(text)] == ["d", "c", "b"]


def test_a_repeated_term_after_three_others_is_still_marked():
    """It is one of the three, not a fourth: "a b c a" marks a twice."""
    text, _ = gloss(build({"a": "1", "b": "2", "c": "3", "d": "4"}), "a b c d a")

    assert [key for key, _ in marks(text)] == ["a", "b", "c", "a"]


# ── what the tooltip is told ─────────────────────────────────────────────────


def test_the_link_resolves_to_the_translation():
    h = build({"lock": "Чернокнижник"})

    meaning = h.addon_table.LookupTerm("lock")

    assert meaning.cell == "Чернокнижник"


def test_an_alternatives_list_is_kept_whole_for_the_tooltip():
    """Cut at the first "/", "Инвайт/пригласи" lost half of what the data says.
    A tooltip has room for both."""
    meaning = build({"inv": "Инвайт/пригласи"}).addon_table.LookupTerm("inv")

    assert meaning.cell == "Инвайт/пригласи"


def test_the_english_spells_an_abbreviation_out_for_the_tooltip():
    """On a Russian client "lfm" reads "Ищу ещё", and the English under it says
    what was abbreviated."""
    h = build({})
    h.addon_table.SocialDict.lfm = h.lua.table_from({"enUS": "Looking for more", "ruRU": "Ищу ещё"})
    h.lua.execute('BabelChatDB.dict.targetLocale = "ruRU"')
    h.addon_table.RebuildMasterDict()

    meaning = h.addon_table.LookupTerm("LFM")

    assert meaning.key == "lfm"
    assert meaning.cell == "Ищу ещё"
    assert meaning.english == "Looking for more"


@pytest.mark.parametrize("dictionary", [{"lock": "Warlock"}, {"lock": "lock"}])
def test_no_english_line_when_it_only_repeats_the_term(dictionary):
    """ ""Warlock" under "lock = Warlock" explains nothing."""
    meaning = build(dictionary).addon_table.LookupTerm("lock")

    assert meaning.english is None


def test_a_term_the_dictionary_no_longer_has_resolves_to_nothing():
    """A category can be switched off after the line was written."""
    assert build({"lock": "Warlock"}).addon_table.LookupTerm("paladin") is None


def test_a_term_accented_differently_is_resolved_the_same_way():
    """The lookup folds case in Cyrillic too, so "Спс" written with a capital
    finds the key "спс"."""
    meaning = build({"спс": "thanks"}).addon_table.LookupTerm("Спс")

    assert meaning.cell == "thanks"


def test_the_entries_follow_the_order_of_the_message():
    """They followed the order of the dictionary's hash traversal, so the gloss
    read in a different order from the sentence above it."""
    h = build({"wts": "продаю", "bis": "лучшее в слоте", "ty": "спасибо"})

    assert [term for term, _ in entries(h, "ty for the wts bis")] == ["ty", "wts", "bis"]


# ── word boundaries ──────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("term", "message"),
    [
        ("sec", "wait a second"),
        ("ez", "I need to freeze the boss"),
        ("on it", "money on itself"),
        ("gg", "the logging is broken"),
    ],
)
def test_a_term_inside_a_longer_word_is_not_matched(term, message):
    text, changed = gloss(build({term: "TRANSLATED"}), message)

    assert changed is False, f"{term!r} matched inside {message!r}"
    assert text == message


def test_a_term_next_to_punctuation_is_still_marked():
    text, changed = gloss(build({"ty": "спасибо"}), "ty, that was great")

    assert changed is True
    assert marks(text) == [("ty", "ty")]


def test_a_cyrillic_term_is_not_matched_inside_a_longer_cyrillic_word():
    """Lua patterns are byte-based and %w is ASCII-only, so a naive boundary
    check treats every Cyrillic byte as a separator."""
    _text, changed = gloss(build({"да": "yes"}), "надо подождать")

    assert changed is False


# ── multi-word phrases ───────────────────────────────────────────────────────


def test_a_phrase_is_marked_as_a_whole():
    text, changed = gloss(build({"raid finder": "поиск рейда"}), "queue for raid finder now")

    assert changed is True
    assert marks(text) == [("raid finder", "raid finder")]


def test_the_longer_phrase_wins_at_the_same_position():
    text, _ = gloss(build({"raid": "рейд", "raid finder": "поиск рейда"}), "raid finder")

    assert marks(text) == [("raid finder", "raid finder")]


# ── links and colour codes ───────────────────────────────────────────────────


def test_nothing_inside_an_item_link_is_marked():
    link = "|cffa335ee|Hitem:245770::::::::90:62|h[Ring of Power]|h|r"

    text, changed = gloss(build({"ring": "кольцо"}), f"wts {link}")

    assert changed is False
    assert text == f"wts {link}"


def test_a_mark_after_an_item_link_gives_back_no_colour():
    """The link's own |r closed its colour; the text after it was default, and
    still is."""
    link = "|cffa335ee|Hitem:245770::::::::90:62|h[Ring of Power]|h|r"

    text, _ = gloss(build({"ty": "спасибо"}), f"{link} ty")

    assert text == link + " " + TINT.format(key="ty", term="ty")


def test_a_named_colour_code_does_not_swallow_the_rest_of_the_line():
    """The old range finder looked for the closing |r ten characters in, which
    is right for |cffRRGGBB and wrong for the named form — so everything after
    a short block was treated as inside it and never matched."""
    _text, changed = gloss(build({"ty": "спасибо"}), "|cnRED_FONT_COLOR:warning|r ty")

    assert changed is True, "a term after a named colour block must still be marked"


def test_a_message_that_is_only_a_link_is_returned_untouched():
    link = "|cffa335ee|Hitem:1::::::::90:62|h[Ring]|h|r"

    text, changed = gloss(build({"ring": "кольцо"}), link)

    assert changed is False
    assert text == link


# ── nothing to say ───────────────────────────────────────────────────────────


def test_a_message_with_no_matches_comes_back_byte_for_byte():
    message = "nothing here matches anything"

    text, changed = gloss(build({"ty": "спасибо"}), message)

    assert changed is False
    assert text == message


def test_a_non_string_does_not_raise():
    _text, changed = gloss(build({"ty": "спасибо"}), 42)

    assert changed is False


# ── who speaks: the addon or the overlay ─────────────────────────────────────


def test_the_marks_stay_out_when_the_companion_is_set_up():
    """Both were printing an answer for the same message: tints and tooltips in
    chat, a full sentence in the overlay."""
    h = build({"ty": "спасибо"}, mode="auto")
    h.lua.execute("BabelChatDB.companion.enabled = true")

    _text, changed = gloss(h, "ty")

    assert changed is False
    assert entries(h, "ty") == []


def test_the_marks_appear_when_the_companion_is_not_set_up():
    text, changed = gloss(build({"ty": "спасибо"}, mode="auto"), "ty")

    assert changed is True


def test_always_overrides_the_companion():
    h = build({"ty": "спасибо"}, mode="always")
    h.lua.execute("BabelChatDB.companion.enabled = true")

    _text, changed = gloss(h, "ty")

    assert changed is True


def test_the_mode_defaults_to_auto_when_the_saved_config_predates_it():
    h = build({"ty": "спасибо"})
    h.lua.execute("BabelChatDB.dict.mode = nil; BabelChatDB.companion.enabled = true")

    _text, changed = gloss(h, "ty")

    assert changed is False, "an older config must not start double-printing"


def test_a_disabled_dictionary_marks_nothing():
    message = "ty"

    text, changed = gloss(build({"ty": "спасибо"}, enabled=False), message)

    assert changed is False
    assert text == message


# ── the punctuation a Russian message is actually written with ───────────────


@pytest.mark.parametrize(
    "message",
    [
        "«спс» за помощь",
        "спс — очень выручил",
        "спс… побежал",
        "спс за инвайт",  # a non-breaking space, which Word and Discord insert
        "(спс)",
        "спс!",
        "…спс",
    ],
)
def test_a_term_wrapped_in_russian_punctuation_is_still_marked(message):
    """Word boundaries were decided one byte at a time, and every byte above 127
    counted as a letter. Guillemets, the em dash, the ellipsis and the
    non-breaking space are all multi-byte, so each of them glued itself to the
    word and the term stopped matching — on exactly the punctuation a Russian
    player types."""
    text, changed = gloss(build({"спс": "thanks"}), message)

    assert changed is True, f"nothing matched in {message!r}"
    assert plain(text) == message


def test_a_capitalised_russian_term_matches_its_lower_case_key():
    """Lua's string.lower is ASCII-only, so "Спс" never met the key "спс" — and
    a message starts with a capital letter."""
    text, changed = gloss(build({"спс": "thanks"}), "Спс за помощь")

    assert changed is True
    assert marks(text) == [("спс", "Спс")]


# Р is the first letter whose lower case crosses into a different UTF-8 lead
# byte, so a fold that stops one code short of it looks right everywhere else.
@pytest.mark.parametrize("word", ["Ёлка", "Ярость", "Отряд", "Рейд", "Победа", "Ясно"])
def test_the_whole_cyrillic_alphabet_folds(word):
    """Р-Я cross into a different UTF-8 lead byte and Ё sits outside the block
    altogether, so a fold that only handles А-П works for half the alphabet."""
    text, changed = gloss(build({word.lower(): "TRANSLATED"}), f"{word} тут")

    assert changed is True
    assert marks(text) == [(word.lower(), word)]


def test_punctuation_does_not_make_a_term_match_inside_a_word():
    """Trimming must not go so far that boundaries stop being checked."""
    _text, changed = gloss(build({"да": "yes"}), "«надо» подождать")

    assert changed is False


def test_a_phrase_wrapped_in_punctuation_is_not_downgraded_to_its_first_word():
    """Phrases were looked up on the raw token, so "«raid finder»" missed the
    phrase and fell through to the single word — glossing "raid", which is a
    shorter answer and the wrong one."""
    text, _ = gloss(build({"raid": "рейд", "raid finder": "поиск рейда"}), "«raid finder» сейчас")

    assert marks(text) == [("raid finder", "raid finder")]


# ── zone and item-set names from LibBabble ───────────────────────────────────


def test_a_zone_name_is_marked_and_resolves_from_the_babble_table():
    """LibBabble is where every localised zone and item-set name comes from, and
    it had no coverage at all: the fixture stubbed LibStub to return nil, so the
    index the tests appeared to exercise was always empty."""
    h = build({}, babble={"Elwynn Forest": "Элвиннский лес"})

    text, changed = gloss(h, "meet me in Elwynn Forest")

    assert changed is True
    assert plain(text) == "meet me in Elwynn Forest"
    assert marks(text) == [("elwynn forest", "Elwynn Forest")]
    assert h.addon_table.LookupTerm("elwynn forest").cell == "Элвиннский лес"


def test_a_babble_entry_that_translates_to_itself_is_not_shown():
    """A partially localised table returns English for the entries nobody got
    to, and "Elwynn Forest = Elwynn Forest" is noise."""
    _text, changed = gloss(build({}, babble={"Stormwind City": "Stormwind City"}), "heading to Stormwind City")

    assert changed is False


def test_a_very_short_babble_entry_is_not_indexed():
    """Two- and three-letter zone names collide with ordinary words far more
    often than they help."""
    _text, changed = gloss(build({}, babble={"Orb": "Сфера"}), "grab the Orb")

    assert changed is False


def test_the_longest_babble_name_wins_at_the_same_position():
    text, _ = gloss(
        build({}, babble={"Elwynn Forest": "Элвиннский лес", "Elwynn Forest Mine": "Шахта Элвиннского леса"}),
        "at Elwynn Forest Mine",
    )

    assert marks(text) == [("elwynn forest mine", "Elwynn Forest Mine")]


def test_a_babble_name_is_still_matched_on_a_word_boundary():
    _text, changed = gloss(build({}, babble={"Elwynn Forest": "Элвиннский лес"}), "NotElwynn Forest")

    assert changed is False


def test_the_dictionary_and_the_babble_table_can_both_speak():
    text, _ = gloss(
        build({"ty": "спасибо"}, babble={"Elwynn Forest": "Элвиннский лес"}), "ty for the run to Elwynn Forest"
    )

    assert marks(text) == [("ty", "ty"), ("elwynn forest", "Elwynn Forest")]
