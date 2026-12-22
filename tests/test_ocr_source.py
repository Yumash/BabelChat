"""The screen (OCR) chat source: config defaults, pipeline wiring, watcher loop.

Nothing here needs a display, a GPU, a Wayland session or an OCR model. The
watcher is driven with a scripted capture and a scripted engine, so what is
under test is the loop's own behaviour: what it reports, what it stays quiet
about, and what it says when it cannot work.
"""

from __future__ import annotations

import json
import threading
import time
from unittest.mock import patch

import numpy as np
import pytest
from lingua import Language

import app.ocr_reader as ocr_reader
from app.config import AppConfig
from app.dedup import DeduplicationBuffer
from app.ocr_capture import CaptureUnavailable, OcrRegion
from app.ocr_engine import OcrUnavailable, create_engine, script_for_language
from app.ocr_reader import OcrChatWatcher, OcrSettings
from app.parser import Channel, parse_line
from app.pipeline import PipelineConfig, TranslationPipeline
from app.translator import TranslationResult

# ── config ───────────────────────────────────────────────────────────────────


def test_a_new_install_reads_the_screen_not_the_game() -> None:
    assert AppConfig().capture_source == "ocr"


def test_an_existing_config_without_capture_source_reads_the_screen(tmp_path) -> None:
    """A 3.4.0 config has no key; hard OCR-only must not open the game process."""
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"own_language": "EN"}), encoding="utf-8")
    assert AppConfig.load(str(path)).capture_source == "ocr"


def test_a_saved_memory_choice_is_forced_to_the_screen(tmp_path) -> None:
    """An early beta that still wrote capture_source=memory must not keep it."""
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"capture_source": "memory"}), encoding="utf-8")
    assert AppConfig.load(str(path)).capture_source == "ocr"


def test_an_explicit_ocr_choice_survives_loading(tmp_path) -> None:
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"capture_source": "ocr"}), encoding="utf-8")
    assert AppConfig.load(str(path)).capture_source == "ocr"


def test_migration_never_defaults_capture_source_to_memory() -> None:
    """NEGATIVE: restoring setdefault(..., \"memory\") would reopen the process."""
    import inspect

    from app import config as config_mod

    src = inspect.getsource(config_mod._migrate_capture_source)
    assert 'setdefault("capture_source", "memory")' not in src
    assert 'data["capture_source"] = "ocr"' in src


# ── region ───────────────────────────────────────────────────────────────────


def test_a_region_survives_a_round_trip_through_json() -> None:
    region = OcrRegion(0.05, 0.6, 0.3, 0.25, monitor=1, abs=(100, 600, 800, 300))
    assert OcrRegion.from_dict(json.loads(json.dumps(region.to_dict()))) == region


@pytest.mark.parametrize(
    "data",
    [None, {}, {"x": 0, "y": 0}, {"x": 0, "y": 0, "w": 0, "h": 0.5}, {"x": "a", "y": 0, "w": 1, "h": 1}],
)
def test_a_broken_region_is_no_region(data) -> None:
    assert OcrRegion.from_dict(data) is None


def test_a_region_is_clamped_into_the_screen() -> None:
    region = OcrRegion.from_dict({"x": -0.5, "y": 2.0, "w": 3.0, "h": 0.5})
    assert region is not None
    assert (region.x, region.y, region.w) == (0.0, 1.0, 1.0)


def test_crop_takes_the_right_pixels_whatever_the_resolution() -> None:
    region = OcrRegion(0.25, 0.5, 0.5, 0.25)
    for width, height in ((1920, 1080), (3840, 2160)):
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        crop = region.crop(frame)
        assert crop.shape[1] == pytest.approx(width * 0.5, abs=2)
        assert crop.shape[0] == pytest.approx(height * 0.25, abs=2)


# ── engine selection ─────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    ("language", "script"),
    [
        ("RU", "eslav"),
        ("ru", "eslav"),
        ("DE", "latin"),
        ("KO", "korean"),
        ("JA", "japan"),
        ("EN", "default"),
        ("XX", "default"),
        ("", "default"),
    ],
)
def test_the_script_follows_the_users_language(language: str, script: str) -> None:
    assert script_for_language(language) == script


