"""Available Linux overlay fonts."""

from gi.repository import PangoCairo

_DEFAULT_FONT = "System default"
# Curated overlay-friendly fonts; only the ones actually installed are shown.
# The generic Pango families (Sans/Serif/Monospace) always resolve.
_COMMON_FONTS = [
    "Sans",
    "Serif",
    "Monospace",
    "DejaVu Sans",
    "Noto Sans",
    "Liberation Sans",
    "Cantarell",
    "Ubuntu",
    "Inter",
    "Roboto",
    "Open Sans",
    "Fira Sans",
    "Hack",
    "Hack Nerd Font",
    "JetBrains Mono",
    "Fira Code",
]


def _installed_font_options() -> list[str]:
    """Curated fonts filtered to what's installed, generics always included."""
    try:
        families = {f.get_name().lower() for f in PangoCairo.FontMap.get_default().list_families()}
    except Exception:  # noqa: BLE001 — never break settings over font probing
        families = set()
    generics = {"sans", "serif", "monospace"}
    return [f for f in _COMMON_FONTS if f.lower() in generics or f.lower() in families]
