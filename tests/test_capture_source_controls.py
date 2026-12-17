"""The capture-source control in both front ends: the method line and the test report.

The Qt control is built for real on the offscreen platform. The GTK control
imports gi, which exists on neither the Windows dev box nor CI, so it is
imported against a stand-in that keeps every widget the module builds together
with the text it was given. What is under test is what the module says, not GTK.
"""

from __future__ import annotations

import importlib
import os
import shutil
import sys
import types

import pytest

from app.capture_method import _METHOD_KEYS, capture_method
from app.i18n import tr

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

#: The sessions describe_backend() tells apart: (Wayland?, grim on the PATH, XDG_CURRENT_DESKTOP).
SESSIONS = {
    "windows_or_x11": (False, None, ""),
    "wayland_wlroots": (True, "/usr/bin/grim", "sway"),
    "wayland_gnome": (True, None, "GNOME"),
}


@pytest.fixture(autouse=True)
def interface_language():
    previous = tr.get_language()
    yield
    tr.set_language(previous)


@pytest.fixture
def qapp():
    pytest.importorskip("PyQt6")
    from PyQt6.QtWidgets import QApplication

    return QApplication.instance() or QApplication([])


# ── the method line ───────────────────────────────────────────────────────────


@pytest.fixture
def session(monkeypatch, request):
    wayland, grim, desktop = SESSIONS[request.param]
    monkeypatch.setattr("app.ocr_capture.is_wayland_session", lambda: wayland)
    monkeypatch.setattr(shutil, "which", lambda name: grim)
    monkeypatch.setenv("XDG_CURRENT_DESKTOP", desktop)


@pytest.mark.parametrize("session", SESSIONS, indirect=True)
def test_the_method_line_is_named_through_the_table_in_every_session(session) -> None:
    """The table is keyed by describe_backend's own English words. If that
    wording moves, the map misses and the English reaches a Russian page, so
    every session is checked against the table in every language."""
    from app.ocr_capture import describe_backend

    described = describe_backend()
    assert described in _METHOD_KEYS
    for language in ("EN", "RU", "ES"):
        tr.set_language(language)
        assert capture_method() == tr(_METHOD_KEYS[described])


def _gtk_control_texts(monkeypatch) -> list[str]:
    """Build the GTK control against a stand-in toolkit and return every text it was given."""
    built: list = []

    class Widget:
        def __init__(self, *args, **kwargs) -> None:
            self.kwargs = kwargs
            built.append(self)

        def __getattr__(self, name):
            return lambda *args, **kwargs: None

    names = ("Box", "CheckButton", "Label", "Button", "DropDown", "StringList", "SpinButton", "Adjustment", "Window")
    toolkit = type("Gtk", (), {name: type(name, (Widget,), {}) for name in names})
    toolkit.Orientation = types.SimpleNamespace(VERTICAL=0, HORIZONTAL=1)
    glib = type("GLib", (), {"markup_escape_text": lambda text: text, "idle_add": lambda *args: None})

    gi = types.ModuleType("gi")
    gi.require_version = lambda *args: None
    repository = types.ModuleType("gi.repository")
    repository.GLib, repository.Gtk = glib, toolkit
    gi.repository = repository
    monkeypatch.setitem(sys.modules, "gi", gi)
    monkeypatch.setitem(sys.modules, "gi.repository", repository)
    monkeypatch.delitem(sys.modules, "app.capture_source_gtk", raising=False)

    module = importlib.import_module("app.capture_source_gtk")
    sources: list[str] = []
    module.CaptureSourceWidget(
        toolkit.Window(),
        "memory",
        None,
        "",
        lambda: "auto",
        sources.append,
        lambda region: None,
        lambda token: None,
    )
    assert sources == ["ocr"]
    return [widget.kwargs["label"] for widget in built if "label" in widget.kwargs]


@pytest.fixture
def control_texts(monkeypatch, qapp, request) -> list[str]:
    """Every text the capture-source control of one front end is built with, in Russian."""
    tr.set_language("RU")
    monkeypatch.setattr("app.ocr_capture.is_wayland_session", lambda: False)
    if request.param == "gtk":
        return _gtk_control_texts(monkeypatch)
    from PyQt6.QtWidgets import QLabel

    from app.capture_source_qt import CaptureSourceWidget

    widget = CaptureSourceWidget("ocr", None, "", lambda: "auto")
    texts = [label.text() for label in widget.findChildren(QLabel)]
    widget.deleteLater()
    return texts