def _unavailable(reason: str):
    def factory(_script: str):
        raise OcrUnavailable(reason)

    return factory


def test_no_engine_is_reported_with_every_reason() -> None:
    with (
        patch("app.ocr_engine.RapidOcrEngine", _unavailable("no rapidocr")),
        patch("app.ocr_engine.TesseractEngine", _unavailable("no tesseract")),
        pytest.raises(OcrUnavailable) as excinfo,
    ):
        create_engine("default")
    message = str(excinfo.value)
    assert "no rapidocr" in message and "no tesseract" in message


# ── pipeline wiring ──────────────────────────────────────────────────────────


@pytest.fixture
def make_config(tmp_path):
    def build(**overrides) -> PipelineConfig:
        base = {
            "chatlog_path": tmp_path / "WoWChatLog.txt",
            "providers": {"deepl": {"api_key": "fake"}},
            "target_lang": "RU",
            "own_language": Language.RUSSIAN,
            "db_path": str(tmp_path / "cache.db"),
            "use_memory_reader": False,
        }
        base.update(overrides)
        return PipelineConfig(**base)

    return build


def test_ocr_mode_builds_the_screen_source_and_not_the_memory_one(make_config) -> None:
    pipeline = TranslationPipeline(make_config(capture_source="ocr", use_memory_reader=True), lambda _m: None)
    assert pipeline._ocr_watcher is not None
    assert pipeline._memory_watcher is None
    assert pipeline.chat_source is pipeline._ocr_watcher


def test_a_memory_config_still_builds_only_the_screen_source(make_config) -> None:
    """Hard OCR-only: asking for memory must not construct MemoryChatWatcher."""
    with patch("app.memory_reader.MemoryChatWatcher") as memory_cls:
        pipeline = TranslationPipeline(make_config(capture_source="memory", use_memory_reader=True), lambda _m: None)
    memory_cls.assert_not_called()
    assert pipeline._ocr_watcher is not None
    assert pipeline._memory_watcher is None
    assert pipeline._config.capture_source == "ocr"


def test_starting_in_ocr_mode_does_not_also_start_the_file_watcher(make_config) -> None:
    """With an area to read, the screen is the only source: the file must stay out."""
    pipeline = TranslationPipeline(make_config(capture_source="ocr", ocr_region=_REGION_DICT), lambda _m: None)
    with patch.object(OcrChatWatcher, "start") as start, patch.object(pipeline._watcher, "start") as file_start:
        pipeline.start()
    start.assert_called_once()
    file_start.assert_not_called()
    pipeline.stop()


@pytest.mark.parametrize("problem", ["ocr_no_region", "ocr_no_engine", "ocr_capture"])
def test_while_the_screen_cannot_read_the_chat_log_file_stands_in(make_config, problem) -> None:
    pipeline = TranslationPipeline(make_config(capture_source="ocr", ocr_region=_REGION_DICT), lambda _m: None)
    with (
        patch.object(OcrChatWatcher, "start"),
        patch.object(pipeline._watcher, "start", wraps=pipeline._watcher.start) as file_start,
        patch.object(pipeline._watcher, "stop", wraps=pipeline._watcher.stop) as file_stop,
    ):
        try:
            pipeline.start()
            file_start.assert_not_called()
            report = pipeline._ocr_watcher._on_problem
            report(problem)
            file_start.assert_called_once()
            assert pipeline._watcher.is_running
            report("")  # the source can read again
            file_stop.assert_called_once()
            assert not pipeline._watcher.is_running
        finally:
            pipeline.stop()


@pytest.mark.parametrize("problem", ["ocr_unrecognised", "ocr_black"])
def test_a_problem_the_file_cannot_put_right_does_not_bring_the_file_in(make_config, problem) -> None:
    """The area is wrong, not missing. A second source would only double every line."""
    pipeline = TranslationPipeline(make_config(capture_source="ocr", ocr_region=_REGION_DICT), lambda _m: None)
    with patch.object(OcrChatWatcher, "start"), patch.object(pipeline._watcher, "start") as file_start:
        try:
            pipeline.start()
            pipeline._ocr_watcher._on_problem(problem)
            file_start.assert_not_called()
        finally:
            pipeline.stop()


