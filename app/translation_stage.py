"""The translating half of the pipeline.

A line reaches this stage only after the pipeline has let it through: it comes
from a source that is running, it is not a duplicate, its channel is switched
on, and it is not the player's own message. From here on the question is one:
what translation, if any, does this text get, and in what order are the cheap
answers tried before the paid one.

    phrasebook       whole known phrases, no network
    cache            translated before in this session's database
    translator       the configured provider, the only slow step

The stage is a function with its collaborators passed in, so it imports no
widget toolkit and is tested through the pipeline like any other part of it.
"""

from __future__ import annotations

import logging
from collections.abc import Iterator
from dataclasses import dataclass
from typing import TYPE_CHECKING

from lingua import Language

from app.cache import TranslationCache
from app.detector import ChatLanguageDetector
from app.glossary import expand_wow_terms
from app.parser import ChatMessage
from app.phrasebook import lookup as phrasebook_lookup
from app.phrasebook import lookup_abbreviation as phrasebook_abbrev
from app.slang import expand_slang
from app.text_utils import restore_tokens, strip_for_translation
from app.translator import TranslationResult, TranslatorService

if TYPE_CHECKING:
    from app.pipeline import PipelineConfig

logger = logging.getLogger(__name__)

# Max characters to show in log preview messages
_LOG_PREVIEW = 60

# Context string sent to the translator for domain-aware translation
_DEEPL_CONTEXT = "World of Warcraft multiplayer game raid group chat"

# Lingua Language -> DeepL language code mapping
_LINGUA_TO_DEEPL: dict[Language, str] = {
    Language.ENGLISH: "EN",
    Language.RUSSIAN: "RU",
    Language.GERMAN: "DE",
    Language.FRENCH: "FR",
    Language.SPANISH: "ES",
    Language.ITALIAN: "IT",
    Language.PORTUGUESE: "PT",
    Language.POLISH: "PL",
    Language.DUTCH: "NL",
    Language.SWEDISH: "SV",
    Language.DANISH: "DA",
    Language.FINNISH: "FI",
    Language.CZECH: "CS",
    Language.ROMANIAN: "RO",
    Language.HUNGARIAN: "HU",
    Language.BULGARIAN: "BG",
    Language.GREEK: "EL",
    Language.TURKISH: "TR",
    Language.UKRAINIAN: "UK",
    Language.JAPANESE: "JA",
    Language.KOREAN: "KO",
    Language.CHINESE: "ZH",
    Language.ESTONIAN: "ET",
    Language.LATVIAN: "LV",
    Language.LITHUANIAN: "LT",
    Language.SLOVENE: "SL",
    Language.SLOVAK: "SK",
    Language.INDONESIAN: "ID",
    Language.BOKMAL: "NB",
}


@dataclass
class TranslatedMessage:
    """A chat message with its translation."""

    original: ChatMessage
    translation: TranslationResult | None
    source_lang: str = ""
    msg_id: int = 0  # unique ID for streaming updates
    is_update: bool = False  # True when this replaces a previous msg_id


def _language_code(detected: Language) -> str:
    """The translator's code for a detected language, or "" to let it detect."""
    return _LINGUA_TO_DEEPL.get(detected, "")


def _phrase_hit(msg: ChatMessage, text: str, translated: str, source_lang: str, target_lang: str) -> TranslatedMessage:
    result = TranslationResult(
        original=text,
        translated=translated,
        source_lang=source_lang,
        target_lang=target_lang,
        success=True,
    )
    return TranslatedMessage(original=msg, translation=result, source_lang=source_lang)


