"""OCR capture and the pipeline do not use a game process reader."""

from __future__ import annotations

import re
from pathlib import Path
from unittest.mock import patch

import pytest
from lingua import Language

from app.pipeline import PipelineConfig, TranslationPipeline

APP = Path(__file__).resolve().parent.parent / "app"

# Every module that is part of reading chat off the screen.
SCREEN_MODULES = (
    "pipeline.py",
    "ocr_parse.py",
    "ocr_vocabulary.py",
    "ocr_engine.py",
    "ocr_capture.py",
    "ocr_reader.py",
    "ocr_report.py",
    "capture_source_gtk.py",
    "capture_source_qt.py",
    "region_picker_gtk.py",
    "region_picker_qt.py",
)

# What opening or reading another process looks like, on either platform.
FORBIDDEN = (
    r"ReadProcessMemory",
    r"OpenProcess",
    r"VirtualQueryEx",
    r"process_vm_readv",
    r"\bptrace\b",
    r"/proc/",
    r"\bpymem\b",
    r"\bpsutil\b",
    r"windll",
    r"babelchat_scanner",
    r"\bmemory_reader",
    r"WOW_PROCESS_NAMES",
    r"Wow\.exe",
)


def _code_without_comments_and_docstrings(path: Path) -> str:
    """Source with comments and docstrings removed: they may *mention* the forbidden."""
    import ast

    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            body = node.body
            first = body[0] if body else None
            is_docstring = (
                isinstance(first, ast.Expr)
                and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)
            )
            if is_docstring:
                first.value.value = ""
    return ast.unparse(tree)


@pytest.mark.parametrize("module", SCREEN_MODULES)
def test_a_screen_module_never_names_an_api_that_opens_the_game(module: str) -> None:
    code = _code_without_comments_and_docstrings(APP / module)
    hits = [pattern for pattern in FORBIDDEN if re.search(pattern, code)]
    assert hits == [], f"{module} refers to {hits}"


def test_every_screen_module_exists() -> None:
    """The list above must not silently stop checking a renamed file."""
    missing = [m for m in SCREEN_MODULES if not (APP / m).is_file()]
    assert missing == []


def test_an_old_memory_setting_still_starts_ocr(tmp_path) -> None:
    config = PipelineConfig(
        chatlog_path=tmp_path / "WoWChatLog.txt",
        providers={"deepl": {"api_key": "fake"}},
        target_lang="RU",
        own_language=Language.RUSSIAN,
        db_path=str(tmp_path / "cache.db"),
        capture_source="memory",  # and even when the config still says memory
    )
    with patch("app.ocr_reader.OcrChatWatcher.start") as start:
        pipeline = TranslationPipeline(config, lambda _m: None)
        pipeline.start()
        pipeline.stop()
    start.assert_called_once()
    assert pipeline._config.capture_source == "ocr"
