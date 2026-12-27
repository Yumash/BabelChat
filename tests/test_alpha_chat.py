"""Release scenarios, including the boundary before a network request."""

from types import SimpleNamespace

import pytest

from app.chat_tools import ChatTools, example
from app.config import AppConfig
from app.ocr_parse import frame_from_lines
from app.party import command, parse_terms, replies
from app.pipeline import TranslationPipeline
from app.runtime import ReplyClient, _build_pipeline_config
from app.translators.base import FAILURE, failed
from app.translators.service import TranslatorService


@pytest.fixture
def live(tmp_path):
    cfg = AppConfig(translator_priority="mymemory")
    runtime = _build_pipeline_config(cfg)
    runtime.db_path = str(tmp_path / "local.db")
    inbox = []
    pipeline = TranslationPipeline(runtime, inbox.append)
    yield pipeline, cfg, inbox
    pipeline._delivery = None
    pipeline.stop()


def send(pipeline, *lines):
    for entry in frame_from_lines(list(lines), join_wrapped=False):
        if entry.msg:
            pipeline._on_screen_line(entry.msg.to_log_line())


@pytest.mark.parametrize(
    "line",
    [
        "12:30:01 [W] [90:Ren-Def:3]: hello",
        "[Whisper] [90:Alice-Realm:3]: secret",
        "[W From] Alice: hi",
        "[Whisper From] [Alice]: secret",
        "[Whisper to] Bob: secret",
        "[BN Whisper] Alice: secret",
        "[W To] Bob: secret",
        "[ЛС] Alice: hello",
        "[W] Alice: secret",
        "[Whisper] Alice: secret",
        "[Alice] whispers: secret",
        "To [Alice]: secret",
    ],
)
def test_private_text_and_notification_stay_local(live, monkeypatch, line):
    p, cfg, inbox = live
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    sent = []

    def intercept(text, target_lang, source_lang=None, context=None):
        sent.append(text)
        return failed(text, target_lang, source_lang, FAILURE.NO_BACKEND)

    monkeypatch.setattr(p._translator, "translate", intercept)
    send(
        p, line, "[Party] [Alice]: Please wait for the other players before starting the fight", "private notification"
    )
    assert inbox[0].original.is_whisper
    assert ChatTools(p, cfg).providers(inbox[0]) == ()
    assert len(sent) == 1 and "other players" in sent[0] and "private" not in sent[0]


def test_settings_revoke_queued_work_and_avoid_silent_fallback(live):
    p, cfg, _ = live
    assert not p.active_providers
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    assert p.active_providers == ("mymemory",)
    queue = []
    p._delivery = SimpleNamespace(submit=queue.append)
    p._started = True
    sent = []
    p._translator.translate = lambda *a, **kw: sent.append(a)
    send(p, "[Party] [Bob]: Wait for the other players before you start the fight")
    assert len(queue) == 1
    cfg.translator_priority = "deepl"
    p.update_config(_build_pipeline_config(cfg))
    queue.pop()()
    assert not sent and not p.active_providers
    cfg.fallback = True
    p.update_config(_build_pipeline_config(cfg))
    assert p.active_providers == ("mymemory",)


def test_reply_has_source_and_replaced_client_cannot_send():
    client = ReplyClient(AppConfig(online=True, translator_priority="mymemory", own_language="RU"))
    calls = []

    def intercept(text, target_lang, source_lang):
        calls.append((text, target_lang, source_lang))
        return failed(text, target_lang, source_lang, FAILURE.NO_BACKEND)

    client.service._backends["mymemory"] = SimpleNamespace(translate=intercept)
    client.translate("Привет", "EN")
    client.cancel()
    client.translate("Личное", "EN")
    assert calls == [("Привет", "EN", "RU")]


def test_local_instructions_and_history(live, monkeypatch):
    p, cfg, inbox = live
    monkeypatch.setattr(TranslatorService, "translate", lambda *a, **kw: pytest.fail("network"))
    send(p, "[Party] [Bob]: pull boss 1", "[Party] [Bob]: don't pull boss 2")
    assert [row.translation.translated for row in inbox] == ["Пуль босса 1", "Не пули босса 2"]
    assert command("do not pull", "RU") != command("pull", "RU")
    assert command("do not pull in 3", "RU") is None
    assert command("pull in 10", "RU") == "Начинаем через 10 с"
    assert command("Can you pull the lever?", "RU") is None
    assert all(example(code) for code in ("EN", "RU", "ES"))
    assert replies("Can you heal?", "EN")[0][1].endswith("healer.")
    assert replies("Can you heal?", "RU")[0][1].startswith("Да")
    assert not replies("Can you heal?", "JA")
    tools = ChatTools(p, cfg)
    assert len(tools.snapshot("boss")[1]) == 2
    for _ in range(110):
        p.session.record(inbox[0])
    assert len(tools.snapshot()[1]) == 100
    p.session.clear()
    assert not tools.snapshot()[1]


