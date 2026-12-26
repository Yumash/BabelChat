"""Pieces of the overlay that stand on their own.

The resize grip, the channel filter bar and the worker that translates a
reply off the UI thread. None of them knows about the overlay; keeping them
here is what lets overlay.py be about the window rather than about the
parts it is assembled from.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from PyQt6.QtCore import QRunnable, Qt, pyqtSignal
from PyQt6.QtGui import QCursor
from PyQt6.QtWidgets import QLabel, QWidget

from app.i18n import tr
from app.parser import Channel
from app.translator import TranslatorService

if TYPE_CHECKING:  # annotation only; importing it at runtime buys nothing
    from PyQt6.QtCore import QPoint


class _ResizeGrip(QLabel):
    """Draggable resize grip for bottom-right corner of overlay."""

    def __init__(self, parent: QWidget) -> None:
        super().__init__("\u2921", parent)
        self._overlay = parent
        self._drag_pos: QPoint | None = None
        self.setFixedSize(20, 20)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("color: #555; font-size: 14px; background: transparent;")
        self.setCursor(QCursor(Qt.CursorShape.SizeFDiagCursor))
        self.setToolTip(tr("overlay.resize_hint"))

    def mousePressEvent(self, event: object) -> None:
        if hasattr(event, "button") and event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event: object) -> None:
        if self._drag_pos is None:
            return
        gpos = event.globalPosition().toPoint()
        dx = gpos.x() - self._drag_pos.x()
        dy = gpos.y() - self._drag_pos.y()
        geo = self._overlay.geometry()
        min_w = self._overlay.minimumWidth()
        min_h = self._overlay.minimumHeight()
        geo.setWidth(max(min_w, geo.width() + dx))
        geo.setHeight(max(min_h, geo.height() + dy))
        self._overlay.setGeometry(geo)
        self._drag_pos = gpos

    def mouseReleaseEvent(self, event: object) -> None:
        self._drag_pos = None
        if hasattr(self._overlay, "_save_overlay_state"):
            self._overlay._save_overlay_state()


# WoW channel colors
CHANNEL_COLORS: dict[Channel, str] = {
    Channel.SAY: "#FFFFFF",
    Channel.YELL: "#FF4040",
    Channel.PARTY: "#AAAAFF",
    Channel.PARTY_LEADER: "#AAAAFF",
    Channel.RAID: "#FF7F00",
    Channel.RAID_LEADER: "#FF7F00",
    Channel.RAID_WARNING: "#FF4809",
    Channel.GUILD: "#40FF40",
    Channel.OFFICER: "#40C040",
    Channel.WHISPER_FROM: "#FF80FF",
    Channel.WHISPER_TO: "#FF80FF",
    Channel.INSTANCE: "#FF7F00",
    Channel.INSTANCE_LEADER: "#FF7F00",
    Channel.TRADE: "#FFC0C0",
    Channel.GENERAL: "#FFC0C0",
    Channel.SERVICES: "#FFC0C0",
    Channel.LOOKING_FOR_GROUP: "#FFC0C0",
    # A player-made channel and an emote are not speech, and rendering either in
    # Say's white left them indistinguishable from it.
    Channel.CUSTOM: "#C0E0FF",
    Channel.EMOTE: "#FF7F00",
}

CHANNEL_PREFIXES: dict[Channel, str] = {
    Channel.SAY: "[Say]",
    Channel.YELL: "[Yell]",
    Channel.PARTY: "[P]",
    Channel.PARTY_LEADER: "[PL]",
    Channel.RAID: "[R]",
    Channel.RAID_LEADER: "[RL]",
    Channel.RAID_WARNING: "[RW]",
    Channel.GUILD: "[G]",
    Channel.OFFICER: "[O]",
    Channel.WHISPER_FROM: "[W From]",
    Channel.WHISPER_TO: "[W To]",
    Channel.INSTANCE: "[I]",
    Channel.INSTANCE_LEADER: "[IL]",
    Channel.TRADE: "[Trade]",
    Channel.GENERAL: "[Gen]",
    Channel.SERVICES: "[Svc]",
    Channel.LOOKING_FOR_GROUP: "[LFG]",
    Channel.CUSTOM: "[Ch]",
    Channel.EMOTE: "[Emote]",
}

TRANSLATION_COLOR = "#FFD200"  # Gold for translated text


class _TranslateSignals(QWidget):
    """Signals for ReplyTranslateWorker (QRunnable can't have signals)."""

    finished = pyqtSignal(str, bool)  # (translated_text, success)


class ReplyTranslateWorker(QRunnable):
    """Runs a single translation in the thread pool."""

    def __init__(self, translator: TranslatorService, text: str, target_lang: str, *, clipboard=False) -> None:
        super().__init__()
        self.signals = _TranslateSignals()
        self._translator = translator
        self._clipboard = clipboard
        self._text = text
        self._target_lang = target_lang

    def run(self) -> None:
        translate = (
            getattr(self._translator, "clipboard", self._translator.translate)
            if self._clipboard
            else self._translator.translate
        )
        result = translate(self._text, target_lang=self._target_lang)
        self.signals.finished.emit(result.translated, result.success)
