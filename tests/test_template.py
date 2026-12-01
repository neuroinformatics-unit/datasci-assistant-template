"""Generate repos from this template with copier and check them.

Template-only: excluded from generated repos (see copier.yml).
"""

import shutil
import subprocess
import sys
import warnings
from pathlib import Path

import copier
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PREK = shutil.which("prek", path=str(Path(sys.executable).parent))


@pytest.fixture(
    scope="module",
    params=[True, False],
    ids=["claude", "no-claude"],
)
def generated_repo_path(
    request: pytest.FixtureRequest,
    tmp_path_factory: pytest.TempPathFactory,
) -> Path:
    """A repo generated with and without Claude Code hooks, with all files
    staged in git so prek can see them."""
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
            unsafe=True,
        )
    assert (dst / ".claude").exists() == claude_code
    # copier's tasks create the git repo; staging covers a skipped commit.
    assert (dst / ".git").is_dir()
    subprocess.run(["git", "add", "-A"], cwd=dst, check=True)
    return dst


def test_template_only_files_excluded(
    generated_repo_path: Path,
) -> None:
    """Template-only files are not copied into the generated repo."""
    assert (generated_repo_path / ".copier-answers.yml").exists()
    assert not (generated_repo_path / "DESIGN.md").exists()
    assert not (generated_repo_path / "tests" / "test_template.py").exists()


def test_generated_repo_passes_its_tests(
    generated_repo_path: Path,
) -> None:
    """The generated repo's own test suite passes."""
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=generated_repo_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_generated_repo_passes_its_hooks(
    generated_repo_path: Path,
) -> None:
    """The generated repo's pre-commit hooks pass on all files."""
    assert PREK, "prek not installed (uv sync)"
    result = subprocess.run(
        [PREK, "run", "--all-files"],
        cwd=generated_repo_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