def test_dictionary_rejects_bad_import_before_replacing(live, monkeypatch, tmp_path):
    p, cfg, inbox = live
    path = str(tmp_path / "profile.json")
    save = AppConfig.save
    monkeypatch.setattr(AppConfig, "save", lambda self: save(self, path))
    tools = ChatTools(p, cfg)
    tools.apply_terms(parse_terms('{"Snow":"Северная башня"}'))
    for data in ['{"a":"b","A":"c"}', '{"x":"1","x":"2"}', "[]", '{"x":true}', "[" * 1300 + "]" * 1300]:
        with pytest.raises(ValueError):
            tools.apply_terms(parse_terms(data))
    send(p, "[Guild] [Bob]: Snow")
    assert inbox[-1].translation.translated == "Северная башня"
    assert AppConfig.load(path).guild_terms == cfg.guild_terms == {"Snow": "Северная башня"}
    assert "Bob" not in (tmp_path / "profile.json").read_text(encoding="utf-8")


def test_session_dialog_with_actual_chat(live, monkeypatch):
    pytest.importorskip("PyQt6")
    from PyQt6.QtWidgets import QApplication

    from app.history_qt import History

    app = QApplication.instance() or QApplication([])
    p, cfg, _ = live
    send(p, "[Party] [Bob]: Can you change to heal?")
    view = History(p, cfg)
    assert view.choices.count() >= 3 and not view.send.isEnabled()
    copied = []
    monkeypatch.setattr(view, "copy_text", copied.append)
    view.quick.click()
    assert copied == ["Yes, I can switch to healer."]
    view.clear()
    assert view.list.count() == 0
    view.close()
    app.processEvents()


def test_focus_loss_discards_waiting_request_and_does_not_read_log(live):
    p, cfg, _ = live
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    p._started = True
    queued = []
    sent = []
    p._delivery = SimpleNamespace(submit=queued.append)
    p._translator.translate = lambda *a, **kw: sent.append(a)
    send(p, "[Party] [Bob]: Wait for the other players before you start the fight")
    p._on_ocr_problem("ocr_paused")
    p._on_ocr_problem("")
    queued.pop()()
    p._on_ocr_problem("ocr_no_region")
    assert not p._watcher.is_running and not sent


def test_guard_checks_window_and_overlap_twice(monkeypatch):
    import numpy as np

    from app import screen_guard
    from app.ocr_capture import CaptureUnavailable, MssCapture, OcrRegion

    capture = MssCapture()
    monitor = dict(width=100, height=100, left=0, top=0)
    region = OcrRegion(0, 0, 0.2, 0.3, px=(100, 100))
    shot = SimpleNamespace(bgra=np.zeros((30, 20, 4), dtype=np.uint8).tobytes(), height=30, width=20)
    capture._sct = SimpleNamespace(monitors=[monitor, monitor], grab=lambda box: shot)
    monkeypatch.setattr(capture, "start", lambda: None)
    monkeypatch.setattr(capture, "stop", lambda: None)
    handles = iter([None, 1, 2, 1, 1])
    monkeypatch.setattr(screen_guard, "game_window", lambda box: next(handles))
    for _ in range(2):
        with pytest.raises(PermissionError):
            capture.grab(region, guarded=True)
    assert capture.grab(region, guarded=True).shape == (30, 20, 3)
    monitor["width"] = 80
    with pytest.raises(CaptureUnavailable):
        capture.grab(region, guarded=True)


def test_rollover_and_late_result_after_clear(live, monkeypatch):
    from dataclasses import replace

    from app import session_chat

    p, _, inbox = live
    now = [0.0]
    monkeypatch.setattr(session_chat, "monotonic", lambda: now[0])
    send(p, "[Guild] [Bob]: kick next")
    assert p.session.snapshot()[1]["translated"] == 1
    now[0] = 301
    assert not p.session.snapshot()[1]
    p.session.clear()
    p.session.record(replace(inbox[0], is_update=True))
    assert not p.session.snapshot()[0]


