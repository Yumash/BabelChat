"""Settings shared by both desktop entry points."""

from copy import deepcopy

from lingua import Language

from app.config import AppConfig, capture_fields, enabled_channels, resolve_chatlog_path
from app.pipeline import PipelineConfig

_LANG_CODE_TO_LINGUA: dict[str, Language] = {
    "EN": Language.ENGLISH,
    "RU": Language.RUSSIAN,
    "DE": Language.GERMAN,
    "FR": Language.FRENCH,
    "ES": Language.SPANISH,
    "IT": Language.ITALIAN,
    "PT": Language.PORTUGUESE,
    "PL": Language.POLISH,
    "NL": Language.DUTCH,
    "UK": Language.UKRAINIAN,
    "TR": Language.TURKISH,
    "ZH": Language.CHINESE,
    "JA": Language.JAPANESE,
    "KO": Language.KOREAN,
    "SV": Language.SWEDISH,
    "DA": Language.DANISH,
    "FI": Language.FINNISH,
    "CS": Language.CZECH,
    "RO": Language.ROMANIAN,
    "HU": Language.HUNGARIAN,
    "BG": Language.BULGARIAN,
    "EL": Language.GREEK,
}


def _build_pipeline_config(config: AppConfig, on_token=None) -> PipelineConfig:
    """Convert AppConfig to PipelineConfig."""
    chatlog = resolve_chatlog_path(config)
    own_lang = _LANG_CODE_TO_LINGUA.get(config.own_language, Language.ENGLISH)

    channels = enabled_channels(config)

    return PipelineConfig(
        chatlog_path=chatlog,
        providers=deepcopy(config.providers),
        online=config.online is True,
        share_whispers=config.share_whispers is True,
        fallback=config.fallback is True,
        strict_screen=True,
        guild_terms=dict(config.guild_terms) if isinstance(config.guild_terms, dict) else {},
        translator_priority=config.translator_priority,
        target_lang=config.target_language,
        own_language=own_lang,
        enabled_channels=channels,
        skip_own_messages=config.skip_own_messages,
        translation_enabled=config.translation_enabled_default,
        **capture_fields(config, on_token),
    )


class ReplyClient:
    """Supply the player's language even to providers without auto-detection."""

    def __init__(self, config):
        from app.translator import TranslatorService

        self.service = TranslatorService.from_config(config)
        self.source = config.own_language

    def cancel(self):
        self.service.cancel()

    def translate(self, text, target_lang):
        return self.service.translate(text, target_lang, self.source)

    def clipboard(self, text, target_lang):
        from app.detector import ChatLanguageDetector
        from app.translation_stage import _language_code

        source = self.source
        found = ChatLanguageDetector(_LANG_CODE_TO_LINGUA.get(source, Language.ENGLISH)).detect(text)
        if found and found != ChatLanguageDetector.UNKNOWN:
            source = _language_code(found) or source
        return self.service.translate(text, target_lang, source)
