"""Local combat vocabulary, clipboard suggestions and portable guild glossary."""

from __future__ import annotations

import json
import re
from pathlib import Path

_COMMANDS = {
    "kick next": ("Сбей следующий каст", "Interrumpe el siguiente lanzamiento"),
    "stack on skull": ("Собраться на черепе", "Agrupaos en la calavera"),
    "spread": ("Разойтись", "Separaos"),
    "don't release": ("Не выходи из тела", "No liberes el espíritu"),
    "lust on pull": ("Героизм на пулле", "Heroísmo al atacar"),
    "wait for healer": ("Ждём хила", "Esperad al sanador"),
    "wipe it": ("Вайпаемся", "Dejaos morir"),
    "wipe": ("Вайп", "Todos muertos"),
    "pull": ("Начинаем бой", "Atacad"),
    "don't pull": ("Не начинай бой", "No ataques"),
    "stop dps": ("Прекратите наносить урон", "Parad el daño"),
    "go left": ("Идите налево", "Id a la izquierda"),
    "go right": ("Идите направо", "Id a la derecha"),
    "stack": ("Собраться вместе", "Agrupaos"),
    "ready check": ("Проверка готовности", "Comprobación de disponibilidad"),
}


def command(text: str, target: str) -> str | None:
    if target not in ("RU", "ES"):
        return None
    lang = int(target == "ES")
    key = " ".join(text.lower().replace("’", "'").split()).rstrip("!.")
    key = re.sub(r"^(?:do not|dont) ", "don't ", key)
    if key in _COMMANDS:
        return _COMMANDS[key][lang]
    match = re.fullmatch(r"(don't )?pull (boss |in )?([0-9]{1,3})", key)
    if not match:
        return None
    negative, kind, number = match.groups()
    if kind == "in ":
        if negative:
            return None
        return ("Начинаем через ", "Atacamos en ")[lang] + number + (" с", " s")[lang]
    verb = ("Не пули", "No ataques")[lang] if negative else ("Пуль", "Ataca")[lang]
    return verb + (" босса ", " al jefe ")[lang] + number if kind else f"{verb} {number}"


def replies(text: str, target: str) -> list[tuple[str, str]]:
    """Return pairs of label keys and the exact text to put on the clipboard."""
    options = [
        ("ready", "Ready!", "Готов!", "¡Listo!"),
        ("wait", "One moment, please.", "Секунду, пожалуйста.", "Un momento, por favor."),
        ("thanks", "Thanks!", "Спасибо!", "¡Gracias!"),
    ]
    if re.search(r"\b(?:heal(?:er|ing)?|хил\w*|sanador)\b", text, re.I):
        options[:0] = [
            ("heal", "Yes, I can switch to healer.", "Да, могу перейти в хилы.", "Sí, puedo cambiar a sanador."),
            ("gear", "I have no healing gear.", "У меня нет экипировки для хила.", "No tengo equipo de sanador."),
            ("dps", "Sorry, I can only DPS.", "Извини, могу только ДД.", "Solo puedo hacer daño."),
        ]
    index = {"EN": 1, "RU": 2, "ES": 3}.get(target)
    return [(row[0], row[index]) for row in options] if index else []


def validate_terms(data: object) -> dict[str, str]:
    if not isinstance(data, dict) or len(data) > 500:
        raise ValueError("Expected up to 500 terms")
    result = {}
    seen = set()
    for key, value in data.items():
        for part in (key, value):
            if not isinstance(part, str) or not part.strip() or len(part) > 180 or not part.isprintable():
                raise ValueError("Invalid glossary entry")
        folded = key.strip().casefold()
        if folded in seen:
            raise ValueError("Duplicate glossary entry")
        seen.add(folded)
        result[key.strip()] = value.strip()
    return result


def parse_terms(raw: str) -> dict[str, str]:
    def unique(items):
        if len(dict(items)) != len(items):
            raise ValueError("Duplicate key")
        return dict(items)

    if len(raw) > 512000:
        raise ValueError("File too large")
    try:
        return validate_terms(json.loads(raw, object_pairs_hook=unique))
    except RecursionError as exc:
        raise ValueError("Nested glossary") from exc


def import_terms(path: str) -> dict[str, str]:
    with Path(path).open(encoding="utf-8-sig") as file:
        return parse_terms(file.read(512001))


def term_notes(text, terms):
    return [
        f"{term} → {meaning}"
        for term, meaning in terms.items()
        if re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I)
    ]
