"""Tests for command-line preflight behavior."""

import sys

import pytest

from scripts import run


def test_missing_claude_cli_fails_before_generation(tmp_path, monkeypatch, caplog):
    skill = tmp_path / "SKILL.md"
    skill.write_text("---\nname: sample\ndescription: Use when testing.\n---\n")
    monkeypatch.setattr(sys, "argv", ["skill-comply", str(skill), "--dry-run"])
    monkeypatch.setattr(run.shutil, "which", lambda executable: None)

    with pytest.raises(SystemExit) as excinfo:
        run.main()

    assert excinfo.value.code == 2
    assert "Claude CLI executable not found" in caplog.text
