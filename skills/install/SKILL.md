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
Run when the user types `install` or asks to set up the repo. Go step by step, explain each, and ask before writing files. `TODO(domain)` comments in `skills/domain/` say what each section needs; when you fill a section, remove its `TODO(domain):` prefix and keep the guidance. Collect the user's answers in files, as in `AGENTS.md` (Communication style).
1. **Environment.** Run the Analysis and Version control prerequisite checks. `copier copy --trust` creates the git repository and an initial commit. If the repo is not a git repository, or has no commits (git had no `user.name`/`user.email`), say so and, once the user agrees, finish it yourself rather than asking the user to: `git init -b main` if needed, ask for a name and email if missing and set them for this repo only, then `git add -A` and `git commit -m "Initial commit from template"`. Then run `uv run prek install` so checks run on every commit (it needs the git repository).
2. **Data locations.** If `data_locations.local.yaml` does not exist, copy it from `data_locations.example.yaml`. Open it and ask the user to add one line per dataset (a name of their choice and its path on this machine) and optionally set `processed` for pipeline outputs (e.g. a scratch drive) and, per dataset, the code that generated it: a local checkout under `code:`, or a GitHub link with the commit or tag that produced the data (you record the link in step 3). Both are optional. Also ask for example analyses: files copied into `examples/`, local paths under `examples:`, or GitHub links pinned to a commit (record these under Sources in `skills/domain/references/house_style.md`); ask for specific files or folders rather than whole repos. All optional. Then check every path exists and that `<dataset_name>` placeholders are gone. Never overwrite paths the user already set.
3. **Domain skill.** For each dataset with generating code (see `skills/analysis/SKILL.md`, Loading data), read it first and cite `file:line` for facts taken from it. Inspect a small slice of each dataset: file formats, tables, fields, what one row represents, and size. Write its row in the Datasets table of `skills/domain/SKILL.md` and a minimal example in `skills/domain/references/loading_examples.md`. Put the questions the code and data did not answer (derived quantities, domain terms, QC rules, the independent unit) as `Q:` comments in the section of `skills/domain/SKILL.md` each belongs to, open the file, and once the answers are folded in, show the resulting diff for approval.
4. **Packages.** Propose candidates before asking: packages imported in the example analyses, and readers for the file formats found in step 3 (e.g. `.nwb` → `pynwb`). Ask which the lab uses and what is missing. Add approved ones with `uv add` and note them in "Packages and APIs".
5. **House style.** If there are example analyses (`examples/`, `examples:` paths, or house-style Sources; external ones as in `AGENTS.md`, Scope Boundaries), distil their conventions into `skills/domain/references/house_style.md` (short bullets, each citing its example as a repo path, local path, or `repo@commit:path`) and show it for approval.
6. **Finish.** Run all prerequisite checks; setup is done when they pass. List any remaining `TODO(domain)` markers (`git grep -n "TODO(domain)"`) as optional follow-ups; they do not block analysis. Propose a commit of the setup changes (`data_locations.local.yaml` is gitignored and stays local).

## Template updates
The repo is generated from a copier template; `.copier-answers.yml` records the template source and version.
- New repo (run by the user, outside any repo): `uvx copier copy --trust <template-url> <new-folder>` (`--trust` lets copier run the template's tasks, which create the git repository and an initial commit).
- Update to the latest template, from the repo root with a clean working tree: `uvx copier update --trust`. Core skills (see `skills/skill-maintenance/SKILL.md`) should update without conflicts, because users do not edit them. Resolve any conflicts with the user, then propose a commit.
