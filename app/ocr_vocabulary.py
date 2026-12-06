"""What the chat frame prints in front of a message, in each client language.

The screen source has no event to tell it which channel a line belongs to. All
it has is the tag the client renders ("[Guild]", "[2. Trade - Orgrimmar]") or
the verb between the speaker and the text ("says", "whispers"). These tables map
that text to the event tokens the addon path sends, so both sources classify a
line the same way from then on.

The vocabulary is best-effort for the five client languages the app translates
between. A tag that is not in the tables is never guessed into a channel the
user may have switched off: it stays a Custom channel, or the line is dropped.
"""

from __future__ import annotations

# Group channels by the name the client prints inside the brackets, lowercased.
# Value is the addon event token make_synthetic_log_line() understands.
GROUP_CHANNELS: dict[str, str] = {
    "guild": "GUILD",
    "гильдия": "GUILD",
    "hermandad": "GUILD",
    "gilde": "GUILD",
    "guilde": "GUILD",
    "gilda": "GUILD",
    "officer": "OFFICER",
    "офицеры": "OFFICER",
    "офицер": "OFFICER",
    "oficial": "OFFICER",
    "offizier": "OFFICER",
    "officier": "OFFICER",
    "ufficiale": "OFFICER",
    "party": "PARTY",
    "группа": "PARTY",
    "grupo": "PARTY",
    "gruppe": "PARTY",
    "groupe": "PARTY",
    "gruppo": "PARTY",
    "party leader": "PARTY_LEADER",
    "лидер группы": "PARTY_LEADER",
    "líder de grupo": "PARTY_LEADER",
    "lider de grupo": "PARTY_LEADER",
    "gruppenleiter": "PARTY_LEADER",
    "chef de groupe": "PARTY_LEADER",
    "capogruppo": "PARTY_LEADER",
    "raid": "RAID",
    "рейд": "RAID",
    "banda": "RAID",
    "schlachtzug": "RAID",
    "incursione": "RAID",
    "raid leader": "RAID_LEADER",
    "лидер рейда": "RAID_LEADER",
    "líder de banda": "RAID_LEADER",
    "lider de banda": "RAID_LEADER",
    "schlachtzugsleiter": "RAID_LEADER",
    "chef de raid": "RAID_LEADER",
    "capo incursione": "RAID_LEADER",
    "raid warning": "RAID_WARNING",
    "объявление рейду": "RAID_WARNING",
    "aviso de banda": "RAID_WARNING",
    "schlachtzugswarnung": "RAID_WARNING",
    "avertissement de raid": "RAID_WARNING",
    "avviso incursione": "RAID_WARNING",
    "instance": "INSTANCE_CHAT",
    "instance chat": "INSTANCE_CHAT",
    "подземелье": "INSTANCE_CHAT",
    "instancia": "INSTANCE_CHAT",
    "instanz": "INSTANCE_CHAT",
    "instance leader": "INSTANCE_CHAT_LEADER",
    "лидер подземелья": "INSTANCE_CHAT_LEADER",
    "líder de instancia": "INSTANCE_CHAT_LEADER",
    "lider de instancia": "INSTANCE_CHAT_LEADER",
    "instanzleiter": "INSTANCE_CHAT_LEADER",
    "chef d'instance": "INSTANCE_CHAT_LEADER",
    "battleground": "BATTLEGROUND",
    "поле боя": "BATTLEGROUND",
    "campo de batalla": "BATTLEGROUND",
    "schlachtfeld": "BATTLEGROUND",
    "champ de bataille": "BATTLEGROUND",
    "battleground leader": "BATTLEGROUND_LEADER",
    "лидер поля боя": "BATTLEGROUND_LEADER",
    "líder de campo de batalla": "BATTLEGROUND_LEADER",
    "schlachtfeldleiter": "BATTLEGROUND_LEADER",
}

# Built-in public channels by the name the client prints, lowercased:
# name -> (canonical English name, WoW zoneChannelID or None when it has none we
# know). Only these are ever classified as Trade/General/...; anything else
# numbered is a channel a player made, whatever it happens to be called. That is
# the same rule the addon path follows, and it is why "[5. TradeHub]" must not
# end up in Trade.
PUBLIC_CHANNELS: dict[str, tuple[str, int | None]] = {
    "trade": ("Trade", 2),
    "торговля": ("Trade", 2),
    "handel": ("Trade", 2),
    "commerce": ("Trade", 2),
    "comercio": ("Trade", 2),
    "commercio": ("Trade", 2),
    "comércio": ("Trade", 2),
    "services": ("Services", None),
    "service": ("Services", None),
    "услуги": ("Services", None),
    "servicios": ("Services", None),
    "servizi": ("Services", None),
    "serviços": ("Services", None),
    "dienste": ("Services", None),
    "lookingforgroup": ("LookingForGroup", 26),
    "looking for group": ("LookingForGroup", 26),
    "lfg": ("LookingForGroup", 26),
    "поиск группы": ("LookingForGroup", 26),
    "поиск спутников": ("LookingForGroup", 26),
    "buscar grupo": ("LookingForGroup", 26),
    "recherche de groupe": ("LookingForGroup", 26),
    "suche nach gruppe": ("LookingForGroup", 26),
    "general": ("General", 1),
    "общий": ("General", 1),
    "allgemein": ("General", 1),
    "général": ("General", 1),
    "generale": ("General", 1),
    "geral": ("General", 1),
}

