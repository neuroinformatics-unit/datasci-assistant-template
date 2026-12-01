

## Design decisions so far

**Distribution**
- The repo is a template project repo, not a package.
- We use a `copier` template rather than a GitHub template or a fork.
    - Forks of public repos must stay public, which many labs may not want.
    - Unlike Github templates, `copier` gives users updates through `copier update`.
- Users only need two `copier` commands (`copy`, `update`), in the `install` skill and `docs/setup.md`.
- Not a Python package (`[tool.uv] package = false`, no build system). Dev tools are a `[dependency-groups]` group, installed by plain `uv sync`. Users' analysis packages go in `dependencies` via `uv add`, approved by the user and committed with `uv.lock`; no per-domain extras.

**Setup wizard**
- The `copier` questions cover the "mechanical" choices. So far only one: include the Claude Code hooks (`.claude/`).
- An agent-led setup (the `install` skill) asks the user where their data are and writes `data_locations.local.yaml` (users can also edit it by hand).
- The agent then inspects the data and drafts the domain skill, including notes on each dataset (tables, what one row represents, fields).
- "Setup done" = the `install` prerequisite checks pass (environment, data paths). `TODO(domain)` markers appear only in the domain skill: the agent removes each as it fills the section (keeping the guidance comment) and lists leftovers at the end of setup, but they don't fail anything. Users don't need to know the convention.
- Skills split by who edits them: core `analysis` (default workflow, loading rules, metric validation, statistics; updated from the template) and a single user-filled `domain` skill (dataset notes, derived quantities, packages, prerequisites, domain terms, QC rules, optional remote access; caveat cards and loading examples in its `references/`). Fixed name `domain`, no renaming. `domain-access` and the `AGENT_DATA_OFFLINE` mode are dropped.

**Default workflow**
- Clarify → plan → test small → scale up → figures.
- Keep the generic science habits: validate metrics with diagnostic plots, state the statistical unit, avoid pseudoreplication, explain parameter choices, and check with the user before large runs.
- Drop the data split and the exploratory/confirmatory phases from the default. They could come back later as an optional mode (see README "Next steps").

**Project files**
- Each project has `question.md` and `TODO.md`, plus git.
- Drop `change-log.md`. Don't add a worklog. Commit messages carry the reason for each change, and ticked `TODO.md` items record outputs and approvals.

**Code layout**
- Two kinds of script, both percent-format (`# %%`) `.py` files:
  - `pipeline/NNN_name.py` writes everything it produces, QC plots included, to `processed/NNN_name/`.
  - `figures/figN_name.py` reads only from `processed/*/` and writes publication figures as PDF and PNG, using the shared `figures.mplstyle` at the repo root.
- Every script starts with a docstring listing its inputs and outputs in a structured way (templates in `skills/analysis/references/script_template.md`).
- Gitignore `processed/` entirely (QC figures included) and the PDF/PNG/SVG outputs in `figures/`: scripts can regenerate them. If outputs are too large for the repo folder, `processed/` can point to another location (e.g. a server or scratch disk) set in `data_locations.local.yaml`.

**Data locations**
- `data_locations.local.yaml` (gitignored) maps each dataset name to a path, plus an optional `processed` path. It is the only list of available datasets; names are up to the user. Scripts read it directly with `yaml`; no resolver helper.
- The domain skill's dataset inventory holds optional notes keyed by the same names; for datasets without notes, the agent inspects the files. Notes stay out of the YAML because they should be versioned and shared across machines.
- Single-file goal: the YAML is the only file users edit by hand (and the agent can write it). The agent drafts and updates the inventory notes, with approval.
- Dropped from IBL: config lookup chain (`AGENT_DATA_LOCATIONS`, per-project overrides), version folders with `preferred_version`, and required `schema.yaml` per dataset. To pin a version, point the path at its folder.

**Version control**
- One branch per analysis (`analysis/<slug>`).
    - One commit per completed `TODO.md` step. The agent proposes the files and message and the user approves. The agent never pushes without asking.
    - Tags are optional: the agent suggests one at moments worth finding again, and the user names it or declines.
- Changes to the agent's own skills go on a separate branch from the analysis.
- Rules live in a short section of `AGENTS.md`. At most, a Stop hook that only reminds the user to commit.

**Examples**
- The user's own example analyses go in `examples/`, read only when needed.
- During setup, the agent distils them into a short `skills/domain/references/house_style.md`, to avoid loading large examples into the context every time.

**Docs**
- Three Markdown pages: setup, adapting to your data, and day-to-day workflow. No docs site for now.

**Checks**
- Move checks if possible and fast to a local pre-commit hook.
- CI already runs pre-commit.
- Added link check, `gitleaks` and `check-added-large-files`.
- Type checking with `ty` (replaces mypy). Pre-commit and CI check helper code and tests only (`[tool.ty.src]`), so scientists are never blocked at commit time. Agent-agnostic `scripts/check_python.py <file>` runs `ruff` and `ty`; `AGENTS.md` tells every agent to run it after editing Python, and a Claude Code `PostToolUse` hook (`.claude/hooks/`) runs it automatically. Other agents' hooks can be added as thin adapters when needed.
- Style rule: annotate function signatures; array shapes go in docstrings.


**Tests**
- pytest covers only code the template ships (`scripts/`, `.claude/hooks/`, later helpers).
    - It doesn't cover analysis scripts users write.
    - Agent behaviour is covered by Evals.

Some tests to include:
- Check template generation (once on copier):
    - Unit tests for the template's own tooling: `scripts/check_python.py` and its Claude Code hook.
    - `copier copy` with default answers into a temp dir,
    - then check the generated repo passes `pytest` and `prek run --all-files` (done, for both answers; the prek check needs network access).
- Check the skill structure (already exists):
    - each skill's frontmatter `name` matches its folder, and
    - every skill named in `AGENTS.md`'s "Required Load Packets" exists.

**Evals** (not implemented yet)
- A small synthetic dataset with a planted effect, which doubles as the tutorial.
- Check first from the files the agent leaves behind: layout, `TODO.md` updated, commits made, user consulted before large runs.
- Use an LLM judge only for quality. Run evals headless with `claude -p`.


**Type checking**

We decide to use `ty` following our use of other Astral tools like `uv` and `ruff`. However, ty is still pre-1.0, so expect occasional false positives or behaviour changes when you update it.

We want the agent to follow good practices and maintainers to be able to use type checking too, but we don't want users to be blocked by it when working on an analysis script. So we suggest the following regarding where to run it:

| Code | Check | Who it affects |
|---|---|---|
| Scripts the agent writes | A Claude Code `PostToolUse` hook on Edit/Write of `.py` files runs `ty check` and `ruff check` on that file and feeds the errors back to the agent | Only the agent, which fixes them before showing you the code |
| Helper code and tests | A pre-commit hook, which also runs in CI | Maintainers |
| Scripts scientists write or edit themselves | No blocking check | No one |


**Not porting from IBL**
- `ask`, `secret_scan`, `submit`, the report skill (Quarto, GitHub Pages publishing; may return as optional), the dataset builders and download scripts, and the anatomy and neuropixel skills.


**References**
- https://github.com/int-brain-lab/ibl-ai-agent
- https://python-cookiecutter.neuroinformatics.dev/
- https://github.com/erlichlab/delab-skills

**Still to decide**
- **Versioning `processed/`:** later, with DVC or similar.
