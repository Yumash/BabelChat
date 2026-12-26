"""Linux session viewer and glossary editor."""

import threading
from pathlib import Path

from gi.repository import GLib, Gtk

from app.chat_tools import ChatTools, dump_terms
from app.i18n import tr
from app.party import import_terms, parse_terms
from app.wizard_widgets_gtk import body_label


class History(Gtk.Expander):
    def __init__(self, pipeline, config):
        super().__init__(label=tr("chat.tools"))
        self.tools = ChatTools(pipeline, config)
        self.version = 0
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.set_child(box)
        self.status = body_label("")
        box.append(self.status)

        def row():
            line = Gtk.Box(spacing=4)
            box.append(line)
            return line

        def button(parent, key, action):
            b = Gtk.Button(label=tr(f"chat.{key}"))
            b.connect("clicked", lambda _: action())
            parent.append(b)

        self.query = Gtk.Entry(placeholder_text=tr("chat.filter"))
        box.append(self.query)
        top = row()
        button(top, "refresh", self.refresh)
        button(top, "clear", self.clear)
        self.list = Gtk.DropDown()
        box.append(self.list)
        self.output = body_label("")
        self.output.set_selectable(True)
        self.output.set_max_width_chars(40)
        box.append(self.output)
        button(box, "original", lambda: self.copy(self.current.original.text) if self.current else None)
        self.choices = Gtk.DropDown()
        box.append(self.choices)
        button(box, "quick", self.quick)
        self.service = Gtk.DropDown()
        box.append(self.service)
        self.send = Gtk.Button(label=tr("chat.retry"))
        self.send.connect("clicked", lambda _: self.retry())
        box.append(self.send)
        self.notice = body_label("")
        box.append(self.notice)
        box.append(body_label(tr("chat.guild")))
        self.terms = Gtk.TextView(wrap_mode=Gtk.WrapMode.WORD_CHAR)
        self.terms.get_buffer().set_text(dump_terms(config.guild_terms))
        scroll = Gtk.ScrolledWindow(min_content_height=110)
        scroll.set_child(self.terms)
        box.append(scroll)
        files = row()
        for key in ("load", "export"):
            button(files, key, lambda k=key: self.file(k))
        button(box, "save", self.save)
        self.list.connect("notify::selected", lambda *_: self.select())
        self.query.connect("changed", lambda *_: self.refresh())
        self.connect("notify::expanded", lambda *_: self.refresh())
        self.refresh()

    def data(self):
        buf = self.terms.get_buffer()
        return parse_terms(buf.get_text(*buf.get_bounds(), True))

    def file(self, key):
        action = Gtk.FileChooserAction.OPEN if key == "load" else Gtk.FileChooserAction.SAVE
        dialog = Gtk.FileChooserNative.new(tr(f"chat.{key}"), self.get_root(), action, None, None)
        self.chooser = dialog
        if key == "export":
            dialog.set_current_name("guild.json")

        def respond(d, code):
            try:
                if code == Gtk.ResponseType.ACCEPT:
                    path = d.get_file().get_path()
                    if not path:
                        raise ValueError
                    if key == "load":
                        self.terms.get_buffer().set_text(dump_terms(import_terms(path)))
                    else:
                        Path(path).write_text(dump_terms(self.data()), encoding="utf-8")
            except (OSError, ValueError):
                self.notice.set_text(tr("chat.invalid"))
            finally:
                d.destroy()

        dialog.connect("response", respond)
        dialog.show()

    def save(self):
        try:
            self.tools.apply_terms(self.data())
            self.select()
            self.notice.set_text(tr("chat.saved"))
        except (OSError, ValueError):
            self.notice.set_text(tr("chat.invalid"))

    def copy(self, text):
        self.get_clipboard().set(text)
        self.notice.set_text(tr("chat.copied"))

    def quick(self):
        i = self.choices.get_selected()
        if i < len(self.answers):
            self.copy(self.answers[i][1])

    def clear(self):
        self.tools.pipeline.session.clear()
        self.refresh()

    def refresh(self):
        status, self.rows = self.tools.snapshot(self.query.get_text())
        self.status.set_text(status)
        self.list.set_model(Gtk.StringList.new([self.tools.label(item)[:38] for item in self.rows]))
        self.select()

    def select(self):
        self.version += 1
        i = self.list.get_selected()
        self.current = item = self.rows[i] if i < len(self.rows) else None
        self.output.set_text(self.tools.detail(item) if item else tr("chat.empty"))
        self.answers = self.tools.choices(item) if item else []
        self.choices.set_model(Gtk.StringList.new([label for label, _ in self.answers]))
        self.providers = self.tools.providers(item) if item else ()
        self.service.set_model(Gtk.StringList.new(list(self.providers)))
        self.send.set_sensitive(bool(self.providers))
        self.notice.set_text("")

    def retry(self):
        item, service, version = self.current, self.providers[self.service.get_selected()], self.version
        self.send.set_sensitive(False)
        self.notice.set_text(tr("overlay.reply.translating"))

        def finish(text):
            if version == self.version:
                self.send.set_sensitive(True)
                self.output.set_text(self.tools.detail(item) + "\n" + text)
                self.notice.set_text("")
            return False

        def run():
            try:
                result = self.tools.retry(item, service)
            except Exception:
                result = tr("chat.failed")
            GLib.idle_add(finish, result)

        threading.Thread(target=run, daemon=True).start()
