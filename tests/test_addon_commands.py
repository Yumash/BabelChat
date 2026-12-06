"""The things a player invokes by hand, run for real.

Splitting Core.lua moved the slash commands, the self test and the welcome frame
into Commands.lua and left `local L = addonTable.L` behind. Nothing failed to
parse, nothing failed to load, and the suite stayed green — but `/babel test`
and the Test button in the options panel both raised "attempt to index global
'L'" the moment a player pressed them.

A syntax check cannot see that, and neither can a static scan of an extraction
diff. Calling the entry points can.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

pytest.importorskip("lupa", reason="lupa provides the Lua 5.1 runtime the addon needs")

from tests.lua_harness import AddonHarness  # noqa: E402

ADDON_DIR = Path(__file__).resolve().parent.parent / "addon" / "BabelChat"

# The message /babel test runs, as Commands.lua writes it.
_SAMPLE = "LFM ICC HC 25m Need Tank and Healer"


def toc_lua_files() -> list[str]:
    """The addon's own files, in the order the TOC loads them."""
    listed = [
        line.strip().replace("\\", "/")
        for line in (ADDON_DIR / "BabelChat.toc").read_text(encoding="utf-8").splitlines()
        if line.strip().endswith(".lua")
    ]
    return [name for name in listed if not name.startswith("Libs/")]


@pytest.fixture
def addon():
    """Every first-party file loaded in TOC order, with the game stubbed."""
    harness = AddonHarness()
    lua = harness.lua
    lua.execute(
        """
        _printed = {}
        DEFAULT_CHAT_FRAME = { AddMessage = function(_, msg) table.insert(_printed, msg) end }
        SlashCmdList = {}
        strtrim = function(s) return (s:gsub("^%s*(.-)%s*$", "%1")) end
        UIParent = nil
        InterfaceOptionsFrame_OpenToCategory = function() end
        Settings = {
            RegisterCanvasLayoutCategory = function(_, title)
                return { ID = title, GetID = function(self) return self.ID end }
            end,
            RegisterAddOnCategory = function() end,
            OpenToCategory = function() end,
        }
        C_AddOns = { GetAddOnMetadata = function() return "3.4.0" end }
        -- A stand-in that answers to both shapes a frame is used in: `f:Method()`
        -- and `f.SubFrame:Method()`. Returning a plain function for every miss
        -- models the first and breaks on the second, which is how TitleBg —
        -- a field, not a method — brought this fixture down.
        local anything
        anything = setmetatable({}, {
            __index = function() return anything end,
            __call = function() return anything end,
            __newindex = function() end,
        })
        CreateFrame = function(_, name)
            local frame = setmetatable({
                name = name,
                GetName = function(self) return self.name end,
            }, {
                __index = function() return anything end,
            })
            if name then
                _G[name] = frame
                _G[name .. "Text"] = anything
            end
            return frame
        end
        setmetatable(_G, { __index = function(_, key)
            if type(key) == "string" and key:match("^UIDropDownMenu_") then
                return function() return {} end
            end
            return nil
        end })
        """
    )
    lua.globals().GetLocale = lambda: "ruRU"
    for name in toc_lua_files():
        harness.load(name)
    harness.addon_table.InitialiseSavedVariables()
    harness.addon_table.RebuildMasterDict()
    return harness


def printed(harness) -> list[str]:
    return [str(v) for v in harness.lua.globals()._printed.values()]


def run_slash(harness, argument: str) -> None:
    harness.lua.globals().SlashCmdList["BABELCHAT"](argument)


# ── the entry points a player can reach ──────────────────────────────────────


def test_the_self_test_reports_a_translation(addon):
    """`/babel test` and the Test button in the options panel both call this.
    It raised on a missing locale table after Core.lua was split."""
    addon.addon_table.RunTest()

    lines = printed(addon)
    assert lines, "the self test printed nothing"
    assert any("LFM" in line for line in lines), f"the sample message is missing: {lines}"


