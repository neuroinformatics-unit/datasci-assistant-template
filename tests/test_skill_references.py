"""Check that local paths in agent instructions point at real files."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"
SKILL_DIR_NAMES = {p.name for p in SKILLS_ROOT.iterdir() if p.is_dir()}

# Machine-local or per-dataset files, not expected to exist in the repo.
LOCAL_CONFIG_FILENAMES = {
    "data_locations.local.yaml",
}
REFERENCE_PATTERN = re.compile(r"`([^`\n]+)`|\[[^\]]+\]\(([^)]+)\)")

# HTML comments hold TODO(domain) examples, not live references. Fenced code
# blocks hold commands; their ``` markers would also break inline-code pairing.
IGNORED_PATTERN = re.compile(
    r"<!--.*?-->|^```.*?^```", re.DOTALL | re.MULTILINE
)


def _read_without_comments(path: Path) -> str:
    return IGNORED_PATTERN.sub("", path.read_text(encoding="utf-8"))


def _get_instruction_markdown_files() -> list[Path]:
    """AGENTS.md, CLAUDE.md, and all Markdown under skills/ and docs/."""
    files = [REPO_ROOT / "AGENTS.md", REPO_ROOT / "CLAUDE.md"]
    for folder in ("skills", "docs"):
        files += sorted((REPO_ROOT / folder).rglob("*.md"))
    return files


def _resolve_reference(raw_path: str, source: Path) -> Path | None:
    """Map a path written in `source` to the file it refers to.

    Returns None for things that are not checkable local references: URLs,
    placeholders (`<...>`), globs, machine-local config, and non-file text.
    """
    if raw_path.startswith(("http://", "https://", "#")):
        return None
    if any(c in raw_path for c in "<>*"):
        return None
    cleaned = raw_path.split("#", 1)[0].replace("\\", "/")
    if not cleaned.endswith((".md", ".py", ".yaml")):
        return None
    if cleaned in LOCAL_CONFIG_FILENAMES:
        return None

    # Relative to the file that mentions it.
    if cleaned.startswith(("./", "../", "references/", "scripts/", "assets/")):
        return (source.parent / cleaned).resolve()
    # Relative to the repo root.
    if cleaned.startswith(("skills/", "docs/", "tests/")) or cleaned in {
        "AGENTS.md",
        "CLAUDE.md",
    }:
        return (REPO_ROOT / cleaned).resolve()
    # Skill-relative shorthand, e.g. `install/SKILL.md`.
    if cleaned.split("/", 1)[0] in SKILL_DIR_NAMES:
        return (SKILLS_ROOT / cleaned).resolve()
    # Sibling file inside a references/ folder, e.g. `metric_semantics.md`.
    if source.parent.name == "references" and "/" not in cleaned:
        return (source.parent / cleaned).resolve()
    return None


def test_instruction_markdown_local_references_exist() -> None:
    """Check local file references in instruction markdowns all exist."""
    errors = []
    for source in _get_instruction_markdown_files():
        rel_source = source.relative_to(REPO_ROOT)
        for match in REFERENCE_PATTERN.finditer(
            _read_without_comments(source)
        ):
            raw_path = (match.group(1) or match.group(2)).strip()
            target = _resolve_reference(raw_path, source)
            if target is None:
                continue
            if "\\" in raw_path:
                errors.append(f"{rel_source}: use forward slashes: {raw_path}")
            if not target.exists():
                errors.append(
                    f"{rel_source}: missing local reference: {raw_path}"
                )
    assert not errors, "Invalid local instruction references:\n" + "\n".join(
        errors
    )


def test_routing_table_skills_exist() -> None:
    """All skills under "Required Load Packets" in AGENTS.md have a file."""
    agents = _read_without_comments(REPO_ROOT / "AGENTS.md")
    section = re.search(
        r"^## Required Load Packets\n(.*?)(?=^## )",
        agents,
        re.MULTILINE | re.DOTALL,
    )
    assert section, "AGENTS.md has no '## Required Load Packets' section"
    skills = set(re.findall(r"`skills/([^/`]+)/", section.group(1)))
    assert skills, "Routing table names no skills"
    missing = sorted(
        s for s in skills if not (SKILLS_ROOT / s / "SKILL.md").exists()
    )
    assert not missing, (
        f"Routing table names skills without SKILL.md: {missing}"
    )


@pytest.mark.parametrize("skill_dir", sorted(SKILL_DIR_NAMES))
def test_skill_frontmatter_name_matches_directory(skill_dir: str) -> None:
    """Catches half-done renames of a skill directory."""
    skill_md = SKILLS_ROOT / skill_dir / "SKILL.md"
    assert skill_md.exists(), f"skills/{skill_dir}/ has no SKILL.md"
    name = re.search(
        r"\A---\n.*?^name:\s*(\S+)",
        skill_md.read_text(encoding="utf-8"),
        re.MULTILINE | re.DOTALL,
    )
    assert name, f"skills/{skill_dir}/SKILL.md has no frontmatter `name:`"
    assert name.group(1) == skill_dir


@pytest.mark.parametrize(
    ("raw_path", "source", "expected"),
    [
        ("skills/install/SKILL.md", "AGENTS.md", "skills/install/SKILL.md"),
        ("AGENTS.md", "CLAUDE.md", "AGENTS.md"),
        (r"skills\install\SKILL.md", "AGENTS.md", "skills/install/SKILL.md"),
        (
            "docs/setup.md#data-locations",
            "skills/domain/SKILL.md",
            "docs/setup.md",
        ),
        (
            "references/missing.md",
            "skills/domain/SKILL.md",
            "skills/domain/references/missing.md",
        ),
        (
            "../../domain/SKILL.md",
            "skills/analysis/references/x.md",
            "skills/domain/SKILL.md",
        ),
        (
            "metric_semantics.md",
            "skills/analysis/references/x.md",
            "skills/analysis/references/metric_semantics.md",
        ),
        ("data_locations.local.yaml", "AGENTS.md", None),
        ("https://example.org/doc.md", "AGENTS.md", None),
        ("projects/<project_slug>/question.md", "AGENTS.md", None),
    ],
)
def test_reference_resolution(
    raw_path: str, source: str, expected: str | None
) -> None:
    """_resolve_reference maps each reference form to the expected path."""
    target = _resolve_reference(raw_path, REPO_ROOT / source)
    assert target == ((REPO_ROOT / expected).resolve() if expected else None)
