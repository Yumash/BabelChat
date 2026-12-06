"""What happens when the cursor reaches a marked term.

DictEngine tints each known term and wraps it in a link of the addon's own.
That link is the whole point of the mark, and everything about it lives in the
game: the handlers FrameXML calls for a hyperlink in a chat window, the tooltip
frame, the chat frames themselves. None of it exists under the test interpreter,
so each piece is a stand-in that records what was done to it.

What a green run here does not prove is that a given client calls the handlers
at all. Hover is hooked where the client has it, every chat frame is hooked
where it does not, and the click is hooked either way. Which of those a client
answers is confirmed in game.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("lupa", reason="lupa provides the Lua 5.1 runtime the addon needs")

from tests.lua_harness import AddonHarness  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ITEM_LINK = "item:245770::::::::90:62"

# The game, as far as this module sees it. Every handler FrameXML has for a chat
# hyperlink exists as an empty function, so `hooksecurefunc` can be hung on it.
GAME_STUBS = """
_tips = { hidden = 0, shown = 0 }
GameTooltip = {}
function GameTooltip:SetOwner(owner, point) self.owner, self.point = owner, point end
function GameTooltip:ClearLines() self.lines = {} end
function GameTooltip:AddLine(text, r, g, b)
    self.lines = self.lines or {}
    table.insert(self.lines, { text = text, r = r, g = g, b = b })
end
function GameTooltip:Show() _tips.shown = _tips.shown + 1 end
function GameTooltip:Hide() _tips.hidden = _tips.hidden + 1 end
UIParent = "UIParent"
LibStub = function() return nil end
function GameTooltip_SetDefaultAnchor(tooltip, owner) tooltip:SetOwner(owner, "ANCHOR_DEFAULT") end
_hooks = {}
hooksecurefunc = function(name, hook)
    _hooks[name] = _hooks[name] or {}
    table.insert(_hooks[name], hook)