def test_retranslation_rechecks_permission_after_detection(live, monkeypatch):
    from app.detector import ChatLanguageDetector

    p, cfg, inbox = live
    send(p, "[Party] [Bob]: kick next")
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    tools = ChatTools(p, cfg)
    inbox[0].source_lang = ""

    def revoke(*args):
        cfg.online = False
        p.update_config(_build_pipeline_config(cfg))
        return None

    monkeypatch.setattr(ChatLanguageDetector, "detect", revoke)
    monkeypatch.setattr(TranslatorService, "translate", lambda *a, **kw: pytest.fail("revoked"))
    assert tools.retry(inbox[0], "mymemory")
    assert not cfg.online


def test_replay_closes_real_pipeline_and_reports_an_unexpected_provider_request():
    import runpy
    from pathlib import Path

    import numpy as np

    replay = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/replay_chat.py"))["replay"]

    calls = iter([[], [(4, 4, 650, 32, "[Guild] Alice: Please wait for the missing healer before starting", 0.99)]])
    engine = SimpleNamespace(recognise=lambda _: next(calls))
    frame = np.zeros((80, 950, 3), dtype=np.uint8)
    report = replay(engine, [(frame, []), (frame, [])], ["healer"])
    assert report["frames_with_mismatch"] == [1]
    assert report["requests"] == report["forbidden"] == 1


def test_cancel_during_http_failure_does_not_repeat(live, monkeypatch):
    import requests

    p, cfg, inbox = live
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    client = p._translator
    calls = []

    def timeout(*args, **kwargs):
        calls.append(1)
        cfg.online = False
        p.update_config(_build_pipeline_config(cfg))
        raise requests.Timeout()

    monkeypatch.setattr(client._backends["mymemory"]._session, "get", timeout)
    assert not client.translate("private message", "RU", "EN").success
    assert len(calls) == 1


def test_private_replay_obeys_live_policy(live, monkeypatch):
    p, cfg, inbox = live
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    send(p, "[W] Alice: kick next")
    cfg.share_whispers = True
    monkeypatch.setattr(TranslatorService, "translate", lambda *a, **k: pytest.fail("private"))
    tools = ChatTools(p, cfg)
    assert not tools.providers(inbox[0])
    tools.retry(inbox[0], "mymemory")


def test_same_words_in_private_and_party_chat(live):
    p, _, inbox = live
    send(p, "[W] Alice: kick next", "[Party] Alice: kick next")
    assert len(inbox) == 2 and inbox[1].translation.success
    assert p.session.snapshot()[1]["skipped"] == 1


def test_all_own_languages_round_trip():
    from app.detector import SUPPORTED_LANGUAGES
    from app.languages import LANGUAGES
    from app.translation_stage import _language_code

    for code in LANGUAGES:
        own = _build_pipeline_config(AppConfig(own_language=code)).own_language
        assert own in SUPPORTED_LANGUAGES and _language_code(own) == code


def test_toggle_does_not_revive_queued_text(live):
    p, cfg, _ = live
    cfg.online = True
    p.update_config(_build_pipeline_config(cfg))
    p._started = True
    queued = []
    p._delivery = SimpleNamespace(submit=queued.append)
    p._translator.translate = lambda *a, **kw: pytest.fail("stale request")
    send(p, "[Party] [Bob]: Wait for the other players before you start the fight")
    p.translation_enabled = False
    p.translation_enabled = True
    queued.pop()()


def test_trace_records_only_ocr_metadata_and_expires_latency(live, tmp_path, monkeypatch):
    from app import debug_log, session_chat

    p, _, inbox = live
    path = tmp_path / "trace.log"
    debug_log.configure(True, path)
    try:
        send(p, "[W] Alice: private message")
    finally:
        debug_log.configure(False, path)
    trace = path.read_text(encoding="utf-8")
    assert "15 chars" in trace and "Alice" not in trace and "private message" not in trace
    p.set_terms({"wipe": "regroup"})
    send(p, "[Party] Bob: wipe")
    assert inbox[-1].translation.translated == "regroup"
    p.session.record(inbox[-1], 0.125)
    assert p.session.snapshot()[2] == 125
    now = session_chat.monotonic()
    monkeypatch.setattr(session_chat, "monotonic", lambda: now + 301)
    assert p.session.snapshot()[2] is None


def test_deepl_sdk_does_not_repeat_cancelled_request(monkeypatch):
    from requests import Session

    service = TranslatorService({"deepl": {"api_key": "test-key"}}, "deepl", fallback=False)
    calls = []

    def unavailable(*args, **kwargs):
        calls.append(service.cancelled)
        service.cancel()
        return SimpleNamespace(status_code=503, text="{}", close=lambda: None)

    monkeypatch.setattr(Session, "send", unavailable)
    assert not service.translate("wait for me", "RU", "EN").success
    assert calls == [False]
