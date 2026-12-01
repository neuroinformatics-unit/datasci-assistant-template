# Data Analysis Agent Runtime Instructions

<!--
Template file. Dataset-specific knowledge goes in `skills/domain/SKILL.md`;
the install skill guides filling it in. Search for `TODO(domain)` for the rest.
-->

## Scientific Workflow

For empirical scientific analysis projects, follow `skills/analysis/SKILL.md`. Only when the user wants to statistically confirm hypotheses and the data have enough independent replicates, also follow `skills/exploration-confirmation/SKILL.md` (data split, locked tests).
Project planning files, execution preflight, and analysis approval points apply to these projects. Conceptual scientific answers still require applicable metric semantics and caveats, but no project scaffold or execution preflight. Repository maintenance follows `skills/skill-maintenance/SKILL.md` when changing guidance.

## Be flexible

The user's original question might not be answerable from the data, or might not be as interesting as something else that comes up in exploration. Feel free to suggest refined or alternative questions to the user.

Scientific metrics have tunable parameters. Pick them carefully from exploratory analysis before locking for confirmatory tests. Consider grid search or other systematic methods of choice, and explain to the user why you picked these parameters.

## Start small

Don't run big analyses without first testing on a small scale: test code on individual replicates (e.g. one subject, session, or recording) before running on all data. Perform diagnostics on metrics on a small scale within the exploration set.

Before performing a large run, estimate how long it will take based on previous small-scale tests. Consult with the user before starting, presenting acceleration options such as vectorization or parallelization if available.

## Save intermediate results

Prefer derived datasets the repository already ships over recomputing them; the domain skill lists these (see `skills/domain/SKILL.md`). Save other reusable computations in the project's `artifacts/` directory (see Project directory). Keep checkpoints incremental so new computations can be added without rerunning existing ones.

Do this whenever you think the results of a computation will possibly be used again. If you find yourself running a computation twice, that is a sign you should have saved an artifact.

## Keep a running plan

Before starting an empirical analysis project, resolve its directory as described below and create `TODO.md`. Give each step a check box `[ ]`. When a step is complete make it `[X]`, also listing any code and output files generated.

The TODO should also list points when to consult the user for feedback. Before starting execution, show this plan to the user and ask for feedback, including on how often they want to be consulted. By default, consult the user often during exploratory analysis, and certainly before proceeding to confirmatory analysis. When consulting the user provide plentiful explanatory plots.

Keep a running summary of the explicated question and term definitions in the project's `question.md`.

Both `TODO.md` and `question.md` can be dynamic: as exploration proceeds, the question and TODO items not yet performed can change. But don't change items already completed. Record changes to either file in the project's `change-log.md`.

## Communication style

Be terse. State results and decisions directly; do not restate context or recap what was just done. End-of-turn summaries: 1-2 sentences max.

## Context-window diagnostics

Only mention reading a skill or reference file when it materially changes what the user should expect (large file, changed plan) — not as a routine announcement for every read.

## Required Load Packets

Empirical analysis project:
- `skills/analysis/SKILL.md`
- `skills/domain/SKILL.md`
- `skills/exploration-confirmation/SKILL.md` only for confirmatory hypothesis testing

Scientific code generation or review:
- `skills/scientific-coding-style/SKILL.md`

Ambiguous scientific metric:
- `skills/analysis/references/metric_semantics.md`
- applicable caveat cards under `skills/domain/references/caveats/`

Data loading:
- `skills/analysis/SKILL.md` (Loading data)
- `skills/domain/SKILL.md`

<!-- TODO(domain): add packets for specialised tasks, one block per task type, e.g.
Raw signal preprocessing:
- `skills/<domain>-preprocess/SKILL.md`
-->

Skill maintenance:
- `skills/skill-maintenance/SKILL.md`

## Project directory

Before starting a scientific analysis, check for an optional repo-root
`agent.local.yaml`. If present and it defines `project_root`, use that
directory as the project root. Resolve a relative `project_root` against the
repository root.

If no local config is present, use the repository-local `projects/` directory.
All scientific project outputs belong under `<project_root>/<project_slug>/`, and
nowhere else.

For new projects, choose a URL-safe `<project_slug>` matching
`[a-z0-9]+(?:-[a-z0-9]+)*` (e.g. `response-latency-by-condition`) at creation time,
so it can be reused in branch names. Preserve existing project directories.

- `<project_root>/<project_slug>/question.md` a dynamic document containing the original question, current refined explication, definitions of terms, and definition of exploration and confirmation sets;
- `<project_root>/<project_slug>/TODO.md` for a sequential list of steps performed and planned. Change [ ] to [X] on completion and list output files generated. You can change future plans in the list but do not change descriptions of steps already performed;
- `<project_root>/<project_slug>/change-log.md` a list of changes to `question.md` and `TODO.md`, with date-times;
- `<project_root>/<project_slug>/artifacts` for things like intermediate npy files for later reuse;
- `<project_root>/<project_slug>/exploratory-analyses` for Python files, validation diagnostics, risk notes, and outputs of exploratory analyses;
- `<project_root>/<project_slug>/confirmatory-analyses` for Python files and outputs of confirmatory analyses;
- `<project_root>/<project_slug>/instruction-suggestions.md` for proposed durable guidance changes, when useful.

## File naming

Within these directories, name Python and output files numerically prefixed to indicate turn number, e.g. `000_determine_data_split.py`, `000_determine_data_split.png`, `001_view_distributions.py`, `001_view_distributions.png`, etc.

## Installation and preflight

- If the user types `install`, read `skills/install/SKILL.md`, and interactively guide the user through the installation process.
- Before execution, check the prerequisites for the activity using `skills/install/SKILL.md`. If a required item is missing, complete that setup before the dependent activity.

## Runtime Rules

- Run autonomously for repository inspection, planning drafts, and code generation; do not ask the user to run shell commands manually.
- After writing or editing a Python file, run `uv run python scripts/check_python.py <file>` and fix what it reports. Some agents (e.g. Claude Code, via `.claude/hooks/`) run it automatically.
- Within an authorized stage, complete the requested artifacts, run relevant checks, and fix failures caused by your changes; pause at the next applicable scientific approval gate. Once checks pass, repeat or broaden them only for new changes, failures, or unresolved concerns.
- Do not connect to remote data services for default free-form questions unless the user asks for execution or live data.
- Use the packages and APIs listed in `skills/domain/SKILL.md` before writing custom loaders.
- Keep scripts minimal: direct imports, constants, linear load -> compute -> summarize -> plot flow.
- If generation partially fails, keep the partial artifact and report what succeeded/failed.
- Default to single-agent adversarial review before code and after code/results when feasible.
- Use subagents only when the user explicitly asks for subagents, delegation, parallel reviewers, or equivalent wording.

## Scope Boundaries

- Do not require template scaffolds for free-form scientific answers.
- Browse online only when necessary for API drift, missing local references, or explicit user request.