def test_a_screen_source_that_was_replaced_cannot_bring_the_file_in(make_config) -> None:
    with patch.object(OcrChatWatcher, "start"):
        pipeline = TranslationPipeline(make_config(capture_source="ocr", ocr_region=_REGION_DICT), lambda _m: None)
        pipeline.start()
        replaced = pipeline._ocr_watcher
        pipeline._switch_source(make_config(capture_source="ocr", ocr_region={"x": 0.2, "y": 0.2, "w": 0.3, "h": 0.3}))
        with patch.object(pipeline._watcher, "start") as file_start:
            replaced._on_problem("ocr_no_engine")
        file_start.assert_not_called()
        pipeline.stop()


def test_the_file_hands_over_to_the_screen_as_soon_as_an_area_is_chosen(make_config) -> None:
    """Started with the screen source and no area: the file stands in and the
    status says why. The area chosen in Settings starts the screen reading, and
    the new message arrives once, from the screen."""
    shown: list = []
    engine = ScriptedEngine([["[Guild] A: one"], ["[Guild] A: one"], ["[Guild] A: one", "[Guild] B: two"]])
    pipeline = TranslationPipeline(make_config(capture_source="ocr", translation_enabled=False), shown.append)
    with (
        patch("app.watcher.POLL_INTERVAL", 0.05),
        patch.object(ocr_reader, "create_capture", return_value=ScriptedCapture()),
        patch.object(ocr_reader, "create_engine", return_value=engine),
    ):
        try:
            pipeline.start()
            assert wait_for(lambda: pipeline._watcher.is_running)
            assert pipeline.source_status() == "ocr_no_region"
            area = make_config(capture_source="ocr", ocr_region=_REGION_DICT, translation_enabled=False)
            pipeline.update_config(area)
            assert wait_for(lambda: not pipeline._watcher.is_running)
            assert wait_for(lambda: engine.calls >= 4)
            assert wait_for(lambda: pipeline.source_status() == "attached")
            time.sleep(0.3)  # long enough for a second source, or a repeat read, to deliver again
        finally:
            pipeline.stop()
    # "one" was already on screen when the area was chosen: shown once as history.
    # "two" is the new message, delivered once.
    assert [m.original.text for m in shown] == ["one", "two"]
    assert not pipeline._watcher.is_running


def test_the_file_delivers_while_the_screen_source_has_nothing_to_read(make_config) -> None:
    shown: list = []
    config = make_config(capture_source="ocr", translation_enabled=False)
    pipeline = TranslationPipeline(config, shown.append)
    with (
        patch("app.watcher.POLL_INTERVAL", 0.05),
        patch.object(ocr_reader, "create_capture", return_value=ScriptedCapture()),
        patch.object(ocr_reader, "create_engine", return_value=ScriptedEngine([[]])),
    ):
        try:
            pipeline.start()
            assert wait_for(lambda: pipeline._watcher.is_running)
            with open(config.chatlog_path, "a", encoding="utf-8") as log:
                log.write(_line("Guild", "Thrall", "from the file") + "\n")
            assert wait_for(lambda: len(shown) == 1)
            assert shown[0].original.text == "from the file"
        finally:
            pipeline.stop()


def test_asking_for_memory_never_constructs_the_memory_reader(make_config) -> None:
    with patch("app.memory_reader.MemoryChatWatcher") as memory_cls:
        pipeline = TranslationPipeline(make_config(capture_source="memory", use_memory_reader=True), lambda _m: None)
        with patch.object(OcrChatWatcher, "start"):
            pipeline.start()
            pipeline.update_config(make_config(capture_source="memory", use_memory_reader=True))
            pipeline.stop()
    memory_cls.assert_not_called()
    assert pipeline._memory_watcher is None
    assert pipeline._ocr_watcher is not None


