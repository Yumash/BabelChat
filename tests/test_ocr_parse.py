"""On-screen chat recovery: classification, line grouping, wrap joining, diffing.

The screen source sees only rendered text, so these tests pin the three things
that have to come out right for it to be usable: a recognised line becomes the
same log line the addon path would have produced, a wrapped message is read as
one message, and a frame that merely re-shows the chat reports nothing new.
"""

from __future__ import annotations

import pytest

from app.ocr_parse import (
    ChatDiffer,
    boxes_to_lines,
    classify_line,
    frame_from_lines,
    normalise_key,
)
from app.parser import Channel, parse_line

# ── classification ───────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("line", "token", "author", "text"),
    [
        ("[Guild] Thrall: anyone up for keys?", "GUILD", "Thrall", "anyone up for keys?"),
        ("[Party] Артас: Привет всем", "PARTY", "Артас", "Привет всем"),
        ("[Party Leader] Jaina: pull in 5", "PARTY_LEADER", "Jaina", "pull in 5"),
        ("[Raid] Name-Realm: ready", "RAID", "Name-Realm", "ready"),
        ("[Гильдия] Вася: рейд в 20:00", "GUILD", "Вася", "рейд в 20:00"),
        ("[Hermandad] Pepe: hola", "GUILD", "Pepe", "hola"),
        ("[Instance] Bob: go", "INSTANCE_CHAT", "Bob", "go"),
        ("Sylvanas whispers: you free?", "WHISPER", "Sylvanas", "you free?"),
        ("Вася шепчет: привет", "WHISPER", "Вася", "привет"),
        ("To Thrall: on my way", "WHISPER_INFORM", "Thrall", "on my way"),
        ("Кому Вася: иду", "WHISPER_INFORM", "Вася", "иду"),
        ("Thrall says: hello there", "SAY", "Thrall", "hello there"),
        ("Thrall yells: LOK'TAR", "YELL", "Thrall", "LOK'TAR"),
    ],
)
def test_recognised_lines(line: str, token: str, author: str, text: str) -> None:
    msg = classify_line(line)
    assert msg is not None
    assert (msg.token, msg.author, msg.text) == (token, author, text)


def test_a_clock_in_front_is_ignored() -> None:
    plain = classify_line("[Guild] Thrall: hi")
    for prefix in ("[12:34] ", "12:34:56 ", "[12:34 PM] "):
        stamped = classify_line(prefix + "[Guild] Thrall: hi")
        assert stamped == plain


def test_ocr_reading_the_colon_as_a_semicolon_still_parses() -> None:
    msg = classify_line("[Guild] Thrall; anyone up")
    assert msg is not None and msg.author == "Thrall" and msg.text == "anyone up"


@pytest.mark.parametrize(
    "line",
    [
        "",
        "You receive loot: [Thunderfury, Blessed Blade]",
        "Thrall has come online.",
        "A word: this is not a whisper",  # "A" is only a lead when bracketed
        "High King Anduin says: For the Alliance",  # NPC names have spaces
        "just some text with no structure",
    ],
)
def test_lines_that_are_not_player_chat_are_not_messages(line: str) -> None:
    assert classify_line(line) is None


def test_text_that_is_not_chat_stays_in_the_frame_without_becoming_a_message() -> None:
    """Text is rendered in the chat frame for reasons other than chat: loot, quest
    and other system lines in a language the hint list does not know, or a format
    the reader cannot read. None of it may go for translation as a Custom message
    from an unknown author, and all of it must stay in the frame, because the next
    frame is compared against it."""
    frame = frame_from_lines(["A message in an unfamiliar client format"])
    assert len(frame) == 1
    assert frame[0].msg is None
    assert frame[0].text == "A message in an unfamiliar client format"
    assert frame[0].key == normalise_key("A message in an unfamiliar client format")


def test_text_that_is_not_chat_is_not_delivered_by_the_frame_differ() -> None:
    differ = ChatDiffer()
    first = frame_from_lines(["first visible line"])
    second = frame_from_lines(["first visible line", "second visible line"])
    assert differ.update(first) == []  # initial frame is the history baseline
    assert differ.update(second) == []