def run_translation(
    msg: ChatMessage,
    cleaned_text: str,
    *,
    config: PipelineConfig,
    detector: ChatLanguageDetector,
    cache: TranslationCache,
    translator: TranslatorService,
    msg_id: int,
) -> Iterator[TranslatedMessage]:
    """Yield the original before doing any provider work.

    The first is the original, shown at once; the second, when there is one,
    replaces it by `msg_id`. An instant answer (phrasebook, cache) is a single
    message. Translation may be skipped for text in the player's own language.
    """
    target_lang = config.target_lang

    from app.party import command

    local = command(cleaned_text, target_lang)
    if local is None:
        local = next((v for k, v in config.guild_terms.items() if k.casefold() == cleaned_text.casefold()), None)
    if local:
        yield _phrase_hit(msg, cleaned_text, local, "", target_lang)
        return

    # Check abbreviations before language detection (catches short gg/ty/bb
    # that would fail MIN_TEXT_LENGTH in the detector)
    abbrev_hit = phrasebook_abbrev(cleaned_text, target_lang)
    if abbrev_hit is not None:
        yield _phrase_hit(msg, cleaned_text, abbrev_hit, "", target_lang)
        return

    source_lang = ""
    detected = detector.detect(cleaned_text)
    if detected is None:
        # Own language or skip-phrase — emit without translation
        logger.debug("Skip (own lang / skip-phrase): %r", cleaned_text[:_LOG_PREVIEW])
        yield TranslatedMessage(original=msg, translation=None)
        return

    # UNKNOWN = lingua couldn't determine, let DeepL auto-detect
    if detected == ChatLanguageDetector.UNKNOWN:
        logger.debug("Translating (auto-detect)→%s: %r", target_lang, cleaned_text[:_LOG_PREVIEW])
    else:
        source_lang = _language_code(detected)
        if not source_lang:
            # Lingua detected a language not in DeepL map — let DeepL
            # auto-detect instead of skipping.
            logger.debug(
                "Translating (auto-detect, lingua=%s)→%s: %r",
                detected,
                target_lang,
                cleaned_text[:_LOG_PREVIEW],
            )
        else:
            logger.debug("Translating %s→%s: %r", source_lang, target_lang, cleaned_text[:_LOG_PREVIEW])

    # Check phrasebook (instant, no API call)
    phrasebook_hit = phrasebook_lookup(cleaned_text, source_lang, target_lang)
    if phrasebook_hit is not None:
        yield _phrase_hit(msg, cleaned_text, phrasebook_hit, source_lang, target_lang)
        return

    cache_source = source_lang or f"AUTO:{_language_code(config.own_language)}"
    cached = cache.get(cleaned_text, cache_source, target_lang)
    if cached is not None:
        yield _phrase_hit(msg, cleaned_text, cached, source_lang, target_lang)
        return

    yield TranslatedMessage(original=msg, translation=None, source_lang=source_lang, msg_id=msg_id)

    # Another occurrence may have been translated while this one was queued.
    cached = cache.get(cleaned_text, cache_source, target_lang)
    if cached is not None:
        hit = _phrase_hit(msg, cleaned_text, cached, source_lang, target_lang)
        hit.msg_id = msg_id
        hit.is_update = True
        yield hit
        return

    if not config.online:
        return

    # Strip URLs, WoW markers before translation
    text_to_translate, replacements = strip_for_translation(cleaned_text)

    # Expand gaming slang to plain English so DeepL can understand
    expanded = expand_slang(text_to_translate)
    if expanded != text_to_translate:
        logger.debug("Slang expanded: %r → %r", text_to_translate[:_LOG_PREVIEW], expanded[:_LOG_PREVIEW])
        text_to_translate = expanded

    # Expand WoW-specific terms (context-gated: 2+ gaming terms required)
    wow_expanded = expand_wow_terms(text_to_translate)
    if wow_expanded != text_to_translate:
        logger.debug("WoW terms expanded: %r → %r", text_to_translate[:_LOG_PREVIEW], wow_expanded[:_LOG_PREVIEW])
        text_to_translate = wow_expanded

    # Translate via API when the caller resumes the stream.
    src_display = source_lang or "auto"
    # Provider name, not "DeepL": the chain has four backends now.
    logger.debug("Translating %s→%s: %r", src_display, target_lang, text_to_translate[:_LOG_PREVIEW])
    result = translator.translate(
        text_to_translate,
        target_lang=target_lang,
        source_lang=source_lang or None,
        context=_DEEPL_CONTEXT,
    )
    translated_preview = result.translated[:_LOG_PREVIEW] if result.translated else ""
    logger.debug(
        "Result from %s: success=%s, translated=%r",
        result.backend,
        result.success,
        translated_preview,
    )

    # If DeepL auto-detected own language, skip (e.g. "zerg" detected as RU)
    own_deepl = _language_code(config.own_language)
    if result.success and not source_lang and result.source_lang == own_deepl:
        logger.debug("Translator detected own lang (%s), skipping: %r", own_deepl, cleaned_text[:_LOG_PREVIEW])
        return

    # Restore preserved tokens in translated text
    if result.success and replacements:
        restored = restore_tokens(result.translated, replacements)
        result = TranslationResult(
            original=cleaned_text,
            translated=restored,
            source_lang=result.source_lang,
            target_lang=result.target_lang,
            success=True,
        )

    if result.success and getattr(translator, "cancelled", False) is not True:
        cache.put(cleaned_text, cache_source, target_lang, result.translated)

    yield TranslatedMessage(original=msg, translation=result, source_lang=source_lang, msg_id=msg_id, is_update=True)