def test_changing_the_region_reconfigures_the_running_watcher(make_config) -> None:
    pipeline = TranslationPipeline(make_config(capture_source="ocr"), lambda _m: None)
    watcher = pipeline._ocr_watcher
    region = {"x": 0.1, "y": 0.6, "w": 0.3, "h": 0.3}
    with patch.object(watcher, "configure") as configure:
        pipeline.update_config(make_config(capture_source="ocr", ocr_region=region))
    configure.assert_called_once()
    assert configure.call_args.args[0].region == OcrRegion.from_dict(region)


_REGION_DICT = {"x": 0.1, "y": 0.6, "w": 0.3, "h": 0.3}


def _line(channel: str, author: str, text: str) -> str:
    return f"10/12 12:00:00.000  [{channel}] {author}: {text}"


def test_switching_from_the_file_to_the_screen_stops_the_file_and_only_the_screen_delivers(make_config) -> None:
    """The file was standing in because no area was set. Choosing an area used
    to leave the file polling, and every message arrived twice."""
    shown: list = []
    config = make_config(capture_source="ocr", translation_enabled=False)
    pipeline = TranslationPipeline(config, shown.append)
    with (
        patch("app.watcher.POLL_INTERVAL", 0.05),
        patch.object(OcrChatWatcher, "start") as screen_start,
    ):
        try:
            pipeline.start()
            # start() is mocked, so the missing-area problem is reported by hand.
            pipeline._ocr_watcher._on_problem("ocr_no_region")
            assert wait_for(lambda: pipeline._watcher.is_running)
            pipeline.update_config(
                make_config(capture_source="ocr", ocr_region=_REGION_DICT, translation_enabled=False)
            )
            # The real OCR loop would clear ocr_no_region once an area exists;
            # with start mocked, clear it the same way the watcher would.
            pipeline._ocr_watcher._on_problem("")
            assert screen_start.call_count >= 1
            assert not pipeline._watcher.is_running
            with open(config.chatlog_path, "a", encoding="utf-8") as log:
                log.write(_line("Guild", "Thrall", "hello") + "\n")
            time.sleep(0.4)
        finally:
            pipeline.stop()
    assert shown == []


def test_rebuilding_the_screen_source_stops_the_previous_watcher(make_config) -> None:
    with patch.object(OcrChatWatcher, "start"):
        pipeline = TranslationPipeline(make_config(capture_source="ocr", ocr_region=_REGION_DICT), lambda _m: None)
        pipeline.start()
        screen = pipeline._ocr_watcher
        with patch.object(screen, "stop", wraps=screen.stop) as screen_stop:
            pipeline._switch_source(
                make_config(capture_source="ocr", ocr_region={"x": 0.2, "y": 0.2, "w": 0.3, "h": 0.3})
            )
        screen_stop.assert_called_once()
        assert pipeline._ocr_watcher is not None
        assert pipeline._ocr_watcher is not screen
        assert not pipeline._watcher.is_running
        pipeline.stop()


def test_a_line_from_a_source_that_was_replaced_is_dropped(make_config) -> None:
    """Stopping waits a few seconds for the old thread, no longer. The read it was
    in the middle of finishes later, and its line must not arrive next to the
    same line from the new source."""
    shown: list = []
    with patch.object(OcrChatWatcher, "start"):
        pipeline = TranslationPipeline(
            make_config(capture_source="ocr", ocr_region=_REGION_DICT, translation_enabled=False),
            shown.append,
        )
        pipeline.start()
        replaced = pipeline._ocr_watcher
        pipeline._switch_source(make_config(capture_source="ocr", ocr_region={"x": 0.2, "y": 0.2, "w": 0.3, "h": 0.3}))
        assert pipeline._ocr_watcher is not replaced
        replaced._on_new_line(_line("Guild", "Thrall", "late"))
        replaced._on_history([_line("Guild", "Thrall", "late")])
        assert shown == []
        pipeline._on_new_line(_line("Guild", "Thrall", "current"))
    pipeline.stop()
    assert [m.original.text for m in shown] == ["current"]


# ── the watcher loop ─────────────────────────────────────────────────────────