def test_a_chat_line_after_text_that_is_not_chat_is_delivered_on_its_own() -> None:
    differ = ChatDiffer()
    differ.update(frame_from_lines(["Mount up!", "12 gold"]))
    new_messages = differ.update(frame_from_lines(["12 gold", "[Party] Jaina: pull in 5"]))
    assert [(m.token, m.author, m.text) for m in new_messages] == [("PARTY", "Jaina", "pull in 5")]


def test_the_overlays_own_rows_are_never_read_back_as_chat() -> None:
    """If the capture region overlaps the overlay, its rows must be ignored."""
    assert classify_line("[G] Thrall: anyone up for keys?  →  кто-нибудь за ключи?") is None
    game = "[22:19:57] [R] [Bran-TarrenMill]: need a tank"
    captured = frame_from_lines([game, "22:20 [R] Ren: anyone?", "   → есть кто?"])
    assert [entry.text for entry in captured] == [game]


# ── public channels use the shared classifier ────────────────────────────────


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("[2. Trade - Orgrimmar] Vasya: WTS crest", Channel.TRADE),
        ("[1. General - Durotar] Bob: anyone?", Channel.GENERAL),
        ("[4. LookingForGroup] Bob: LFM m+", Channel.LOOKING_FOR_GROUP),
        ("[2. Торговля - Оргриммар] Вася: продам", Channel.TRADE),
        ("[5. mychannel] Bob: hi", Channel.CUSTOM),
    ],
)
def test_public_channels_land_where_the_addon_path_would_put_them(line: str, expected: Channel) -> None:
    msg = classify_line(line)
    assert msg is not None
    parsed = parse_line(msg.to_log_line() or "")
    assert parsed is not None and parsed.channel == expected


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("[Ġuild] Bob: gg", Channel.GUILD),  # a stray mark on a Latin letter
        ("[Gulld] Bob: gg", Channel.GUILD),  # l read for i
        ("[Pa rty] Bob: gg", Channel.PARTY),  # a space OCR put inside the word
        ("[Pxxty] Bob: gg", Channel.CUSTOM),  # too far gone to guess at
        ("[2. Trode - Orgrimmar] Bob: WTS", Channel.TRADE),
        ("[2. Genaral - Durotar] Bob: hi", Channel.GENERAL),
    ],
)
def test_a_misread_channel_tag_snaps_to_the_nearest_known_name(line: str, expected: Channel) -> None:
    msg = classify_line(line)
    assert msg is not None
    parsed = parse_line(msg.to_log_line() or "")
    assert parsed is not None and parsed.channel == expected


@pytest.mark.parametrize("name", ["TradeHub", "my trade channel", "GeneralChat", "lfg-wow"])
def test_a_player_made_channel_is_custom_even_when_named_like_a_builtin(name: str) -> None:
    """The addon path settled this: only the built-in channels are Trade/General/...

    A channel someone created called "TradeHub" must not land in Trade, which the
    user may have switched on, because a word in its name matched.
    """
    msg = classify_line(f"[5. {name}] Bob: hi")
    assert msg is not None
    parsed = parse_line(msg.to_log_line() or "")
    assert parsed is not None and parsed.channel == Channel.CUSTOM


def test_cyrillic_is_not_damaged_by_the_diacritic_cleanup() -> None:
    """ "й" is a base letter plus a mark; stripping marks naively would change the word."""
    msg = classify_line("[1. Общий - Дуротар] Вася: привет")
    assert msg is not None
    parsed = parse_line(msg.to_log_line() or "")
    assert parsed is not None and parsed.channel == Channel.GENERAL


@pytest.mark.parametrize(
    ("line", "channel", "author", "text"),
    [
        ("[Guild] Thrall: hi", Channel.GUILD, "Thrall", "hi"),
        ("Sylvanas whispers: yo", Channel.WHISPER_FROM, "Sylvanas", "yo"),
        ("To Thrall: yo", Channel.WHISPER_TO, "Thrall", "yo"),
        ("Thrall says: yo", Channel.SAY, "Thrall", "yo"),
        ("[Party] Артас: Привет", Channel.PARTY, "Артас", "Привет"),
    ],
)
def test_every_recognised_line_round_trips_through_the_real_parser(
    line: str, channel: Channel, author: str, text: str
) -> None:
    msg = classify_line(line)
    assert msg is not None
    parsed = parse_line(msg.to_log_line() or "")
    assert parsed is not None
    assert (parsed.channel, parsed.author, parsed.text) == (channel, author, text)


