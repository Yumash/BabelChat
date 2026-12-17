"""The Windows Inno Setup script stays a per-user, no-UAC installer.

CI builds Setup.exe; these checks catch a script that quietly asks for admin
or stops shipping the companion when addon tasks are unchecked.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISS = ROOT / "packaging" / "windows" / "BabelChat.iss"


def test_the_installer_script_exists() -> None:
    assert ISS.is_file(), "packaging/windows/BabelChat.iss is missing"


def test_the_installer_is_per_user_without_uac() -> None:
    text = ISS.read_text(encoding="utf-8")

    assert "PrivilegesRequired=lowest" in text
    assert "{localappdata}" in text
    assert "DefaultDirName={localappdata}\\BabelChat" in text or "DefaultDirName={localappdata}\\{#MyAppName}" in text


def test_the_installer_offers_retail_and_forever_addon_tasks() -> None:
    text = ISS.read_text(encoding="utf-8")

    assert 'Name: "installretail"' in text
    assert 'Name: "installforever"' in text
    assert "_retail_" in text
    assert "_forever_" in text


def test_the_companion_install_line_has_no_task_gate() -> None:
    """NEGATIVE: unchecking retail/forever must still install BabelChat.exe."""
    text = ISS.read_text(encoding="utf-8")
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("Source:") and ("MyAppExeName" in line or "BabelChat.exe" in line)
    ]

    assert lines, "no Source line installs the companion exe"
    companion = lines[0]
    assert "Tasks:" not in companion, f"companion install is gated by a task: {companion}"
