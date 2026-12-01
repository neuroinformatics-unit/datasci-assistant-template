"""Tests for scripts/check_python.py and its Claude Code hook adapter."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
CHECK_PYTHON_SCRIPT = REPO_ROOT / "scripts" / "check_python.py"
POST_EDIT_HOOK_SCRIPT = REPO_ROOT / ".claude" / "hooks" / "post_edit.py"


# Typed and documented; passes ruff and ty.
PASSING_SOURCE = (
    'def double(x: int) -> int:\n    """Return twice x."""\n    return 2 * x\n'
)
# An unused import (ruff F401) and a wrong return type (ty).
FAILING_SOURCE = "import os\n\n\ndef name(x: int) -> str:\n    return x\n"


def _write_script(tmp_path: Path, source: str) -> Path:
    """Write source to a script file in tmp_path and return its path."""
    path = tmp_path / "script.py"
    path.write_text(source)
    return path


def _run_python_check(path: Path) -> subprocess.CompletedProcess:
    """Run check_python.py on path."""
    return subprocess.run(
        [sys.executable, str(CHECK_PYTHON_SCRIPT), str(path)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


def _run_post_edit_hook(file_path: str) -> subprocess.CompletedProcess:
    """Run the post-edit hook as Claude Code would after editing file_path."""
    return subprocess.run(
        [sys.executable, str(POST_EDIT_HOOK_SCRIPT)],
        input=json.dumps({"tool_input": {"file_path": file_path}}),
        env={**os.environ, "CLAUDE_PROJECT_DIR": str(REPO_ROOT)},
        capture_output=True,
        text=True,
    )


def test_check_passes_clean_file(tmp_path: Path) -> None:
    """A clean file passes with no output."""
    result = _run_python_check(_write_script(tmp_path, PASSING_SOURCE))

    assert result.returncode == 0, result.stdout
    assert result.stdout == ""


def test_check_reports_ruff_and_ty_problems(tmp_path: Path) -> None:
    """A broken file fails and reports both ruff and ty problems."""
    result = _run_python_check(_write_script(tmp_path, FAILING_SOURCE))

    assert result.returncode == 1
    assert "F401" in result.stdout
    # ty's rule names may change before 1.0, so match only its "error[" prefix.
    assert "error[" in result.stdout


skip_if_no_claude_hooks = pytest.mark.skipif(
    not POST_EDIT_HOOK_SCRIPT.exists(),
    reason="generated without Claude Code hooks",
)


@skip_if_no_claude_hooks
def test_hook_ignores_non_python_files(tmp_path: Path) -> None:
    """The hook skips files that are not Python."""
    notes = tmp_path / "notes.md"
    notes.write_text("import os\n")
    assert _run_post_edit_hook(str(notes)).returncode == 0


@skip_if_no_claude_hooks
def test_hook_passes_clean_file(tmp_path: Path) -> None:
    """The hook passes for a clean Python file."""
    result = _run_post_edit_hook(str(_write_script(tmp_path, PASSING_SOURCE)))
    assert result.returncode == 0, result.stderr


@skip_if_no_claude_hooks
def test_hook_feeds_problems_back_to_agent(tmp_path: Path) -> None:
    """The hook exits 2 and reports problems on stderr for a broken file."""
    result = _run_post_edit_hook(str(_write_script(tmp_path, FAILING_SOURCE)))

    # Exit code 2 makes Claude Code show stderr to the agent.
    assert result.returncode == 2
    assert "Fix these issues" in result.stderr
    assert "F401" in result.stderr
