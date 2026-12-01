---
name: install
description: Use this skill to set up this repository for a lab's data (first-time setup), update it from the template, or check prerequisites for analysis or data loading.
---

# Setup, updates, and prerequisite checks

## Prerequisite checks
- Before the first execution of an activity, check its prerequisites. Recheck if the environment changes or a check fails.
  - Analysis: usable Python, `uv`, the project environment, and required imports.
  - Data loading: configured local data (`data_locations.local.yaml` exists and every path in it exists; format in `data_locations.example.yaml`), plus the domain-specific prerequisites listed in the "Prerequisites" section of `skills/domain/SKILL.md` (credentials, downloads, remote access).
  - Version control: `git`, and the repo is a git repository.
- If a required item is missing, stop the dependent activity and complete setup interactively. Do not require an execution environment for conceptual answers and read-only repository inspection.
- Interactively lead the user through installation of missing items, using `uv` unless explicitly instructed otherwise. Explain the missing item(s) and offer to install or configure them. Use tool calls to run the needed commands after approval when network, package installation, or external authentication is required.
- Prefer `uv` for project setup. If `uv` is missing but Python is available, offer to install `uv`, then run `UV_CACHE_DIR=.uv-cache uv sync` (installs all dependencies, including dev tools). Use `uv run ...` for project commands once the environment exists.
- For some packages such as `git`, automatic installation may be difficult. In such cases, guide the user to appropriate websites to manually download and install what is needed.
- For dataset discovery, download authorization, and download destinations, follow `skills/domain/SKILL.md`. An existing dataset elsewhere can be configured in `data_locations.local.yaml`.

## First-time setup
Run when the user types `install` or asks to set up the repo. Go step by step, explain each, and ask before writing files. `TODO(domain)` comments in `skills/domain/` say what each section needs; when you fill a section, remove its `TODO(domain):` prefix and keep the guidance.
1. **Environment.** Run the Analysis and Version control prerequisite checks. `copier copy --trust` creates the git repository and an initial commit. If the repo is not a git repository, or has no commits (git had no `user.name`/`user.email`), say so and, once the user agrees, finish it yourself rather than asking the user to: `git init -b main` if needed, ask for a name and email if missing and set them for this repo only, then `git add -A` and `git commit -m "Initial commit from template"`. Then run `uv run prek install` so checks run on every commit (it needs the git repository).
2. **Data locations.** If `data_locations.local.yaml` does not exist, copy it from `data_locations.example.yaml`. Open it in the user's editor (e.g. `code <file>` in VS Code, otherwise `open` on macOS or `xdg-open` on Linux) and ask them to add one line per dataset (a name of their choice and its path on this machine), optionally set `processed` for pipeline outputs (e.g. a scratch drive), save, and say when done; editing the file directly avoids path typos in chat. If they prefer to give paths in chat, write the file yourself. Then check every path exists and that `<dataset_name>` placeholders are gone. Never overwrite paths the user already set.
3. **Domain skill.** For each dataset, inspect a small slice: file formats, tables, fields, what one row represents, and size. Draft its row in the Datasets table of `skills/domain/SKILL.md` and a minimal example in `skills/domain/references/loading_examples.md`. Ask the user about derived quantities, domain terms, QC rules, and the independent unit, and fill in those sections. Show the drafts for approval.
4. **Packages.** Propose candidates before asking: packages imported in `examples/`, and readers for the file formats found in step 3 (e.g. `.nwb` → `pynwb`). Ask which the lab uses and what is missing. Add approved ones with `uv add` and note them in "Packages and APIs".
5. **House style.** If `examples/` holds analyses, distil their conventions into `skills/domain/references/house_style.md` (short bullets, each citing its example) and show it for approval.
6. **Finish.** Run all prerequisite checks; setup is done when they pass. List any remaining `TODO(domain)` markers (`git grep -n "TODO(domain)"`) as optional follow-ups; they do not block analysis. Propose a commit of the setup changes (`data_locations.local.yaml` is gitignored and stays local).

## Template updates
The repo is generated from a copier template; `.copier-answers.yml` records the template source and version.
- New repo (run by the user, outside any repo): `uvx copier copy --trust <template-url> <new-folder>` (`--trust` lets copier run the template's tasks, which create the git repository and an initial commit).
- Update to the latest template, from the repo root with a clean working tree: `uvx copier update --trust`. Core skills (see `skills/skill-maintenance/SKILL.md`) should update without conflicts, because users do not edit them. Resolve any conflicts with the user, then propose a commit.