end
ChatFrame_OnHyperlinkShow = function() end
ChatFrame_OnHyperlinkEnter = function() end
ChatFrame_OnHyperlinkLeave = function() end
ChatFrame1 = { scripts = {} }
function ChatFrame1:HookScript(kind, hook) self.scripts[kind] = hook end
"""

NO_HOVER_STUBS = GAME_STUBS.replace("ChatFrame_OnHyperlinkEnter = function() end\n", "").replace(
    "ChatFrame_OnHyperlinkLeave = function() end\n", ""
)

DICT = """
BabelChatDB.dict = {
    enabled = true, targetLocale = "ruRU", mode = "always", chatColor = "808080",
    settings = { showSocial = true },
}
BabelChatDB.companion = { enabled = false }
NUM_CHAT_WINDOWS = 1
"""


def tips(harness) -> dict:
    """What was done to the tooltip: its lines, and how often it was shown and hidden."""
    lua = harness.lua
    frame = lua.globals().GameTooltip
    count = lua.globals()._tips
    lines = [(row.text, row.r, row.g, row.b) for row in (frame.lines or lua.eval("{}")).values()]
    return {
        "lines": lines,
        "shown": count.shown,
        "hidden": count.hidden,
        "owner": frame.owner,
        "point": frame.point,
    }


def call(harness, handler: str, *args) -> None:
    """Run every hook this addon hung on a FrameXML handler, as the game would."""
    for hook in harness.lua.globals()._hooks[handler].values():
        hook(*args)


def hook_count(harness) -> int:
    return sum(len(list(hooks.values())) for hooks in harness.lua.globals()._hooks.values())


def frame(harness, name: str = "ChatFrame1"):
    return harness.lua.globals()[name]


def build(*, install: bool = True, handlers: bool = True) -> AddonHarness:
    """The engine and the tooltip over one term, "lock = Чернокнижник"."""
    harness = AddonHarness()
    lua = harness.lua
    harness.addon_table.SocialDict = lua.eval("{}")
    harness.addon_table.SocialDict.lock = lua.table_from({"enUS": "Warlock", "ruRU": "Чернокнижник"})
    harness.load("DictEngine.lua", "GlossTooltip.lua")
    # A client without hover handlers still has the one for a click, so only
    # those two are taken out of the game.
    harness.lua.execute(GAME_STUBS if handlers else NO_HOVER_STUBS)
    harness.lua.execute(DICT)
    harness.addon_table.InitLibBabble()
    harness.addon_table.RebuildMasterDict()
    if install:
        harness.addon_table.InstallGlossTooltip()
    return harness


# ── from the line to the meaning ─────────────────────────────────────────────


def test_the_link_in_a_marked_line_opens_its_meaning():
    """The whole chain as the game runs it: the filter marks a line, the player
    points at the mark, the handler fires with the link the mark carries."""
    harness = build()
    line, changed = harness.addon_table.TranslateChat("no lock")
    assert changed is True
    link = line.split("|H")[1].split("|h")[0]

    call(harness, "ChatFrame_OnHyperlinkEnter", frame(harness), link, "lock")

    assert tips(harness)["lines"][0][0] == "lock = Чернокнижник"


def test_nothing_is_hung_before_the_addon_is_installed():
    """The hooks are hung once, on login; a module that hooked at load would run
    before the saved variables exist."""
    harness = build(install=False)

    assert hook_count(harness) == 0
    assert len(list(harness.lua.globals()._hooks.keys())) == 0


# ── hover ────────────────────────────────────────────────────────────────────


def test_pointing_at_a_term_shows_it_beside_the_chat_window():
    harness = build()

    call(harness, "ChatFrame_OnHyperlinkEnter", frame(harness), "babel:lock", "lock")

    state = tips(harness)
    assert [line[0] for line in state["lines"]] == ["lock = Чернокнижник", "Warlock"]
    # The owner is the chat window itself, not the cursor or the screen.
    assert state["owner"] != "UIParent"
    assert state["owner"] is not None
    assert state["point"] == "ANCHOR_DEFAULT"
    assert state["shown"] == 1


def test_the_word_as_typed_is_the_one_shown():
    """The link carries a lower-cased key; the player wrote "Lock"."""
    harness = build()

    harness.addon_table.ShowGlossTooltip(frame(harness), "babel:lock", "frame", "Lock")

    assert tips(harness)["lines"][0][0] == "Lock = Чернокнижник"


def test_an_abbreviation_gets_its_english_under_the_translation():
    harness = build()
    harness.addon_table.SocialDict.lfm = harness.lua.table_from({"enUS": "Looking for more", "ruRU": "Ищу ещё"})
    harness.addon_table.RebuildMasterDict()

    harness.addon_table.ShowGlossTooltip(frame(harness), "babel:lfm", "frame", "lfm")

    lines = tips(harness)["lines"]
    assert lines[0] == ("lfm = Ищу ещё", None, None, None)
    assert lines[1] == ("Looking for more", 0.62, 0.62, 0.62)


def test_no_second_line_when_the_english_is_the_translation():
    """On an English client the translation IS the English cell."""
    harness = build()
    harness.lua.execute('BabelChatDB.dict.targetLocale = "enUS"')
    harness.addon_table.RebuildMasterDict()

    harness.addon_table.ShowGlossTooltip(frame(harness), "babel:lock", "frame", "lock")

    assert [line[0] for line in tips(harness)["lines"]] == ["lock = Warlock"]


def test_leaving_the_term_hides_the_tooltip():
    harness = build()
    call(harness, "ChatFrame_OnHyperlinkEnter", frame(harness), "babel:lock", "lock")

    call(harness, "ChatFrame_OnHyperlinkLeave")

    assert tips(harness)["hidden"] == 1


# ── links that are not ours ──────────────────────────────────────────────────


@pytest.mark.parametrize("link", [ITEM_LINK, "player:Tester-Realm", "spell:123", "babel:nosuchterm", "", 42])
def test_a_link_that_is_not_ours_shows_nothing(link):
    """An item under the cursor keeps its own tooltip. Touching the frame for a
    link that is not ours would clear it."""
    harness = build()

    shown = harness.addon_table.ShowGlossTooltip(frame(harness), link, "frame")

    state = tips(harness)
    assert shown is False
    assert state["shown"] == 0
    assert state["lines"] == []


def test_leaving_a_foreign_link_hides_nothing():
    """The negative half of "leaving hides": a tooltip the game showed is not
    ours to close."""
    harness = build()
    harness.lua.execute('GameTooltip:SetOwner("UIParent", "ANCHOR_CURSOR")')

    hidden = harness.addon_table.HideGlossTooltip()

    assert hidden is False
    assert tips(harness)["hidden"] == 0
    assert tips(harness)["point"] == "ANCHOR_CURSOR"


def test_a_term_the_dictionary_dropped_answers_nothing():
    """A category switched off after the line was written leaves marks on old
    lines, and those must fail quietly."""
    harness = build()
    harness.lua.execute("BabelChatDB.dict.settings.showSocial = false")
    harness.addon_table.RebuildMasterDict()

    assert harness.addon_table.ShowGlossTooltip(frame(harness), "babel:lock", "frame") is False


def test_a_key_that_only_looks_like_ours_is_not_ours():
    """The prefix has to start the link; "xbabel:lock" is somebody else's."""
    harness = build()

    assert harness.addon_table.ShowGlossTooltip(frame(harness), "xbabel:lock", "frame") is False


