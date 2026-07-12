"""Tests for runner module — scenario execution + subprocess error handling."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from unittest.mock import MagicMock, patch

import pytest

from scripts.runner import _safe_sandbox_dir, _setup_sandbox, run_scenario


@dataclass(frozen=True)
class _FakeScenario:
    """Minimal Scenario-like object for runner tests (avoids generator deps)."""

    id: str
    prompt: str = "do nothing"
    setup_commands: tuple[str, ...] = ()


class TestSetupSandboxSafety:
    def test_generated_setup_is_disabled_by_default(self, tmp_path):
        scenario = _FakeScenario(
            id="t1",
            setup_commands=("mkdir generated",),
        )
        with patch("scripts.runner.subprocess.run"):
            _setup_sandbox(tmp_path, scenario)
        assert not (tmp_path / "generated").exists()

    def test_opt_in_applies_safe_native_operations(self, tmp_path):
        scenario = _FakeScenario(
            id="t2",
            setup_commands=("mkdir -p src tests", "touch src/example.py"),
        )
        with patch("scripts.runner.subprocess.run"):
            _setup_sandbox(tmp_path, scenario, allow_setup_commands=True)
        assert (tmp_path / "src").is_dir()
        assert (tmp_path / "tests").is_dir()
        assert (tmp_path / "src" / "example.py").is_file()

    def test_opt_in_rejects_path_traversal(self, tmp_path):
        scenario = _FakeScenario(
            id="t3",
            setup_commands=("touch ../outside.txt",),
        )
        with patch("scripts.runner.subprocess.run"):
            _setup_sandbox(tmp_path, scenario, allow_setup_commands=True)
        assert not (tmp_path.parent / "outside.txt").exists()

    def test_opt_in_skips_unsupported_commands(self, tmp_path):
        scenario = _FakeScenario(
            id="t4",
            setup_commands=("pip install untrusted-package", "touch safe.txt"),
        )
        with patch("scripts.runner.subprocess.run"):
            _setup_sandbox(tmp_path, scenario, allow_setup_commands=True)
        assert (tmp_path / "safe.txt").is_file()

    def test_opt_in_skips_malformed_commands(self, tmp_path):
        scenario = _FakeScenario(
            id="t5",
            setup_commands=('touch "unterminated', "touch safe.txt"),
        )
        with patch("scripts.runner.subprocess.run"):
            _setup_sandbox(tmp_path, scenario, allow_setup_commands=True)
        assert (tmp_path / "safe.txt").is_file()


def test_empty_scenario_id_cannot_target_sandbox_root():
    with pytest.raises(ValueError, match="must not be empty"):
        _safe_sandbox_dir("")


class TestRunScenarioMaxTurnsTermination:
    """rc=1 with terminal_reason=max_turns is graceful termination, not failure.

    claude -p returns rc=1 when --max-turns is reached, but the stream-json
    output is still valid. Treating this as RuntimeError aborts scenarios
    that would have produced useful observations. Detect the marker in stdout
    and downgrade rc=1 + max_turns to non-fatal.
    """

    def test_rc1_with_max_turns_marker_returns_normally(self, tmp_path, monkeypatch):
        scenario = _FakeScenario(id="mt1", prompt="long task", setup_commands=())

        # Skip sandbox setup side effects
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        max_turns_stdout = (
            '{"type":"system","subtype":"init","session_id":"s1"}\n'
            '{"type":"result","terminal_reason":"max_turns"}\n'
        )

        fake_result = subprocess.CompletedProcess(
            args=["claude"], returncode=1, stdout=max_turns_stdout, stderr=""
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            # Must NOT raise — max_turns is graceful termination
            run_scenario(scenario, model="haiku")

    def test_rc1_without_max_turns_marker_still_raises(self, tmp_path, monkeypatch):
        """Real failures (rc≠0 with no max_turns marker) must still raise."""
        scenario = _FakeScenario(id="mt2", prompt="oops", setup_commands=())
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        fake_result = subprocess.CompletedProcess(
            args=["claude"], returncode=1, stdout="", stderr="auth error"
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            with pytest.raises(RuntimeError, match="claude -p failed"):
                run_scenario(scenario, model="haiku")


class TestRunScenarioErrorIncludesStdoutTail:
    """Error messages must include stdout tail, not only stderr.

    When claude -p fails inside an LLM call, useful diagnostic context often
    appears in stdout (partial stream-json events, model error JSON), not
    stderr. Including stdout tail in the RuntimeError message dramatically
    improves debug-ability without adding any new dependency.
    """

    def test_error_message_contains_stdout_tail(self, tmp_path, monkeypatch):
        scenario = _FakeScenario(id="e1", prompt="x", setup_commands=())
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        diagnostic_marker = "DIAG_STDOUT_MARKER_xyz123"
        fake_result = subprocess.CompletedProcess(
            args=["claude"],
            returncode=2,
            stdout=f"some context {diagnostic_marker} more text",
            stderr="generic error",
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            with pytest.raises(RuntimeError) as excinfo:
                run_scenario(scenario, model="haiku")

        # Stdout marker MUST appear in the error message
        assert diagnostic_marker in str(excinfo.value)