class ScriptedCapture:
    """A screen that shows a different (non-black) picture on every grab."""

    name = "scripted"

    def __init__(self, black: bool = False) -> None:
        self.black = black
        self.count = 0

    def start(self) -> None: ...

    def stop(self) -> None: ...

    def grab(self, region):
        self.count += 1
        if self.black:
            return np.zeros((40, 200, 3), dtype=np.uint8)
        frame = np.full((40, 200, 3), 30, dtype=np.uint8)
        frame[:, : (self.count * 7) % 190 + 5] = 200  # changes every call
        return frame


class ScriptedEngine:
    """Returns the boxes for the Nth frame; the last entry repeats."""

    name = "scripted"
    script = "default"

    def __init__(self, frames: list[list[str]]) -> None:
        self.frames = frames
        self.calls = 0

    def recognise(self, image):
        lines = self.frames[min(self.calls, len(self.frames) - 1)]
        self.calls += 1
        return [(0.0, 20.0 * i, 400.0, 20.0 * i + 14.0, text, 0.95) for i, text in enumerate(lines)]


def wait_for(condition, timeout: float = 5.0) -> bool:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if condition():
            return True
        time.sleep(0.02)
    return False


@pytest.fixture
def watcher_factory():
    created: list[OcrChatWatcher] = []

    def build(
        settings: OcrSettings,
        *,
        capture=None,
        engine=None,
        capture_error=None,
        engine_error=None,
        capture_factory=None,
    ):
        got: list[str] = []
        watcher = OcrChatWatcher(lambda line, **_k: got.append(line), settings)

        def make_capture(*_a, **_k):
            if capture_factory is not None:
                return capture_factory(*_a, **_k)
            if capture_error:
                raise capture_error
            return capture

        def make_engine(*_a, **_k):
            if engine_error:
                raise engine_error
            return engine

        patches = [
            patch.object(ocr_reader, "create_capture", make_capture),
            patch.object(ocr_reader, "create_engine", make_engine),
        ]
        for p in patches:
            p.start()
        watcher._test_patches = patches  # type: ignore[attr-defined]
        created.append(watcher)
        return watcher, got

    yield build
    for w in created:
        w.stop()
        for p in getattr(w, "_test_patches", []):
            p.stop()


_REGION = OcrRegion(0, 0, 1, 1)
_FAST = {"interval": 0.01}


def test_without_a_region_it_says_so_and_reads_nothing(watcher_factory) -> None:
    watcher, got = watcher_factory(
        OcrSettings(region=None, **_FAST),
        capture=ScriptedCapture(),
        engine=ScriptedEngine([[]]),
    )
    watcher.start()
    assert wait_for(lambda: watcher.problem == "ocr_no_region")
    assert not watcher.is_attached and got == []


def test_the_first_frame_is_a_baseline_and_a_new_line_is_delivered_once(watcher_factory) -> None:
    engine = ScriptedEngine(
        [
            ["[Guild] A: one", "[Guild] B: two"],  # already on screen: not reported
            ["[Guild] A: one", "[Guild] B: two"],
            ["[Guild] B: two", "[Guild] Thrall: hello there"],  # scrolled by one
            ["[Guild] B: two", "[Guild] Thrall: hello there"],
        ]
    )
    watcher, got = watcher_factory(OcrSettings(region=_REGION, **_FAST), capture=ScriptedCapture(), engine=engine)
    watcher.start()
    assert wait_for(lambda: len(got) >= 1)
    assert wait_for(lambda: engine.calls >= 4)
    assert len(got) == 1
    parsed = parse_line(got[0])
    assert parsed is not None
    assert (parsed.channel, parsed.author, parsed.text) == (Channel.GUILD, "Thrall", "hello there")
    assert watcher.is_attached and watcher.problem == ""


def test_an_unchanged_picture_is_not_recognised_again(watcher_factory) -> None:
    class StillCapture(ScriptedCapture):
        def grab(self, region):
            self.count += 1
            return np.full((40, 200, 3), 90, dtype=np.uint8)

    engine = ScriptedEngine([["[Guild] A: one"]])
    watcher, _got = watcher_factory(OcrSettings(region=_REGION, **_FAST), capture=StillCapture(), engine=engine)
    watcher.start()
    assert wait_for(lambda: watcher._attached)
    time.sleep(0.4)
    assert engine.calls == 1


