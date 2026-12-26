from PyQt6.QtWidgets import QCheckBox, QComboBox, QLabel

from app.chat_tools import OPTIONS
from app.i18n import tr
from app.languages import LANGUAGES


class Privacy:
    def __init__(self, layout, config):
        note = QLabel(tr("chat.privacy"))
        note.setWordWrap(True)
        layout.addWidget(note)
        self.fields = {}
        for name in OPTIONS:
            check = QCheckBox(tr(f"chat.{name}"))
            check.setChecked(getattr(config, name) is True)
            self.fields[name] = check
            layout.addWidget(check)
        self.reply = QComboBox()
        for code, label in LANGUAGES.items():
            self.reply.addItem(f"{tr('chat.reply_language')} · {label}", code)
        self.reply.setCurrentIndex(max(0, self.reply.findData(config.reply_language)))
        layout.addWidget(self.reply)

    def apply(self, config):
        for name, check in self.fields.items():
            setattr(config, name, check.isChecked())
        config.reply_language = self.reply.currentData()