# ── boxes -> lines ───────────────────────────────────────────────────────────


def _box(x0: float, y0: float, x1: float, y1: float, text: str, conf: float = 0.95):
    return (x0, y0, x1, y1, text, conf)


def test_boxes_on_one_line_are_joined_left_to_right() -> None:
    boxes = [
        _box(120, 0, 300, 14, "Thrall: hi"),
        _box(0, 1, 100, 15, "[Guild]"),
        _box(0, 20, 200, 34, "second line"),
    ]
    assert boxes_to_lines(boxes) == ["[Guild] Thrall: hi", "second line"]


def test_low_confidence_boxes_are_dropped() -> None:
    boxes = [_box(0, 0, 100, 14, "real text"), _box(0, 20, 100, 34, "noise", conf=0.1)]
    assert boxes_to_lines(boxes) == ["real text"]


def test_a_vertical_column_of_badges_does_not_contaminate_the_middle_row() -> None:
    boxes = [
        _box(0, 0, 12, 72, "RRRR"),
        _box(20, 0, 200, 17, "[90:Bran-Tar:2]: first"),
        _box(20, 20, 200, 37, "[90:Ren-Def:3]: second"),
        _box(20, 40, 200, 57, "[90:Stiv-Bur:2]: third"),
    ]
    assert boxes_to_lines(boxes) == [
        "[90:Bran-Tar:2]: first",
        "[90:Ren-Def:3]: second",
        "[90:Stiv-Bur:2]: third",
    ]


def test_no_boxes_no_lines() -> None:
    assert boxes_to_lines([]) == []


# ── wrapped lines ────────────────────────────────────────────────────────────


def test_a_wrapped_message_is_one_entry() -> None:
    frame = frame_from_lines(
        [
            "[Guild] Thrall: this is a long message that the chat frame",
            "had to wrap onto a second line",
            "[Guild] Jaina: short",
        ]
    )
    assert len(frame) == 2
    assert frame[0].msg is not None
    assert frame[0].msg.text == "this is a long message that the chat frame had to wrap onto a second line"
    assert frame[1].msg is not None and frame[1].msg.author == "Jaina"


def test_retail_raid_headers_survive_ocr_row_merging_and_tag_loss() -> None:
    frame = frame_from_lines(
        [
            "[22:19:57] [Bran-TarrenMill: dying from tank mechanics at 20:00",
            "on the next pull [22:20:32] RRRRR [90:Ren-Def:3]: anyone? "
            "22:20:35][Rj [90:Stiv-Bur:2]: why do you need a trinket?",
        ]
    )
    assert [(entry.msg.token, entry.msg.author, entry.msg.text) for entry in frame if entry.msg] == [
        ("CHANNEL:0:OCR", "Bran-TarrenMill", "dying from tank mechanics at 20:00 on the next pull"),
        ("RAID", "Ren-Def", "anyone?"),
        ("RAID", "Stiv-Bur", "why do you need a trinket?"),
    ]


def test_retail_rereads_are_ignored_but_the_same_message_at_a_new_time_is_new() -> None:
    differ = ChatDiffer()
    before = "[22:20:32] [R] [90:Ren-Def:3]: anyone?"
    reread = "22:20:32 [90:Ren-Def:3]: anyone?"
    repeat = "[22:20:47] [R] [90:Ren-Def:3]: anyone?"
    differ.update(frame_from_lines([before]))
    assert differ.update(frame_from_lines([reread])) == []
    assert [message.text for message in differ.update(frame_from_lines([reread, repeat]))] == ["anyone?"]
    assert differ.update(frame_from_lines([before, repeat])) == []
    assert [message.text for message in differ.update(frame_from_lines([repeat.replace("20:47", "21:07")]))] == [
        "anyone?"
    ]