def test_all_black_frames_are_named_rather_than_mistaken_for_quiet_chat(watcher_factory) -> None:
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture=ScriptedCapture(black=True),
        engine=ScriptedEngine([[]]),
    )
    watcher.start()
    assert wait_for(lambda: watcher.problem == "ocr_black")


def test_a_capture_that_cannot_start_is_reported(watcher_factory) -> None:
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture_error=CaptureUnavailable("no portal"),
        engine=ScriptedEngine([[]]),
    )
    watcher.start()
    assert wait_for(lambda: watcher.problem == "ocr_capture")
    assert not watcher.is_attached


def test_a_missing_engine_is_reported(watcher_factory) -> None:
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture=ScriptedCapture(),
        engine_error=OcrUnavailable("no models"),
    )
    watcher.start()
    assert wait_for(lambda: watcher.problem == "ocr_no_engine")


def test_a_capture_that_raises_something_else_is_reported(watcher_factory) -> None:
    """GLib.Error from the Wayland portal is not CaptureUnavailable. It left the
    loop uncaught, the thread ended, and the screen source went silent for good:
    no problem named, no second try."""
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture_error=RuntimeError("GDBus.Error:org.freedesktop.portal.Error.Closed"),
        engine=ScriptedEngine([[]]),
    )
    watcher.start()
    try:
        assert wait_for(lambda: watcher.problem == "ocr_capture")
        time.sleep(0.05)
        assert watcher._thread is not None and watcher._thread.is_alive()
    finally:
        watcher.stop()


def test_an_engine_that_raises_something_else_is_reported(watcher_factory) -> None:
    """A model that fails to load raises its runtime's own error, not ours."""
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture=ScriptedCapture(),
        engine_error=RuntimeError("onnxruntime: model file is corrupt"),
    )
    watcher.start()
    try:
        assert wait_for(lambda: watcher.problem == "ocr_no_engine")
        assert watcher._thread is not None and watcher._thread.is_alive()
    finally:
        watcher.stop()


def test_reading_resumes_once_the_capture_comes_back(watcher_factory, monkeypatch) -> None:
    """The retry is the point of surviving: the portal refused once, the next
    try works, and the lines arrive and the problem is withdrawn."""
    monkeypatch.setattr(ocr_reader, "_RETRY_SECONDS", 0.05)
    attempts = {"count": 0}

    def flaky_capture(*_a, **_k):
        attempts["count"] += 1
        if attempts["count"] == 1:
            raise RuntimeError("GDBus.Error:org.freedesktop.portal.Error.Closed")
        return ScriptedCapture()

    engine = ScriptedEngine([[], ["[Guild] A: one"]])
    watcher, got = watcher_factory(OcrSettings(region=_REGION, **_FAST), capture_factory=flaky_capture, engine=engine)
    watcher.start()
    try:
        assert wait_for(lambda: watcher.problem == "ocr_capture", timeout=2)
        assert wait_for(lambda: len(got) == 1)
    finally:
        watcher.stop()
    assert attempts["count"] == 2
    assert watcher.problem == ""


def test_choosing_a_region_while_running_starts_reading(watcher_factory) -> None:
    engine = ScriptedEngine([["[Guild] A: one"], ["[Guild] A: one"], ["[Guild] A: one", "[Guild] B: two"]])
    watcher, got = watcher_factory(OcrSettings(region=None, **_FAST), capture=ScriptedCapture(), engine=engine)
    watcher.start()
    assert wait_for(lambda: watcher.problem == "ocr_no_region")
    watcher.configure(OcrSettings(region=_REGION, **_FAST))
    assert wait_for(lambda: len(got) == 1)
    assert watcher.problem == ""


def test_stop_ends_the_thread(watcher_factory) -> None:
    watcher, _got = watcher_factory(
        OcrSettings(region=_REGION, **_FAST),
        capture=ScriptedCapture(),
        engine=ScriptedEngine([[]]),
    )
    watcher.start()
    assert wait_for(lambda: watcher._thread is not None and watcher._thread.is_alive())
    thread = watcher._thread
    watcher.stop()
    assert thread is not None and not thread.is_alive()


