"""Tests for scripts/check_python.py and its Claude Code hook adapter."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
CHECK = REPO_ROOT / "scripts" / "check_python.py"
HOOK = REPO_ROOT / ".claude" / "hooks" / "post_edit.py"
CLEAN = (
    'def double(x: int) -> int:\n    """Return twice x."""\n    return 2 * x\n'
)
# An unused import (ruff F401) and a wrong return type (ty).
BROKEN = "import os\n\n\ndef name(x: int) -> str:\n    return x\n"


def _write(tmp_path: Path, source: str) -> Path:
    path = tmp_path / "script.py"
    path.write_text(source)
    return path


def _check(path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECK), str(path)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


def _hook(file_path: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HOOK)],
        input=json.dumps({"tool_input": {"file_path": file_path}}),
        env={**os.environ, "CLAUDE_PROJECT_DIR": str(REPO_ROOT)},
        capture_output=True,
        text=True,
    )


def test_check_passes_clean_file(tmp_path: Path) -> None:
    result = _check(_write(tmp_path, CLEAN))
    assert result.returncode == 0, result.stdout
    assert result.stdout == ""


def test_check_reports_ruff_and_ty_problems(tmp_path: Path) -> None:
    result = _check(_write(tmp_path, BROKEN))
    assert result.returncode == 1
    assert "F401" in result.stdout
    # ty rule names change between pre-1.0 releases; match the format.
    assert "error[" in result.stdout


needs_hook = pytest.mark.skipif(
    not HOOK.exists(), reason="generated without Claude Code hooks"
)


@needs_hook
def test_hook_ignores_non_python_files(tmp_path: Path) -> None:
    notes = tmp_path / "notes.md"
    notes.write_text("import os\n")
    assert _hook(str(notes)).returncode == 0


@needs_hook
def test_hook_passes_clean_file(tmp_path: Path) -> None:
    result = _hook(str(_write(tmp_path, CLEAN)))
    assert result.returncode == 0, result.stderr


@needs_hook
def test_hook_feeds_problems_back_to_agent(tmp_path: Path) -> None:
    result = _hook(str(_write(tmp_path, BROKEN)))
    # Exit code 2 makes Claude Code show stderr to the agent.
    assert result.returncode == 2
    assert "Fix these issues" in result.stderr
    assert "F401" in result.stderr
