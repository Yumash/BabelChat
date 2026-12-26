"""Three things one live session turned up.

A refusal shown as a translation. GigaChat answers 200 with a paragraph about
what it will not discuss, and that paragraph went into the overlay where the
translation belongs — for a one-word message.

A word sent abroad for no reason. lingua read "сука" as Belarusian, so it was
treated as a foreign language and sent to a translation service. Bulgarian and
Ukrainian were already excused for a Russian-speaking user; Belarusian was not,
for no reason anyone wrote down.

"""

from __future__ import annotations

import pathlib

import pytest

from app.translators.gigachat_provider import REFUSED, looks_like_a_refusal

REFUSAL = (
    "Как и любая языковая модель, GigaChat не обладает собственным мнением и не транслирует "
    "мнение своих разработчиков. Ответ сгенерирован нейросетевой моделью, обученной на открытых "
    "данных, в которых может содержаться неточная или ошибочная информация. Во избежание "
    "неправильного толкования, разговоры на некоторые темы временно ограничены."
)


# ── a refusal is not a translation ───────────────────────────────────────────


def test_the_paragraph_the_overlay_showed_is_recognised():
    assert looks_like_a_refusal("сука", REFUSAL) is True


def test_a_real_translation_about_language_models_is_not_a_refusal():
    """Matching on the wording alone would flag this, and someone discussing
    machine translation in guild chat is not a rare event."""
    source = "as a language model it translates text between languages"
    reply = "как языковая модель, она переводит текст между языками"

    assert looks_like_a_refusal(source, reply) is False


def test_a_short_reply_is_never_a_refusal():
    """Length is the other half of the test: a refusal is a canned paragraph
    and dwarfs the chat line that provoked it."""
    assert looks_like_a_refusal("hello", "привет") is False


def test_a_terse_phrase_rendered_at_length_is_not_a_refusal():
    """The length test on its own would flag this, and an LLM expanding two
    letters into a polite sentence is exactly what an LLM does. Both halves
    have to be present, which is what this pins."""
    source = "ty"
    reply = "спасибо большое, это было очень приятно с вашей стороны"

    assert len(reply) > len(source) * 3 + 40, "the fixture no longer exercises the length branch"
    assert looks_like_a_refusal(source, reply) is False


def test_an_ordinary_translation_of_a_long_message_survives():
    long_source = "we need two more damage dealers for the mythic plus key, whisper me if interested"
    long_reply = "нам нужны ещё два дамагера на ключ, пишите в шёпот если интересно"

    assert looks_like_a_refusal(long_source, long_reply) is False


def test_the_provider_reports_a_refusal_rather_than_passing_it_on():
    """The whole point: a 200 carrying a refusal must leave the provider as a
    failure, so the registry tries the next one — MyMemory has no opinion about
    the word it was handed."""
    from app.translators.base import RetryPolicy
    from app.translators.gigachat_provider import CHAT_URL, OAUTH_URL, GigaChatBackend
    from tests.translator_fakes import FakeResponse, FakeSession

    backend = GigaChatBackend("key", retry=RetryPolicy(attempts=1, delay=0))
    session = FakeSession()
    backend._session = session
    session.script(OAUTH_URL, FakeResponse(200, {"access_token": "t", "expires_at": 9e12}))
    session.script(CHAT_URL, FakeResponse(200, {"choices": [{"message": {"content": REFUSAL}}]}))

    result = backend.translate("сука", "RU")

    assert result.success is False
    assert result.error == REFUSED
    assert result.translated == "сука", "the original has to survive"
    assert "языковая модель" not in (result.translated or "")


def test_the_overlay_has_something_short_to_say_instead():
    from app.locales import LANGUAGE_MODULES

    for language, module in LANGUAGE_MODULES.items():
        assert "overlay.refused" in module.STRINGS, f"no {language} copy"
        assert len(module.STRINGS["overlay.refused"]) < 60, f"the {language} note is not short"


# ── Belarusian is not a foreign language to a Russian speaker ────────────────


@pytest.mark.parametrize("text", ["сука", "прывітанне", "дзякуй", "як справы"])
def test_short_cyrillic_read_as_belarusian_is_left_alone(text):
    """Bulgarian and Ukrainian were already excused; Belarusian was not, and
    that is how a one-word message ended up at a translation service."""
    from lingua import Language

    from app.detector import ChatLanguageDetector

    assert ChatLanguageDetector(Language.RUSSIAN).detect(text) is None


def test_an_actually_foreign_language_is_still_translated():
    """The excuse must not become a blanket "never translate anything"."""
    from lingua import Language

    from app.detector import ChatLanguageDetector

    assert ChatLanguageDetector(Language.RUSSIAN).detect("hello everyone lfm dps") == Language.ENGLISH


