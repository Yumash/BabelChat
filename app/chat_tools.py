"""Session-level actions shared between the Qt and GTK views."""

import json
from dataclasses import replace

from app.detector import ChatLanguageDetector
from app.i18n import tr
from app.party import command, replies, term_notes, validate_terms
from app.runtime import _LANG_CODE_TO_LINGUA
from app.translation_stage import _language_code

OPTIONS = ("online", "share_whispers", "fallback")


def status_label(status):
    if status == "ocr_paused":
        return tr("chat.paused")
    if status in ("ocr_black", "ocr_capture", "ocr_unrecognised", "ocr_no_region", "ocr_no_engine"):
        return tr(f"chat.{status}")
    return ""


def example(language):
    if language == "EN":
        from app.phrasebook import lookup

        text = "спасибо"
        result = lookup(text, "RU", "EN")
    else:
        text = "kick next"
        result = command(text, language)
    return f"{tr('chat.preview')} · {text} → {result}" if result else ""


def dump_terms(terms):
    return json.dumps(validate_terms(terms), ensure_ascii=False, indent=2)


class ChatTools:
    def __init__(self, pipeline, config):
        self.pipeline = pipeline
        self.config = config

    def snapshot(self, query=""):
        rows, counts, ms = self.pipeline.session.snapshot()
        status = self.pipeline.source_status()
        ids = self.pipeline.active_providers
        service = " → ".join(ids) if ids else tr("chat.no_client" if self.config.online else "chat.local")
        message = tr(
            "chat.status",
            **{k: counts[k] for k in ("read", "translated", "skipped", "duplicate", "error", "full")},
            ms=ms if ms is not None else "—",
        )
        summary = f"{status_label(status) or status} · {service}\n{message}"
        if query:
            rows = [row for row in rows if query.casefold() in self.label(row).casefold()]
        return summary, rows

    @staticmethod
    def label(row):
        msg = row.original
        return f"[{msg.channel.value}] {msg.author} · {msg.text}"

    def detail(self, row):
        msg = row.original
        translated = row.translation
        text = translated.translated if translated and translated.success else ""
        return "\n".join(filter(None, [msg.text, text, *term_notes(msg.text, self.config.guild_terms)]))

    def choices(self, row):
        return [(tr(f"chat.{key}"), text) for key, text in replies(row.original.text, self.config.reply_language)]

    def providers(self, row):
        if self.config.online is not True or (row.original.is_whisper and self.config.share_whispers is not True):
            return ()
        current = self.pipeline._config
        if current.online is not True or (row.original.is_whisper and current.share_whispers is not True):
            return ()
        if current.providers != self.config.providers:
            return ()
        # Explicit one-off choice, never the automatic fallback chain.
        return self.pipeline._translator.configured_ids

    def apply_terms(self, terms):
        updated = validate_terms(terms)
        replace(self.config, guild_terms=updated).save()
        self.config.guild_terms = updated
        self.pipeline.set_terms(updated)

    def retry(self, row, provider):
        current = self.pipeline._config
        client = self.pipeline._translator
        if not current.online or provider not in self.providers(row):
            return tr("chat.failed")
        settings = self.config
        source = row.source_lang
        if not source:
            own = _LANG_CODE_TO_LINGUA.get(settings.own_language)
            detected = ChatLanguageDetector(own_language=own).detect(row.original.text)
            if detected and detected != ChatLanguageDetector.UNKNOWN:
                source = _language_code(detected)
        if (
            current is not self.pipeline._config
            or client is not self.pipeline._translator
            or provider not in self.providers(row)
        ):
            return tr("chat.failed")
        result = client.translate(row.original.text, settings.target_language, source or None, provider=provider)
        return result.translated if result.success and current is self.pipeline._config else tr("chat.failed")


def backend_summary(online, fallback, priority, values):
    from app.translator import all_providers, resolve_order

    if not online:
        return tr("chat.local")
    configured = {s.id: s.display_name for s in all_providers() if s.is_configured(values(s.id))}
    chain = resolve_order(priority, configured) if fallback else [priority]
    return " → ".join(configured[k] for k in chain if k in configured) or tr("chat.no_client")