@pytest.mark.parametrize(
    "argument",
    ["", "help", "test", "on", "off", "companion", "buf", "poll on", "poll off", "log on", "log off", "nonsense"],
)
def test_every_slash_command_runs_without_raising(addon, argument):
    """Each of these reaches for the locale table, the saved variables or both.
    A missing upvalue shows up here and nowhere else."""
    run_slash(addon, argument)

    assert printed(addon), f"/babel {argument} printed nothing"


def test_the_config_panel_test_button_is_wired_to_the_self_test(addon):
    """The button and the slash command must reach the same code — the panel
    lives in a different file from the function it calls."""
    assert addon.addon_table.RunTest is not None
    addon.addon_table.CreateConfigUI()

    addon.addon_table.RunTest()

    assert any("LFM" in line for line in printed(addon))


def test_the_welcome_frame_can_be_shown(addon):
    """It moved in the same split and is reached from the load handler, which
    means a player only finds out it is broken on a fresh install."""
    addon.addon_table.ShowWelcomeFrame()


def test_turning_the_glossary_off_and_on_is_reported_to_the_player(addon):
    run_slash(addon, "off")
    assert addon.lua.globals().BabelChatDB.dict.enabled is False

    run_slash(addon, "on")
    assert addon.lua.globals().BabelChatDB.dict.enabled is True


# ── the self test has to name the real reason ────────────────────────────────


def test_the_self_test_shows_the_gloss_even_while_the_companion_is_running(addon):
    """It reported "no dictionary matches found" when the dictionary matched
    four terms and the addon was simply staying quiet because the companion app
    was running. The one moment a player is looking for an answer is the worst
    moment to name the wrong cause."""
    addon.lua.execute("BabelChatDB.companion.enabled = true")
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    lines = printed(addon)
    assert any("LFM = " in line for line in lines), f"the gloss was not shown: {lines}"
    assert not any("TEST_NO_MATCH" in line for line in lines)


def test_the_self_test_says_why_the_gloss_will_not_appear_in_chat(addon):
    """Showing it without explaining would be its own confusion: the player
    would go looking for it in chat and not find it."""
    addon.lua.execute("BabelChatDB.companion.enabled = true")
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    explained = addon.lua.globals().BabelChatDB and addon.addon_table.ShouldSuppressGloss()
    assert explained, "the fixture no longer suppresses, so this test proves nothing"
    lines = printed(addon)
    assert len(lines) == 3 + len(list(addon.addon_table.GlossEntries(_SAMPLE, True).values()))
    assert "/babel config" in lines[-1], "the reason comes last, under the list"


def test_the_self_test_stays_quiet_about_suppression_when_there_is_none(addon):
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    lines = printed(addon)
    assert len(lines) == 2 + 3, "the original, the result and one line per marked term"
    assert not any("/babel config" in line for line in lines), "nothing to explain when the companion is off"


def test_a_disabled_glossary_is_reported_as_disabled_not_as_no_match(addon):
    addon.lua.execute("BabelChatDB.dict.enabled = false")
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    assert len(printed(addon)) == 2


def test_ordinary_chat_still_stays_quiet_while_the_companion_runs(addon):
    """Forcing the gloss is for the test command only. If it leaked into the
    chat filter, both the addon and the overlay would answer every message."""
    addon.lua.execute("BabelChatDB.companion.enabled = true")

    _text, changed = addon.addon_table.TranslateChat("LFM ICC HC 25m Need Tank and Healer")

    assert bool(changed) is False


# ── what the self test lists under the line ─────────────────────────────────

_MARK = re.compile(r"\|Hbabel:([^|]*)\|h([^|]*)\|h")


def test_the_self_test_lists_each_marked_term_with_its_meaning(addon):
    """The meaning is no longer in the chat line, so a test command that printed
    only the line would show three tinted words and say nothing. One line per
    marked term spares the player the mouse."""
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    lines = printed(addon)
    assert "LFM = " in lines[2], lines
    assert "ICC = " in lines[3], lines
    assert "HC = " in lines[4], lines
    assert "|Hbabel:lfm|hLFM|h" in lines[1], "the printed line carries the marks"


