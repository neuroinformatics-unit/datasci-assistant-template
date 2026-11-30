---
name: install
description: Use this skill to set up this repository or check prerequisites for analysis, data loading, report rendering, or publishing.
---

# Preflight and Installation

- Before the first execution of an activity, check its prerequisites. Recheck if the environment changes or a check fails.
  - Analysis: usable Python, `uv`, the project environment, and required imports.
  - Data loading: configured local data (`data_locations.local.yaml` or `AGENT_DATA_LOCATIONS`, see `docs/data_locations.md`), plus the domain-specific prerequisites listed in the "Prerequisites" section of `skills/domain-load/SKILL.md` (extra packages, credentials, remote access).
  - Report rendering: Quarto.
  - GitHub Pages publishing: `git`, `gh`, and `gh auth status`.
- If a required item is missing, stop the dependent activity and complete setup interactively. Do not require rendering or publishing tools for local analysis, or an execution environment for conceptual answers and read-only repository inspection.
- Interactively lead the user through installation of missing items, using `uv` unless explicitly instructed otherwise. Explain the missing item(s) and offer to install or configure them. Use tool calls to run the needed commands after approval when network, package installation, or external authentication is required.
- Prefer `uv` for project setup. If `uv` is missing but Python is available, offer to install `uv`, then run `UV_CACHE_DIR=.uv-cache uv sync --extra dev`, adding any extras the domain pack lists. Use `uv run ...` for project commands once the environment exists.
- For some packages such as Quarto, `git`, and `gh`, automatic installation may be difficult. In such cases, guide the user to appropriate websites to manually download and install what is needed.
- For dataset discovery, download authorization, and download destinations, follow `skills/domain-load/SKILL.md`. An existing dataset elsewhere can be configured in `data_locations.local.yaml`.
