"""Lint and type-check Python files: `python scripts/check_python.py FILE...`.

Runs `ruff check` (without fixing) and `ty check` on the given files. Prints
any problems and exits 1 if there are some, 0 otherwise. Agent-agnostic: see
AGENTS.md; agent-specific hooks (e.g. .claude/hooks/) import `check`.
"""

import subprocess
import sys


def check(paths: list[str]) -> str:
    """Run ruff and ty on `paths`; return their output, or "" if clean."""
    checks = [
        ["uv", "run", "--quiet", "ruff", "check", "--no-fix", *paths],
        ["uv", "run", "--quiet", "ty", "check", *paths],
    ]
    results = [
        subprocess.run(c, capture_output=True, text=True) for c in checks
    ]
    return "\n".join(r.stdout + r.stderr for r in results if r.returncode)


if __name__ == "__main__":
    output = check(sys.argv[1:])
    if output:
        print(output)
        sys.exit(1)