def test_the_list_names_exactly_what_the_line_marks(addon):
    """The sample knows seven terms and the line marks three. A list of seven
    under a line that marks three would describe a different line — and it used
    to end in "· and 4 more", a count of what did not fit."""
    addon.lua.execute("_printed = {}")

    addon.addon_table.RunTest()

    lines = printed(addon)
    marked = [term for _key, term in _MARK.findall(lines[1])]
    # Each listed line is indented and carries the printer's name and colour.
    listed = [re.search(r"\s{4}(\S+) = ", line).group(1) for line in lines[2:]]
    assert marked == listed == ["LFM", "ICC", "HC"]


def test_the_marks_survive_a_missing_locale_table(addon):
    """DictEngine is loaded on its own in other tests, and reading the locale
    table at load time would take the whole gloss down for a word."""
    saved = addon.addon_table.L
    addon.addon_table.L = None
    try:
        text, changed = addon.addon_table.TranslateChat(_SAMPLE, True)
    finally:
        addon.addon_table.L = saved

    assert bool(changed) is True
    assert "|Hbabel:lfm|hLFM|h" in text
    assert text.endswith("25m Need Tank and Healer")


# ── the first thing a new player reads ───────────────────────────────────────


@pytest.mark.parametrize("locale", ["enUS", "ruRU", "esES"])
def test_the_welcome_popup_names_the_provider_a_player_can_actually_use(locale):
    """It advertised DeepL — whose free tier asks for a card — and Microsoft,
    which needs an Azure account, and named neither of the two that work without
    either. In Russian it steered players straight at the obstacle this release
    exists to get around, in the first thing they ever see."""
    harness = AddonHarness()
    harness.lua.globals().GetLocale = lambda: locale
    harness.load("Locales.lua")
    text = str(harness.addon_table.L["WELCOME_6"])

    assert "GigaChat" in text, text
    assert "MyMemory" in text, text
    assert text.index("MyMemory") < text.index("DeepL"), "the one needing no account should come first"


@pytest.mark.parametrize("locale", ["enUS", "ruRU", "esES"])
def test_the_welcome_popup_states_no_term_count(locale):
    """It said "380+" against 383, and the number moves whenever a term is
    added. A count in a popup earns nothing and goes stale by itself."""
    import re

    harness = AddonHarness()
    harness.lua.globals().GetLocale = lambda: locale
    harness.load("Locales.lua")

    def without_markup(text: str) -> str:
        # |cffd597ff is a colour code, not a number the reader sees.
        return re.sub(r"[|]c[0-9a-fA-F]{8}|[|]r", "", text)

    counted = [
        key
        for key in ("WELCOME_1", "WELCOME_2", "WELCOME_3", "WELCOME_4", "WELCOME_6")
        if re.search(r"\d{3}\+?", without_markup(str(harness.addon_table.L[key])))
    ]

    assert counted == [], f"{locale}: these state a term count: {counted}"


@pytest.mark.parametrize("argument", ["", "companion", "poll on", "log on", "config"])
def test_the_slash_commands_answer_in_the_players_language(addon, argument):
    """Half the /babel output was English literals while the other half went
    through the table, so a Russian player got a half-Russian help screen. The
    harness runs on ruRU."""
    import re

    addon.lua.execute("_printed = {}")
    run_slash(addon, argument)

    def readable(line: str) -> str:
        return re.sub(r"[|]c[0-9a-fA-F]{8}|[|]r|/babel[\w |]*", "", line)

    english = [
        line
        for line in printed(addon)
        if re.search(r"\b(?:enabled|disabled|Messages|Companion buffer|fallback|Toggle|available)\b", readable(line))
    ]

    assert english == [], f"/babel {argument} answers in English: {english}"