def test_the_new_colour_escape_is_stripped():
    """`|cnIQ4:` — colour by NAME rather than by hex — is what a keystone link
    carries now. Only the eight-hex-digit form was stripped, so the overlay
    showed `|cnIQ4:[Ключ: Арена Шрама Бездны (2)] есть кто?` verbatim."""
    from app.parser import _RE_COLOR_CODES

    raw = "|cnIQ4:|Hkeystone:180653:585:2:165:0:0:0:0|h[Ключ: Арена Шрама Бездны (2)]|h|r есть кто?"

    cleaned = _RE_COLOR_CODES.sub("", raw)

    assert "|cn" not in cleaned
    assert "IQ4" not in cleaned
    assert "|Hkeystone:" in cleaned, "the hyperlink itself must survive — it is what the link is"
    assert cleaned.endswith("есть кто?")


def test_the_old_colour_escape_still_goes():
    from app.parser import _RE_COLOR_CODES

    assert _RE_COLOR_CODES.sub("", "|cff3fc7ebИмя-Сервер|r: привет") == "Имя-Сервер: привет"


def test_a_bare_pipe_in_ordinary_text_is_left_alone():
    """Players type pipes. Widening the pattern until it eats them would be a
    different bug with the same symptom."""
    from app.parser import _RE_COLOR_CODES

    assert _RE_COLOR_CODES.sub("", "a | b |cn| c") == "a | b |cn| c"


def chain_of(*backends):
    """A TranslatorService with a fixed order, for testing what it does with
    results rather than how it sorts providers.

    `active_ids` is a property computed from the registry of real providers, so
    a fake cannot be put in the order any other way — and the alternative,
    registering fakes globally, leaks between tests.
    """
    from app.translators.service import TranslatorService

    class Fixed(TranslatorService):
        def __init__(self, mapping):
            super().__init__(online=False)
            self._backends = mapping

        @property
        def active_ids(self):
            return tuple(self._backends)

    return Fixed({name: backend for name, backend in backends})


def test_a_refusal_is_what_the_user_is_told_even_though_it_was_not_last():
    """The keyless fallback is always last, so its failure is what the chain
    returned — and "the translator declined this message" was unreachable
    however often it happened. A refusal explains itself; a network error at
    the end of the chain does not explain the refusal at the start of it."""
    from app.translators.base import FAILURE, failed

    class Declines:
        def translate(self, text, target_lang, source_lang=None):
            return failed(text, target_lang, source_lang, REFUSED, "declines")

    class Unreachable:
        def translate(self, text, target_lang, source_lang=None):
            return failed(text, target_lang, source_lang, FAILURE.RETRIES, "unreachable")

    result = chain_of(("declines", Declines()), ("unreachable", Unreachable())).translate("сука", "RU")

    assert result.success is False
    assert result.error == REFUSED, f"the chain reported {result.error!r} instead of the refusal"
    assert result.translated == "сука"


def test_a_provider_that_succeeds_after_a_refusal_still_wins():
    """Remembering the refusal must not stop the next provider being used —
    MyMemory has no opinion about the word it was handed, and a translation
    beats an explanation."""
    from app.translators.base import TranslationResult, failed

    class Declines:
        def translate(self, text, target_lang, source_lang=None):
            return failed(text, target_lang, source_lang, REFUSED, "declines")

    class Obliges:
        def translate(self, text, target_lang, source_lang=None):
            return TranslationResult(
                original=text,
                translated="перевод",
                source_lang="",
                target_lang=target_lang,
                success=True,
                backend="obliges",
            )

    result = chain_of(("declines", Declines()), ("obliges", Obliges())).translate("сука", "RU")

    assert result.success is True
    assert result.translated == "перевод"


def test_an_ordinary_failure_is_still_the_last_one():
    """Only a refusal is promoted. Otherwise the first thing that went wrong
    would mask everything after it, and the last failure is usually the most
    informative one about why nothing worked."""
    from app.translators.base import FAILURE, failed

    class Quota:
        def translate(self, text, target_lang, source_lang=None):
            return failed(text, target_lang, source_lang, FAILURE.QUOTA, "quota")

    class Network:
        def translate(self, text, target_lang, source_lang=None):
            return failed(text, target_lang, source_lang, FAILURE.RETRIES, "network")

    result = chain_of(("quota", Quota()), ("network", Network())).translate("hello", "RU")

    assert result.error == FAILURE.RETRIES


def test_the_refusal_code_has_exactly_one_definition():
    """It was spelled out in two modules that both have to agree, which is the
    same shape as the addon-and-scanner anchor pair — two literals that must
    match are two literals that will eventually not."""

    from app.translators.base import FAILURE

    assert REFUSED == FAILURE.REFUSED

    translators = pathlib.Path(__file__).resolve().parent.parent / "app" / "translators"
    literal = 0
    for path in translators.glob("*.py"):
        literal += path.read_text(encoding="utf-8").count('"provider_refused"')

    assert literal == 1, f'"provider_refused" is written out {literal} times; it should be defined once'
