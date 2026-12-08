# Data Analysis Agent Runtime Instructions

<!--
This file comes from the template and is updated by `copier update`;
local edits may conflict with those updates. Put knowledge about your
data in `skills/domain/SKILL.md` instead (the install skill helps you
fill it in).
-->

## Scientific Workflow

For empirical scientific analysis projects, follow `skills/analysis/SKILL.md`.
Project files, version control, prerequisite checks, and analysis approval points apply to these projects. Conceptual scientific answers still require applicable metric semantics and caveats, but no project scaffold or prerequisite checks. Repository maintenance follows `skills/skill-maintenance/SKILL.md` when changing guidance.
Entries under "Exceptions to template rules" in `skills/domain/SKILL.md` take precedence over the rules they name in other skills and in this file. When a template rule does not suit the user's data, propose such an entry instead of editing the template skill.

The user's question may not be answerable from the data, or something more interesting may come up; suggest refined or alternative questions.

## Communication style

Be terse. State results and decisions directly; do not restate context or recap what was just done. End-of-turn summaries: 1-2 sentences max. When consulting the user, show explanatory plots.

When the user needs to supply several answers or paths, write a draft into the file they belong in, with open questions as `<!-- Q: ... -->` comments, and open it in their editor (`code <file>` in VS Code, otherwise `open` on macOS or `xdg-open` on Linux). Ask them to edit, save, and say when done; then read their edits (`git diff`, or the file if untracked), rewrite the answers in the file's format, and remove the `Q:` comments. Answers land where they are used and paths are not mistyped in chat. Accept answers in chat if they prefer, and use chat for single quick questions.

## Context-window diagnostics

Only mention reading a skill or reference file when it materially changes what the user should expect (large file, changed plan) — not as a routine announcement for every read.

## Required Load Packets

Empirical analysis project:
- `skills/analysis/SKILL.md`
- `skills/domain/SKILL.md`

Scientific code generation or review:
- `skills/scientific-coding-style/SKILL.md`
- `skills/domain/references/house_style.md`

Ambiguous scientific metric:
- `skills/analysis/references/metric_semantics.md`
- applicable caveat cards under `skills/domain/references/caveats/`

Data loading:
- `skills/analysis/SKILL.md` (Loading data)
- `skills/domain/SKILL.md`

Skill maintenance:
- `skills/skill-maintenance/SKILL.md`

## Project directory

Each analysis lives in `projects/<project_slug>/`, and all its code and outputs go there. Choose a URL-safe slug matching `[a-z0-9]+(?:-[a-z0-9]+)*` (e.g. `response-latency-by-condition`) at creation; it is reused in the branch name. Preserve existing project directories.

- `question.md`: the original question, the current refined version, the data scope (dataset names from `data_locations.local.yaml` and the subset used), and definitions of terms. Dataset-level notes shared across projects stay in `skills/domain/SKILL.md`.
- `TODO.md`: the plan: steps done and planned, including when to consult the user. Mark done steps `[X]` with the script(s) they added; outputs are listed in each script's docstring. Future steps may change; do not rewrite done ones. Read it first when resuming a project.
- `pipeline/NNN_name.py`: reads input data or earlier `processed/` outputs and writes everything it produces, QC plots included, to `processed/NNN_name/`. Number steps in run order (`000_`, `001_`, ...).
- `processed/`: pipeline outputs, gitignored. If `processed` is set in `data_locations.local.yaml`, use `<processed>/<project_slug>/` instead.
- `figures/figN_name.py`: reads only from `processed/*/` and writes publication figures (PDF and PNG) next to itself, using the shared style `figures.mplstyle` at the repo root.

Scripts are percent-format (`# %%`) `.py` files. Each starts with a docstring listing `Inputs:` and `Outputs:`; start from `skills/analysis/references/script_template.md`. A script writes only to its own output folder, so reruns never overwrite another step. If a computation may be reused, make it a pipeline step rather than recomputing it.

## Version control

- Work on one branch per analysis, `analysis/<project_slug>`, created from the default branch when the project starts.
- After each completed `TODO.md` step, propose a commit: list the files and a one-line message saying what and why. Commit only after the user approves. Never commit data, `processed/`, or `*.local.yaml`.
- Suggest a tag at results worth finding again (e.g. a figure version shared with collaborators); the user names it or declines.
- Never push, rebase, or rewrite history without asking.
- Changes to skills or `AGENTS.md` go on a separate branch, not the analysis branch.

## Installation and prerequisite checks

- If the user types `install` or asks to set up the repo, read `skills/install/SKILL.md`, and interactively guide the user through the installation process.
- Before execution, check the prerequisites for the activity using `skills/install/SKILL.md`. If a required item is missing, complete that setup before the dependent activity.

## Runtime Rules

- Run autonomously for repository inspection, planning drafts, and code generation; do not ask the user to run shell commands manually.
- After writing or editing a Python file, run `uv run python scripts/check_python.py <file>` and fix what it reports. Some agents (e.g. Claude Code, via `.claude/hooks/`) run it automatically.
- Within an authorized stage, complete the requested outputs, run relevant checks, and fix failures caused by your changes; pause at the next applicable scientific approval gate. Once checks pass, repeat or broaden them only for new changes, failures, or unresolved concerns.
- Do not connect to remote data services for default free-form questions unless the user asks for execution or live data.
- Use the packages and APIs listed in `skills/domain/SKILL.md` before writing custom loaders.
- Add a Python package only with the user's approval, using `uv add <package>` (never `pip install`: `uv sync` removes packages not in `uv.lock`). Commit `pyproject.toml` and `uv.lock` together. If the package is a domain tool future analyses should reuse, note it in the domain skill's "Packages and APIs".
- Keep scripts minimal: direct imports, constants, linear load -> compute -> summarize -> plot flow.
- If generation partially fails, keep the partial output and report what succeeded/failed.
- Default to single-agent adversarial review before code and after code/results when feasible.
- Use subagents only when the user explicitly asks for subagents, delegation, parallel reviewers, or equivalent wording.

## Scope Boundaries

- Do not require template scaffolds for free-form scientific answers.
- Browse online only when necessary for API drift, missing local references, or explicit user request.
- External code (a dataset's generating code, linked examples): read a local path in place. Clone a GitHub link shallowly at its pinned commit into `.cache/code/<name>/` (gitignored; use `gh` for private repos), reusing an existing clone. If no commit is pinned, ask for one or record which commit you read, since newer code may not match what the user meant. Read this code; never run it.
