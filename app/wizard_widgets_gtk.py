"""Small GTK widgets the setup wizard builds its pages from.

Each is a self-contained builder with no state of its own, which is what let
them leave the wizard module when it grew past the file-size cap.
"""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk  # noqa: E402


def title_label(text: str) -> Gtk.Label:
    lbl = Gtk.Label()
    lbl.set_markup(f'<span size="x-large" weight="bold">{text}</span>')
    lbl.set_xalign(0.0)
    return lbl


def body_label(text: str) -> Gtk.Label:
    lbl = Gtk.Label(label=text)
    lbl.set_wrap(True)
    lbl.set_xalign(0.0)
    return lbl


def dropdown(pairs: list[tuple[str, str]], selected_code: str) -> Gtk.DropDown:
    """One entry per (code, name) pair; the codes ride on the widget for dropdown_code."""
    model = Gtk.StringList()
    for code, name in pairs:
        model.append(f"{name} ({code})")
    dd = Gtk.DropDown(model=model)
    dd._codes = [c for c, _ in pairs]
    try:
        dd.set_selected(dd._codes.index(selected_code))
    except ValueError:
        dd.set_selected(0)
    return dd


def dropdown_code(dd: Gtk.DropDown) -> str:
    return dd._codes[dd.get_selected()]