def test_retail_recovers_ocr_damaged_inline_headers_even_without_a_clock() -> None:
    frame = frame_from_lines(
        [
            "[22:27:30] [90:Bran-Tar:2]: ready for 20:00 "
            "22:27.53 90: Syne-Sto:2]: can u sum me? "
            "22:30:001 [90:Bran-Tar:2]: haa haa RRRRRRRRRRR [90:Ren-Def:3]: thanks",
        ]
    )
    assert [(entry.stamp, entry.msg.author, entry.msg.text) for entry in frame if entry.msg] == [
        ("22:27:30", "Bran-Tar", "ready for 20:00"),
        ("22:27:53", "Syne-Sto", "can u sum me?"),
        ("22:30:00", "Bran-Tar", "haa haa"),
        (None, "Ren-Def", "thanks"),
    ]
    parsed = parse_line(frame[1].msg.to_log_line() or "")
    assert parsed is not None and parsed.timestamp.endswith("22:27:53.000")


def test_retail_does_not_replay_a_row_which_disappeared_inside_an_overlap() -> None:
    d = ChatDiffer()
    original = "22:30:00 [90:Ren-Def:3]: any healers?"
    new = "22:30:02 [90:Bran-Tar:2]: me"
    d.update(frame_from_lines(["22:29:59 [90:Syne-Sto:2]: ready", original]))
    assert [m.text for m in d.update(frame_from_lines([original, new]))] == ["me"]
    assert d.update(frame_from_lines([new])) == []
    assert d.update(frame_from_lines([new, "22:30:001 [90:Ren-Defias:3]: any healers?"])) == []
    assert [m.text for m in d.update(frame_from_lines([new, "22:30:09 [90:Ren-Defias:3]: any healers?"]))] == [
        "any healers?"
    ]


@pytest.mark.parametrize("top", [False, True])
@pytest.mark.parametrize("prefix", ["[12:30] [Guild] Thrall: ", "12:30:01 [90:Ren-Def:3]: "])
@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("pull boss 1", "pull boss 2"),
        ("pull in 10s", "pull in 15s"),
        ("stack p1", "stack p2"),
        ("I am ready", "I am not ready"),
        ("move to the left", "move to the right"),
    ],
)
def test_changed_command_number_in_same_clock_tick(prefix, top, before, after):
    d = ChatDiffer()
    old, new = prefix + before, prefix + after
    d.update(frame_from_lines([old]))
    rows = [new, old] if top else [old, new]
    assert [m.text for m in d.update(frame_from_lines(rows))] == [after]
    assert d.update(frame_from_lines(rows)) == []
    assert d.update(frame_from_lines([rows[0], rows[1].replace("boss", "b0ss")])) == []


def test_unstamped_retail_rows_need_an_additional_visible_occurrence() -> None:
    d = ChatDiffer()
    old = "[90:Ren-Def:3]: thanks"
    anchor = "[90:Bran-Tar:2]: ready"
    d.update(frame_from_lines([old, anchor]))
    assert d.update(frame_from_lines([anchor])) == []
    assert d.update(frame_from_lines([anchor, "[90:Ren-Defias:3]: thanks"])) == []
    assert [m.text for m in d.update(frame_from_lines([anchor, old, old]))] == ["thanks"]


def test_retail_ocr_badges_and_broken_clocks_are_metadata_and_never_player_names() -> None:
    rows = frame_from_lines(
        [
            "[22:46: 37] [R]",
            "[22:48: 55] [RJ] [Stivoor-BurningLegion]: XD "
            "22:49:04 [Ri [Eli traaxx-Archimonde]: ready "
            "22:49: 15 [R] [Bur germeat-Tarren Mill]: why u dieing?>",
            "22:49:16 [R] [90:???]: cropped",
        ]
    )
    assert [(row.msg.author, row.msg.text) for row in rows if row.msg] == [
        ("Stivoor-BurningLegion", "XD"),
        ("Elitraaxx-Archimonde", "ready"),
        ("Burgermeat-TarrenMill", "why u dieing?>"),
    ]


