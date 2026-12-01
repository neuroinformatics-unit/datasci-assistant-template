"""Generate repos from this template with copier and run their tests.

Template-only: excluded from generated repos (see copier.yml).
"""

import subprocess
import sys
import warnings
from pathlib import Path

import copier
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("claude_code", [True, False])
def test_generated_repo_passes_its_tests(
    tmp_path: Path, claude_code: bool
) -> None:
    dst = tmp_path / "generated"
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

    assert (dst / ".copier-answers.yml").exists()
    assert (dst / ".claude").exists() == claude_code
    assert not (dst / "DESIGN.md").exists()
    assert not (dst / "tests" / "test_template.py").exists()

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=dst,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
