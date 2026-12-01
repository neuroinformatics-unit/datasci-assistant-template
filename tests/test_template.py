"""Generate repos from this template with copier and check them.

Template-only: excluded from generated repos (see copier.yml).
"""

import shutil
import socket
import subprocess
import sys
import warnings
from pathlib import Path

import copier
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PREK = shutil.which("prek", path=str(Path(sys.executable).parent))


def _online() -> bool:
    """Whether prek can download hook repos (hosted on GitHub)."""
    try:
        socket.create_connection(("github.com", 443), timeout=3).close()
    except OSError:
        return False
    return True


@pytest.fixture(
    scope="module", params=[True, False], ids=["claude", "no-claude"]
)
def generated(
    request: pytest.FixtureRequest, tmp_path_factory: pytest.TempPathFactory
) -> Path:
    """A repo generated with default answers, as a git repo with all files
    added (prek only sees files git knows about)."""
    claude_code = request.param
    dst = tmp_path_factory.mktemp("generated")
    with warnings.catch_warnings():
        # Uncommitted template changes are copied with a DirtyLocalWarning.
        warnings.simplefilter("ignore")
        copier.run_copy(
            str(REPO_ROOT),
            dst,
            data={"claude_code": claude_code},
            defaults=True,
            quiet=True,
        )
    assert (dst / ".claude").exists() == claude_code
    subprocess.run(["git", "init", "-q"], cwd=dst, check=True)
    subprocess.run(["git", "add", "-A"], cwd=dst, check=True)
    return dst


def test_template_only_files_excluded(generated: Path) -> None:
    assert (generated / ".copier-answers.yml").exists()
    assert not (generated / "DESIGN.md").exists()
    assert not (generated / "tests" / "test_template.py").exists()


def test_generated_repo_passes_its_tests(generated: Path) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=generated,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.skipif(not _online(), reason="prek needs network for hooks")
def test_generated_repo_passes_its_hooks(generated: Path) -> None:
    assert PREK, "prek not installed (uv sync)"
    result = subprocess.run(
        [PREK, "run", "--all-files"],
        cwd=generated,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