def test_scrolling_real_retail_lines_preserves_body_identity_across_ocr_variants() -> None:
    first = "[22:19:57] [R] [Bran-TarrenMill: dying from tank mechanics"
    second = "[22:20:32] [R] [90:Ren-Def:3]: anyrnna, lol lol = Loл"
    third = "22:20:351 R [90:Stiv-Bur:2]: why do you need a trinket?"
    fourth = "22:20:471 R [90:Ren-Def:3]: memory"
    fifth = "[22:21:071 f90:Bran-Tar:2]: healing potion"
    difer = ChatDiffer()
    assert difer.update(frame_from_lines([first, second])) == []
    assert [m.text for m in difer.update(frame_from_lines([first, second, third]))] == ["why do you need a trinket?"]
    assert [
        m.text
        for m in difer.update(
            frame_from_lines(
                [
                    "[22:20:32] [90:Ren-Def:3] anyrnna, lo lol= Loл",
                    "22:20:35] [R [90:Stiv-Bur:2]: why do you need a trinket?",
                    fourth,
                ]
            )
        )
    ] == ["memory"]
    assert [m.text for m in difer.update(frame_from_lines([third, fourth, fifth]))] == ["healing potion"]
    assert difer.update(frame_from_lines([third, fourth, fifth])) == []


def test_a_system_line_is_not_glued_onto_the_message_above_it() -> None:
    frame = frame_from_lines(
        [
            "[Guild] Thrall: gz",
            "You receive loot: [Thunderfury]",
        ]
    )
    assert len(frame) == 2
    assert frame[0].msg is not None and frame[0].msg.text == "gz"
    assert frame[1].msg is None


@pytest.mark.parametrize(
    "garbage",
    [
        "[Gi] -:",  # default model: "[Guild] Тест-Ярость: кто идёт в подземелье"
        "[     з",  # latin model, same line
        "[Party] : p",  # latin model: "[Party] Артас: Привет всем"
        "[2.  - ] :",  # default model: "[2. Общий - Дуротар] Игорь: продам меч"
        "[    :00",  # latin model: "[Гильдия] Вася: рейд в 20:00"
    ],
)
def test_a_cyrillic_line_the_model_cannot_read_is_not_glued_onto_the_message_above_it(garbage: str) -> None:
    """A recognition model that only knows Latin letters reads a Cyrillic message
    as its channel tag and nothing else, at a confidence as high as real text. The
    tag is left over from a message of its own, not the end of the one above."""
    frame = frame_from_lines(["[Raid] Grexion-Bloodsail: wts crest", garbage])
    assert len(frame) == 2
    assert frame[0].msg is not None and frame[0].msg.text == "wts crest"
    assert frame[1].msg is None


def test_a_wrapped_line_that_begins_with_a_link_is_still_joined() -> None:
    frame = frame_from_lines(["[Guild] Thrall: I just got", "[Thunderfury, Blessed Blade] today"])
    assert len(frame) == 1
    assert frame[0].msg is not None
    assert frame[0].msg.text == "I just got [Thunderfury, Blessed Blade] today"


# ── system lines in the other client languages ───────────────────────────────
#
# One frame per locale: a player message, the system lines the client prints
# right after it (wording from the client's GlobalStrings), and a message in that
# language that must not be mistaken for one of them.