# ── a repeat from the screen is a message ────────────────────────────────────


def _shown_pipeline(tmp_path, source: str):
    """A pipeline that shows what it is given, with no provider and no network."""
    shown: list = []
    config = PipelineConfig(
        chatlog_path=tmp_path / "WoWChatLog.txt",
        target_lang="RU",
        own_language=Language.ENGLISH,
        db_path=str(tmp_path / "cache.db"),
        use_memory_reader=False,
        capture_source=source,
        translation_enabled=False,
    )
    return TranslationPipeline(config, shown.append), shown


def _raid_line(text: str) -> str:
    return f"12/6 23:27:14.000  [Raid] Grexion-Bur: {text}"


def test_a_line_read_twice_from_the_screen_is_shown_twice(tmp_path) -> None:
    """The screen reader reports a line once however long it stays on screen, so
    a line it reports again is the player typing it again. Under the 60-second
    window the second one vanished — and a live test reads that as a failure."""
    pipeline, shown = _shown_pipeline(tmp_path, "ocr")
    pipeline._dedup_screen = DeduplicationBuffer(ttl=0.05)

    pipeline._on_screen_line(_raid_line("inv plz"))
    time.sleep(0.1)
    pipeline._on_screen_line(_raid_line("inv plz"))

    assert len(shown) == 2


def test_the_same_line_twice_inside_the_short_window_is_shown_once(tmp_path) -> None:
    pipeline, shown = _shown_pipeline(tmp_path, "ocr")

    pipeline._on_screen_line(_raid_line("inv plz"))
    pipeline._on_screen_line(_raid_line("inv plz"))

    assert len(shown) == 1


@pytest.mark.parametrize(
    ("source", "calls"),
    [
        # A stale copy of the Lua buffer delivers old lines again minutes later;
        # that is what the 60 seconds were raised for, and they stay.
        ("memory", ["_on_new_line", "_on_new_line"]),
        # The file stands in for the screen: a line it flushes that the screen
        # already delivered must not come twice.
        ("ocr", ["_on_screen_line", "_on_new_line"]),
    ],
)
def test_a_line_delivered_twice_is_shown_once(tmp_path, source, calls) -> None:
    pipeline, shown = _shown_pipeline(tmp_path, source)

    for call in calls:
        getattr(pipeline, call)(_raid_line("inv plz"))

    assert len(shown) == 1


def test_the_screen_source_is_wired_to_the_short_window(tmp_path, monkeypatch) -> None:
    """The watcher's callback is what carries "this came from the screen". A
    pipeline built in screen mode must hand the watcher that callback, not the
    one the other sources use."""
    pipeline, shown = _shown_pipeline(tmp_path, "ocr")
    clock = {"now": 1_000.0}
    monkeypatch.setattr("app.dedup.time.monotonic", lambda: clock["now"])

    try:
        assert pipeline._ocr_watcher is not None
        pipeline._ocr_watcher._on_new_line(_raid_line("inv plz"))
        clock["now"] += 10.0
        pipeline._ocr_watcher._on_new_line(_raid_line("inv plz"))
    finally:
        pipeline.stop()

    assert len(shown) == 2