WHISPER_FROM_VERBS = r"whispers|шепчет|susurra|flüstert|chuchote|sussurra|sussurrando"
WHISPER_TO_LEADS = r"To|Кому"
WHISPER_TO_LEADS_BRACKETED = r"A|An|À|Para|Per"
SAY_VERBS: dict[str, str] = {
    "says": "SAY",
    "говорит": "SAY",
    "dice": "SAY",
    "sagt": "SAY",
    "dit": "SAY",
    "diz": "SAY",
    "yells": "YELL",
    "кричит": "YELL",
    "grita": "YELL",
    "schreit": "YELL",
    "crie": "YELL",
    "grida": "YELL",
}

# How a system notification of the chat frame begins, per client language: the
# loot, experience, skill-up, reputation and quest lines the client prints in
# its own words, and the "... has come online" notices. A line that begins like
# one of these is a line of its own, never the wrapped end of the message above
# it. Each fragment is a regular expression anchored at the start of the line
# (after an optional clock); the English, Russian and Spanish leads live with the
# rule itself in ocr_parse.py. Wording is the client's own (GlobalStrings).
SYSTEM_LINE_LEADS: dict[str, str] = {
    # "Ihr erhaltet Beute: [x]", "Ihr bekommt 120 Erfahrung.", "Eure Fertigkeit ...",
    # "X ist jetzt online.", "X bekommt Beute: [x]", "X gewinnt: [x]"
    "deDE": r"ihr\b|eure?\b|[^\s]+ ist jetzt (?:online|offline)|[^\s]+ (?:bekommt|erh[äa]lt) beute|[^\s]+ gewinnt\b",
    # "Vous recevez le butin : [x]", "Vous gagnez 120 points d'expérience.",
    # "Votre compétence en ...", "Réputation auprès de ...", "Quête acceptée : x",
    # "X vient de se connecter.", "X reçoit le butin : [x]"
    "frFR": r"vous\b|votre\b|r[ée]putation\b|qu[êe]te\b|[^\s]+ vient de se|[^\s]+ re[çc]oit le butin",
    # "Você recebe o saque: [x]", "Você ganha 120 de experiência.", "Sua perícia em ...",
    # "Reputação com ...", "Missão aceita: x", "X se conectou.", "X recebe o saque: [x]"
    "ptBR": r"voc[êe]\b|su[ao]\b|reputa\w*|miss[ãa]o\b|[^\s]+ se (?:des)?conectou|[^\s]+ recebe o saque",
    # "Hai ricevuto: [x]", "Guadagni 120 esperienza.", "La tua competenza in ...",
    # "La reputazione con ...", "Missione \"x\" accettata.", "X è ora online.", "X ha ricevuto: [x]"
    "itIT": (
        r"hai\b|ricevi\b|guadagni\b|la tua\b|la reputazione\b|missione\b"
        r"|[^\s]+ [èe] ora (?:online|offline)|[^\s]+ ha ricevuto"
    ),
    # "아이템을 획득했습니다: [x]", "120의 경험치를 획득했습니다.", "기술이 향상되었습니다: x (50)",
    # "퀘스트를 수락했습니다: x", "X 님이 게임에 접속했습니다.", "X에 대한 평판이 25만큼 상승했습니다.",
    # "X 님이 아이템을 획득했습니다: [x]"
    "koKR": r"아이템을|기술이|퀘스트를|화폐를|\d+의 경험치|[^\s]+ 님이 게임|[^\s]+ 님이 아이템을|[^\s]+에 대한 평판",
    # "你获得了物品：[x]", "你获得了120点经验值。", "你的裁缝技能提高到了50。", "接受任务：x",
    # "你在x中的声望值提高了25点。", "X上线了。", "X下线了。", "X获得了物品：[x]。"
    "zhCN": r"你获得|你在|你的|接受任务|[^\s]+上线了|[^\s]+下线了|[^\s]+获得了",
    # "你拾取了物品:[x]", "你獲得了120點經驗值。", "你的裁縫技能提高到了50。", "接受任務:x",
    # "你於x的聲望提高了25點。", "X上線了。", "X下線了。", "X獲得戰利品:[x]。"
    "zhTW": r"你拾取了|你獲得了|你於|你的|接受任務|[^\s]+上線了|[^\s]+下線了|[^\s]+獲得戰利品",
}