_SYSTEM_LINES = {
    "deDE": (
        "[Gilde] Thrall: gz",
        [
            "Ihr erhaltet Beute: [Donnerbrut]",
            "Ihr bekommt 120 Erfahrung.",
            "Eure Fertigkeit 'Schneiderei' hat sich auf 50 erhöht.",
            "Thrall ist jetzt online.",
            "Quest angenommen: Die Höhlen der Zeit",
            "Thrall bekommt Beute: [Donnerbrut]",
        ],
        ("[Gilde] Jaina: ich habe eine Legendary bekommen", "GUILD"),
    ),
    "frFR": (
        "[Guilde] Thrall: gz",
        [
            "Vous recevez le butin : [Sulfuras]",
            "Vous gagnez 120 points d'expérience.",
            "Votre compétence en Couture est maintenant de 50.",
            "Thrall vient de se connecter.",
            "Réputation auprès de Darnassus augmentée de 25 points.",
            "Quête acceptée : Les Grottes du Temps",
            "Thrall reçoit le butin : [Objet]",
        ],
        ("[Guilde] Jaina: j'ai reçu un objet légendaire", "GUILD"),
    ),
    "ptBR": (
        "[Guilda] Thrall: gz",
        [
            "Você recebe o saque: [Lâmina]",
            "Você ganha 120 de experiência.",
            "Sua perícia em Costura subiu para 50.",
            "Thrall se conectou.",
            "Reputação com Darnassus aumentou em 25.",
            "Missão aceita: As Cavernas do Tempo",
            "Thrall recebe o saque: [Lâmina]",
        ],
        ("[Guilda] Jaina: eu consegui uma lendária", "GUILD"),
    ),
    "itIT": (
        "[Gilda] Thrall: gz",
        [
            "Hai ricevuto: [Fulmine]",
            "Guadagni 120 esperienza.",
            "La tua competenza in Sartoria ha raggiunto il livello 50.",
            "Thrall è ora online.",
            "La reputazione con Darnassus è aumentata di 25.",
            'Missione "Le Caverne del Tempo" accettata.',
            "Thrall ha ricevuto: [Oggetto]",
        ],
        ("[Gilda] Jaina: ho ottenuto un leggendario", "GUILD"),
    ),
    "koKR": (
        "[길드] Thrall: gg",
        [
            "아이템을 획득했습니다: [뇌전]",
            "120의 경험치를 획득했습니다.",
            "기술이 향상되었습니다: 재봉술 (50)",
            "Thrall 님이 게임에 접속했습니다.",
            "퀘스트를 수락했습니다: 시간의 동굴",
            "Thrall 님이 아이템을 획득했습니다: [뇌전]",
        ],
        ("[길드] Jaina: 전설 아이템을 얻었어", "CHANNEL:0:길드"),
    ),
    "zhCN": (
        "[公会] Thrall: gg",
        [
            "你获得了物品：[风剑]",
            "你获得了120点经验值。",
            "你的裁缝技能提高到了50。",
            "Thrall上线了。",
            "接受任务：时光洞穴",
            "Thrall获得了物品：[风剑]。",
            "Jaina下线了。",
        ],
        ("[公会] Jaina: 我获得了一把传说武器", "CHANNEL:0:公会"),
    ),
    "zhTW": (
        "[公會] Thrall: gg",
        [
            "你拾取了物品:[風劍]",
            "你獲得了120點經驗值。",
            "你的裁縫技能提高到了50。",
            "Thrall上線了。",
            "接受任務:時光洞穴",
            "Thrall獲得戰利品:[風劍]。",
            "Jaina下線了。",
        ],
        ("[公會] Jaina: 我拿到一把傳說武器", "CHANNEL:0:公會"),
    ),
}


@pytest.mark.parametrize("locale", list(_SYSTEM_LINES))
def test_system_lines_in_more_client_languages_stay_off_the_message_above(locale: str) -> None:
    message, system_lines, (own_message, token) = _SYSTEM_LINES[locale]
    for system_line in system_lines:
        frame = frame_from_lines([message, system_line])
        assert len(frame) == 2, system_line
        assert frame[0].msg is not None and frame[0].msg.text == message.split(": ", 1)[1], system_line
        assert frame[1].msg is None, system_line
    # A message in that language is a message, whatever it says about loot.
    own = frame_from_lines([message, system_lines[0], own_message])
    assert own[-1].msg is not None and own[-1].msg.token == token
    assert own[0].msg is not None and own[0].msg.text == message.split(": ", 1)[1]


def test_a_wrapped_german_message_is_still_joined() -> None:
    frame = frame_from_lines(["[Gilde] Thrall: ich habe eine Legendary bekommen und", "damit das Achievement"])
    assert len(frame) == 1
    assert frame[0].msg is not None
    assert frame[0].msg.text == "ich habe eine Legendary bekommen und damit das Achievement"


# ── diffing ──────────────────────────────────────────────────────────────────

_CHAT = [
    "[Guild] A: one",
    "[Guild] B: two",
    "[Guild] C: three",
    "[Guild] D: four",
    "[Guild] E: five",
]


def _frame(lines: list[str]):
    return frame_from_lines(lines)


def test_the_first_frame_reports_nothing() -> None:
    """Whatever was on screen before the app started is not new."""
    assert ChatDiffer().update(_frame(_CHAT)) == []