@pytest.mark.parametrize("control_texts", ["qt", "gtk"], indirect=True)
def test_both_front_ends_name_the_method_in_the_interface_language(control_texts) -> None:
    """The method line used to print describe_backend() as it came, so a
    Russian page read "Захват экрана: direct screen capture"."""
    expected = tr("wizard.source.method", method=tr("ocr.method.direct"))
    assert expected in control_texts
    assert [text for text in control_texts if "direct screen capture" in text] == []


# ── the test report (Qt) ──────────────────────────────────────────────────────

_LINES = ["Character screen", "Delete character", "Return to game", "Options", "Logout"]


def _none_chat_report() -> str:
    """What the Test button reports when the area shows text that is not chat."""
    rows = [tr("wizard.source.test_header", lines=len(_LINES), chat=0), tr("wizard.source.test_none_chat")]
    rows += [tr("wizard.source.test_row_unknown", text=line) for line in _LINES]
    return "\n".join(rows)


@pytest.fixture
def capture(monkeypatch, qapp, request):
    """The control as the wizard or the settings dialog builds it, shown on its page."""
    from app.config import AppConfig
    from app.settings_dialog import SettingsDialog
    from app.setup_wizard import PAGE_SOURCE, SetupWizard

    monkeypatch.setattr(AppConfig, "save", lambda self, *args, **kwargs: None)
    monkeypatch.setattr(SetupWizard, "_browse_wow_path", lambda self: None)
    tr.set_language("RU")
    if request.param == "wizard":
        window = SetupWizard(AppConfig(wow_path=""))
        window._stack.setCurrentIndex(PAGE_SOURCE)
    else:
        window = SettingsDialog(AppConfig(wow_path=""))
    window.show()
    qapp.processEvents()
    yield window._capture
    window.deleteLater()


@pytest.mark.parametrize("capture", ["wizard", "settings"], indirect=True)
def test_a_five_line_report_is_shown_whole_and_read_only(capture, qapp) -> None:
    """The report is read line by line, and a one-line label cut every line
    after the first. The box must show the whole of a typical report without
    scrolling inside itself."""
    from PyQt6.QtWidgets import QTextEdit

    report = _none_chat_report()
    assert report.count("\n") >= 5

    capture._show_test_result(report)
    qapp.processEvents()
    box = capture._result_box

    assert isinstance(box, QTextEdit)
    assert box.isReadOnly()
    assert box.toPlainText() == report
    assert box.verticalScrollBar().maximum() == 0, "the report is scrolled inside its box, so part of it is hidden"


@pytest.mark.parametrize("capture", ["wizard"], indirect=True)
def test_the_report_is_shown_as_text_not_read_as_markup(capture, qapp) -> None:
    """A chat line with angle brackets in it was swallowed as rich text by the label."""
    capture._show_test_result("[Guild] <b>Thrall</b>: 5 < 6")
    assert capture._result_box.toPlainText() == "[Guild] <b>Thrall</b>: 5 < 6"


@pytest.mark.parametrize("capture", ["wizard", "settings"], indirect=True)
def test_the_box_stays_out_of_the_way_until_there_is_a_report(capture, qapp) -> None:
    """Before the first test there is nothing to show; an empty box the height
    of a full report pushed the rest of the page below the fold."""
    from app.ocr_capture import OcrRegion

    box = capture._result_box
    assert not box.isVisible()
    capture._picked(OcrRegion(0.05, 0.6, 0.3, 0.25, monitor=0, px=(1920, 1080)))
    assert not box.isVisible()
    capture._show_test_result(_none_chat_report())
    qapp.processEvents()
    assert box.isVisible()


@pytest.mark.parametrize("capture", ["wizard"], indirect=True)
def test_the_box_is_as_tall_as_its_report_and_no_taller(capture, qapp) -> None:
    """A five-row report is shorter than a six-row one: the box follows its
    text instead of always taking its full height."""
    capture._show_test_result(_none_chat_report())
    qapp.processEvents()
    five_rows = capture._result_box.height()

    capture._show_test_result(_none_chat_report() + "\n?  Logout again")
    qapp.processEvents()

    assert five_rows < capture._result_box.height()
    assert capture._result_box.verticalScrollBar().maximum() == 0


@pytest.mark.parametrize("capture", ["wizard"], indirect=True)
def test_picking_a_new_area_clears_the_report(capture) -> None:
    from app.ocr_capture import OcrRegion

    capture._show_test_result(_none_chat_report())
    capture._picked(OcrRegion(0.05, 0.6, 0.3, 0.25, monitor=0, px=(1920, 1080)))
    assert capture._result_box.toPlainText() == ""
    assert not capture._result_box.isVisible()
