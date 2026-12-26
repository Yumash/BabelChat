from gi.repository import Gtk

from app.chat_tools import OPTIONS
from app.i18n import tr
from app.languages import LANGUAGES
from app.wizard_widgets_gtk import body_label, dropdown, dropdown_code


class Privacy:
    def __init__(self, box, config):
        box.append(body_label(tr("chat.privacy")))
        self.fields = {}
        for name in OPTIONS:
            check = Gtk.CheckButton(label=tr(f"chat.{name}"))
            check.set_active(getattr(config, name) is True)
            self.fields[name] = check
            box.append(check)
        box.append(body_label(tr("chat.reply_language")))
        self.reply = dropdown(list(LANGUAGES.items()), config.reply_language)
        box.append(self.reply)

    def apply(self, config):
        for name, check in self.fields.items():
            setattr(config, name, check.get_active())
        config.reply_language = dropdown_code(self.reply)