def test_an_unchanged_frame_reports_nothing() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    assert d.update(_frame(_CHAT)) == []


def test_a_scrolled_frame_reports_only_the_new_message() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    scrolled = _CHAT[1:] + ["[Guild] F: six"]
    new = d.update(_frame(scrolled))
    assert [m.text for m in new] == ["six"]


def test_several_new_messages_arrive_in_order() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    scrolled = _CHAT[3:] + ["[Guild] F: six", "[Guild] G: seven", "[Guild] H: eight"]
    assert [m.text for m in d.update(_frame(scrolled))] == ["six", "seven", "eight"]


def test_a_window_that_is_not_full_yet_grows_without_scrolling() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT[:3]))
    assert [m.text for m in d.update(_frame(_CHAT[:5]))] == ["four", "five"]


def test_one_misread_line_does_not_replay_the_chat() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    noisy = ["[Guild] A: one", "[Guild] B: tw0", "[Guild] C: three", "[Guild] D: four", "[Guild] E: flve"]
    assert d.update(_frame(noisy)) == []


def test_a_misread_line_in_the_overlap_still_finds_the_new_message() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    scrolled = ["[Guild] B: tw0", "[Guild] C: three", "[Guild] D: four", "[Guild] E: five", "[Guild] F: six"]
    assert [m.text for m in d.update(_frame(scrolled))] == ["six"]


def test_a_burst_longer_than_the_window_is_all_new_but_never_replays_old_lines() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    burst = ["[Guild] P: a1", "[Guild] Q: a2", "[Guild] R: a3", "[Guild] S: a4", "[Guild] T: a5"]
    assert [m.text for m in d.update(_frame(burst))] == ["a1", "a2", "a3", "a4", "a5"]
    # A garbled frame that happens to contain old lines must not re-deliver them.
    replay = ["[Guild] A: one", "[Guild] B: two", "[Guild] U: fresh"]
    assert [m.text for m in d.update(_frame(replay))] == ["fresh"]


def test_a_cleared_or_empty_frame_changes_nothing() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    assert d.update([]) == []
    assert d.update(_frame(_CHAT)) == []


def test_system_lines_scroll_with_the_chat_but_are_never_reported() -> None:
    d = ChatDiffer()
    base = ["[Guild] A: one", "You receive loot: [X]", "[Guild] B: two"]
    d.update(_frame(base))
    scrolled = ["You receive loot: [X]", "[Guild] B: two", "Thrall has come online.", "[Guild] C: three"]
    assert [m.text for m in d.update(_frame(scrolled))] == ["three"]


def test_reset_makes_the_next_frame_a_baseline_again() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    d.reset()
    assert d.update(_frame(_CHAT[1:] + ["[Guild] F: six"])) == []


# ── keys ─────────────────────────────────────────────────────────────────────


def test_a_timestamp_does_not_change_a_lines_key() -> None:
    assert normalise_key("[12:34] [Guild] Thrall: hi") == normalise_key("[Guild] Thrall: hi")


# ── chats that insert new lines at the top ───────────────────────────────────
#
# The default chat adds a line at the bottom and scrolls the rest up. A chat set
# to insert at the top does the reverse: the newest line is first on screen and
# everything else is pushed down. The differ finds out which by itself.

_TOP = [
    "[Guild] E: five",
    "[Guild] D: four",
    "[Guild] C: three",
    "[Guild] B: two",
    "[Guild] A: one",
]  # newest first


def test_a_chat_that_inserts_at_the_top_reports_the_new_line() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP))
    pushed = ["[Guild] F: six", *_TOP[:-1]]
    assert [m.text for m in d.update(_frame(pushed))] == ["six"]
    assert d.direction == "top"


def test_new_lines_from_the_top_are_delivered_oldest_first() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP))
    pushed = ["[Guild] H: eight", "[Guild] G: seven", "[Guild] F: six", *_TOP[:-3]]
    assert [m.text for m in d.update(_frame(pushed))] == ["six", "seven", "eight"]


def test_a_top_inserting_window_that_is_not_full_yet_grows() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP[2:]))  # three lines
    assert [m.text for m in d.update(_frame(_TOP))] == ["four", "five"]
    assert d.direction == "top"