def test_raid_replay_emits_only_valid_bodies_while_the_provider_is_busy(make_config, monkeypatch) -> None:
    history = "[22:48:55] [RJ] [Stivoor-BurningLegion]: XD"
    first = "[22:49:04] [Ri [Eli traaxx-Archimonde]: bring the hammer"
    second = "22:49: 15 [R] [Bur germeat-Tarren Mill]: the elevator is broken"
    repeated = "22:49:17 [R] [Burgermeat-TarrenMill]: the elevator is broken"
    broken = "[22:49: 16] [R] [90:???]: cropped"
    engine = ScriptedEngine(
        [[history], [history, first], [history, first + " " + second, broken], [second, repeated], [first, repeated]]
    )
    monkeypatch.setattr(ocr_reader, "create_engine", lambda *_a, **_kw: engine)
    monkeypatch.setattr(ocr_reader, "create_capture", lambda *_a, **_kw: ScriptedCapture())
    inside_provider = threading.Event()
    release_provider = threading.Event()
    calls = []
    shown = []

    def translate(text, target_lang, source_lang=None, context=None):
        calls.append(text)
        inside_provider.set()
        assert release_provider.wait(timeout=8)
        return TranslationResult(text, f"translated {text}", source_lang or "EN", target_lang, True)

    pipeline = TranslationPipeline(make_config(ocr_region=_REGION_DICT, ocr_interval=0.25), shown.append)
    monkeypatch.setattr(pipeline._translator, "translate", translate)
    pipeline.start()
    try:
        assert inside_provider.wait(5)
        assert wait_for(lambda: engine.calls >= 5)
        assert [m.original.text for m in shown] == [
            "XD",
            "bring the hammer",
            "the elevator is broken",
            "the elevator is broken",
        ]
        assert not any(m.is_update for m in shown)
        release_provider.set()
        assert wait_for(lambda: sum(m.is_update for m in shown) == 3)
        originals = [m.msg_id for m in shown if not m.is_update and m.original.text != "XD"]
        assert [m.msg_id for m in shown if m.is_update] == originals
        assert calls == ["bring the hammer", "the elevator is broken"]
    finally:
        release_provider.set()
        pipeline.stop()


def test_stopped_source_cannot_publish_its_in_flight_translation(make_config, monkeypatch) -> None:
    inside_provider = threading.Event()
    release_provider = threading.Event()
    shown = []

    def translate(text, target_lang, source_lang=None, context=None):
        inside_provider.set()
        assert release_provider.wait(timeout=8)
        return TranslationResult(text, "translated", source_lang or "EN", target_lang, True)

    pipeline = TranslationPipeline(make_config(ocr_region=_REGION_DICT), shown.append)
    monkeypatch.setattr(pipeline, "_start_sources", lambda: None)
    monkeypatch.setattr(pipeline._translator, "translate", translate)
    pipeline.start()
    assert pipeline._delivery is not None
    worker = pipeline._delivery._worker
    try:
        pipeline._on_screen_line(_raid_line("bring the hammer"))
        assert inside_provider.wait(5)
        pipeline.stop()
        release_provider.set()
        worker.join(timeout=5)
        assert not worker.is_alive()
        assert [m.original.text for m in shown] == ["bring the hammer"]
        assert not shown[0].is_update
    finally:
        release_provider.set()
        if worker.is_alive():
            pipeline.stop()


# ── how often the screen is read ─────────────────────────────────────────────


@pytest.mark.parametrize(
    ("interval", "took", "expected"),
    [
        (1.0, 0.2, 0.8),  # a fast read: the next one starts one interval later
        (1.0, 0.6, 0.4),
        (1.0, 0.9, 0.45),  # most of the interval spent recognising: the rest bound wins
        (2.0, 0.5, 1.5),
    ],
)
def test_the_next_read_starts_one_interval_after_the_last_one(interval, took, expected) -> None:
    """The period runs from the start of one read to the start of the next.
    Waiting a whole interval after a read that took most of one doubled it, and
    doubling the read's own length made it about 2 s where the setting says 1."""
    assert ocr_reader._pause_after_read(interval, took) == pytest.approx(expected)


@pytest.mark.parametrize(("interval", "took"), [(1.0, 0.8), (1.0, 2.0), (0.25, 3.0)])
def test_a_slow_read_still_leaves_the_core_some_rest(interval, took) -> None:
    """The negative half: a slow machine backs off instead of reading back to back."""
    assert ocr_reader._pause_after_read(interval, took) >= took * 0.5


def test_a_read_longer_than_its_interval_waits_half_of_it() -> None:
    assert ocr_reader._pause_after_read(1.0, 4.0) == pytest.approx(2.0)


def test_a_read_that_takes_no_time_still_yields() -> None:
    """The other threads get the GIL even when recognition takes no measurable time."""
    assert ocr_reader._pause_after_read(0.0, 0.0) == pytest.approx(0.05)