# ── click, where hover is missing ────────────────────────────────────────────


def test_clicking_a_term_shows_the_meaning_at_the_cursor():
    harness = build()

    call(harness, "ChatFrame_OnHyperlinkShow", frame(harness), "babel:lock")

    state = tips(harness)
    assert state["lines"][0][0] == "lock = Чернокнижник"
    assert state["point"] == "ANCHOR_CURSOR"
    assert state["shown"] == 1


def test_clicking_an_item_link_shows_nothing_of_ours():
    harness = build()

    call(harness, "ChatFrame_OnHyperlinkShow", frame(harness), ITEM_LINK)

    assert tips(harness)["shown"] == 0


# ── how the hooks are hung ───────────────────────────────────────────────────


def test_a_current_client_gets_hover_and_click_on_every_chat_window_at_once():
    """Hooking the FrameXML handler covers every chat window, including one the
    player opens after login."""
    harness = build()
    hooks = harness.lua.globals()._hooks

    assert sorted(hooks.keys()) == [
        "ChatFrame_OnHyperlinkEnter",
        "ChatFrame_OnHyperlinkLeave",
        "ChatFrame_OnHyperlinkShow",
    ]
    assert len(list(frame(harness).scripts.keys())) == 0


def test_installing_twice_hangs_no_hook_twice():
    harness = build()
    before = hook_count(harness)

    harness.addon_table.InstallGlossTooltip()

    assert hook_count(harness) == before == 3


def test_without_the_handlers_every_chat_frame_is_hooked_instead():
    """An older client has no FrameXML handlers to hook. The same two scripts go
    on each chat frame, and a frame that lacks the script type is skipped rather
    than taking the rest down with it."""
    harness = build(handlers=False)
    harness.lua.execute(
        """
        NUM_CHAT_WINDOWS = 3
        ChatFrame2 = { scripts = {} }
        function ChatFrame2:HookScript(kind, hook) error("unknown script type") end
        -- ChatFrame3 does not exist: the window list is longer than the frames
        """
    )
    harness.addon_table.InstallGlossTooltip()

    assert "OnHyperlinkEnter" in list(frame(harness).scripts.keys())
    assert "OnHyperlinkLeave" in list(frame(harness).scripts.keys())
    assert "ChatFrame_OnHyperlinkShow" in list(harness.lua.globals()._hooks.keys())


def test_the_frame_script_shows_and_hides_the_meaning():
    """The fallback path, end to end: the script hung on a chat frame answers
    the link with the same tooltip the handler would."""
    harness = build(install=False, handlers=False)
    harness.lua.execute("NUM_CHAT_WINDOWS = 1")
    harness.addon_table.InstallGlossTooltip()
    scripts = frame(harness).scripts

    scripts.OnHyperlinkEnter(frame(harness), "babel:lock", "lock")
    shown = tips(harness)["lines"][0][0]
    scripts.OnHyperlinkLeave(frame(harness))

    assert shown == "lock = Чернокнижник"
    assert tips(harness)["hidden"] == 1


def test_a_client_without_hooksecurefunc_is_left_alone():
    """Nothing to hang a hook on is no reason to stop the addon loading."""
    harness = build(install=False)
    harness.lua.execute("hooksecurefunc = nil")

    harness.addon_table.InstallGlossTooltip()

    assert hook_count(harness) == 0


def test_the_login_handler_is_where_the_tooltip_is_installed():
    """Hanging the hooks is only useful once it is done, and the one place that
    runs after the saved variables and the dictionary exist is the login handler
    in Core.lua — after the chat filter is registered, in the same handler."""
    core = (ROOT / "addon" / "BabelChat" / "Core.lua").read_text(encoding="utf-8")
    login = core[core.index('initFrame:SetScript("OnEvent"') :]

    assert "addonTable.InstallGlossTooltip()" in login


@pytest.mark.parametrize("name", ["BabelChat.toc", "BabelChat_Camelot.toc"])
def test_every_manifest_loads_the_tooltip_after_the_engine(name):
    """A manifest without the file loads an addon that marks terms and then
    answers nothing; one that loads it first raises on a nil lookup."""
    files = [
        line.strip()
        for line in (ROOT / "addon" / "BabelChat" / name).read_text(encoding="utf-8").splitlines()
        if line.strip().endswith(".lua")
    ]

    assert files.index("DictEngine.lua") < files.index("GlossTooltip.lua") < files.index("Core.lua")