def test_the_default_order_is_recognised_as_bottom() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    d.update(_frame(_CHAT[1:] + ["[Guild] F: six"]))
    assert d.direction == "bottom"


def test_a_bottom_inserting_chat_that_is_still_filling_is_not_mistaken_for_top() -> None:
    """With room to spare, the wrong order can match by finding nothing new."""
    d = ChatDiffer()
    d.update(_frame(_CHAT[:3]))
    assert [m.text for m in d.update(_frame(_CHAT[:4]))] == ["four"]
    assert [m.text for m in d.update(_frame(_CHAT[:5]))] == ["five"]
    assert d.direction == "bottom"


def test_one_misread_line_in_a_top_inserting_chat_does_not_replay_it() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP))
    d.update(_frame(["[Guild] F: six", *_TOP[:-1]]))
    noisy = ["[Guild] F: six", "[Guild] E: flve", "[Guild] D: four", "[Guild] C: thrce", "[Guild] B: two"]
    assert d.update(_frame(noisy)) == []


def test_an_unchanged_top_inserting_frame_reports_nothing() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP))
    d.update(_frame(["[Guild] F: six", *_TOP[:-1]]))
    assert d.update(_frame(["[Guild] F: six", *_TOP[:-1]])) == []


def test_a_burst_longer_than_the_window_in_a_top_chat_keeps_its_order_and_replays_nothing() -> None:
    d = ChatDiffer()
    d.update(_frame(_TOP))
    d.update(_frame(["[Guild] F: six", *_TOP[:-1]]))
    burst = ["[Guild] T5: n5", "[Guild] T4: n4", "[Guild] T3: n3", "[Guild] T2: n2", "[Guild] T1: n1"]
    assert [m.text for m in d.update(_frame(burst))] == ["n1", "n2", "n3", "n4", "n5"]


def test_the_direction_is_forgotten_after_repeated_misses_and_learned_again() -> None:
    d = ChatDiffer()
    d.update(_frame(_CHAT))
    d.update(_frame(_CHAT[1:] + ["[Guild] F: six"]))
    assert d.direction == "bottom"
    # The user switched the chat to insert at the top: three unrelated frames...
    for i in range(3):
        d.update(_frame([f"[Guild] X{i}: a{i}", f"[Guild] Y{i}: b{i}", f"[Guild] Z{i}: c{i}"]))
    assert d.direction is None
    # ...and then it behaves as a top-inserting chat.
    base = ["[Guild] M3: m3", "[Guild] M2: m2", "[Guild] M1: m1"]
    d.update(_frame(base))
    assert [m.text for m in d.update(_frame(["[Guild] M4: m4", *base[:-1]]))] == ["m4"]
    assert d.direction == "top"


# ── the baseline ─────────────────────────────────────────────────────────────


def test_the_baseline_is_what_was_on_screen_but_is_not_reported_as_new() -> None:
    d = ChatDiffer()
    assert d.baseline() == []
    assert d.update(_frame(_CHAT)) == []
    assert [m.text for m in d.baseline()] == ["one", "two", "three", "four", "five"]


@pytest.mark.parametrize("clock", ["", "22:30:01 "])
def test_private_and_party_rows_with_identical_words_are_distinct(clock):
    differ = ChatDiffer()
    first = clock + "[W] [90:Ren-Def:3]: kick next"
    second = clock + "[P] [90:Ren-Def:3]: kick next"
    differ.update(frame_from_lines([first]))
    assert [m.token for m in differ.update(frame_from_lines([first, second]))] == ["PARTY"]


@pytest.mark.parametrize("clock", ["", "22:30:01 "])
def test_lost_private_badge_does_not_republish_whisper(clock):
    differ = ChatDiffer()
    body = "[90:Ren-Def:3]: meet me behind the bank at nine"
    differ.update(frame_from_lines([clock + "[W] " + body]))
    assert differ.update(frame_from_lines([clock + body])) == []
    assert differ.update(frame_from_lines([body])) == []
    assert [m.token for m in differ.update(frame_from_lines(["22:33:19 [P] " + body]))] == ["PARTY"]
