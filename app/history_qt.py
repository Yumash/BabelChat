"""Session tools within Settings. Captured text is always plain text."""

import threading
from contextlib import suppress
from pathlib import Path

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.chat_tools import ChatTools, dump_terms
from app.i18n import tr
from app.party import import_terms, parse_terms


class History(QWidget):
    result = pyqtSignal(int, str)

    def __init__(self, pipeline, config):
        super().__init__()
        self.tools = ChatTools(pipeline, config)
        self.version = 0
        layout = QVBoxLayout(self)
        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        layout.addWidget(self.status)

        def row():
            line = QHBoxLayout()
            layout.addLayout(line)
            return line

        def button(parent, key, action):
            b = QPushButton(tr(f"chat.{key}"))
            b.clicked.connect(action)
            parent.addWidget(b)
            return b

        top = row()
        self.query = QLineEdit()
        self.query.setPlaceholderText(tr("chat.filter"))
        top.addWidget(self.query)
        button(top, "refresh", self.refresh)
        button(top, "clear", self.clear).setToolTip(tr("chat.remove"))
        self.list = QComboBox()
        self.list.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        layout.addWidget(self.list)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setFixedHeight(90)
        layout.addWidget(self.output)
        actions = row()
        self.copy = button(actions, "original", lambda: self.copy_text(self.current.original.text))
        self.choices = QComboBox()
        actions.addWidget(self.choices)
        self.quick = button(actions, "quick", lambda: self.copy_text(self.choices.currentData()))
        retry = row()
        self.service = QComboBox()
        retry.addWidget(self.service)
        self.send = button(retry, "retry", self.retry)
        self.notice = QLabel()
        layout.addWidget(self.notice)
        layout.addWidget(QLabel(tr("chat.guild")))
        self.terms = QPlainTextEdit()
        self.terms.setFixedHeight(100)
        self.terms.setPlainText(dump_terms(config.guild_terms))
        layout.addWidget(self.terms)
        files = row()
        for key in ("load", "export", "save"):
            button(files, key, lambda _, k=key: self.file(k))
        self.list.currentIndexChanged.connect(self.select)
        self.query.textChanged.connect(self.refresh)
        self.result.connect(self.finish)
        self.refresh()

    def file(self, key):
        try:
            if key == "load":
                path, _ = QFileDialog.getOpenFileName(self, tr("chat.load"), "", "JSON (*.json)")
                if path:
                    self.terms.setPlainText(dump_terms(import_terms(path)))
                return
            data = parse_terms(self.terms.toPlainText())
            if key == "export":
                path, _ = QFileDialog.getSaveFileName(self, tr("chat.export"), "guild.json", "JSON (*.json)")
                if path:
                    Path(path).write_text(dump_terms(data), encoding="utf-8")
                return
            self.tools.apply_terms(data)
            self.select()
            self.notice.setText(tr("chat.saved"))
        except (ValueError, OSError):
            self.notice.setText(tr("chat.invalid"))

    def copy_text(self, text):
        QApplication.clipboard().setText(text)
        self.notice.setText(tr("chat.copied"))

    def clear(self):
        self.tools.pipeline.session.clear()
        self.refresh()

    def refresh(self):
        status, rows = self.tools.snapshot(self.query.text())
        self.status.setText(status)
        self.list.blockSignals(True)
        self.list.clear()
        for item in rows:
            self.list.addItem(self.tools.label(item), item)
        self.list.blockSignals(False)
        self.select()

    def select(self):
        self.version += 1
        self.current = item = self.list.currentData()
        self.choices.clear()
        self.service.clear()
        self.notice.clear()
        self.copy.setEnabled(item is not None)
        self.output.setPlainText(self.tools.detail(item) if item else tr("chat.empty"))
        if item:
            for label, text in self.tools.choices(item):
                self.choices.addItem(label, text)
            self.service.addItems(self.tools.providers(item))
        self.quick.setEnabled(bool(self.choices.count()))
        self.send.setEnabled(bool(self.service.count()))

    def retry(self):
        item, service, version = self.current, self.service.currentText(), self.version
        self.send.setEnabled(False)
        self.notice.setText(tr("overlay.reply.translating"))

        def run():
            try:
                result = self.tools.retry(item, service)
            except Exception:
                result = tr("chat.failed")
            with suppress(RuntimeError):
                self.result.emit(version, result)

        threading.Thread(target=run, daemon=True).start()

    def finish(self, version, text):
        if version == self.version:
            self.send.setEnabled(True)
            self.output.appendPlainText(text)
            self.notice.clear()
