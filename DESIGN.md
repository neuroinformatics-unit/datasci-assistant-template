

## Design decisions so far

**Distribution**
- The repo is a template project repo, not a package.
- We use a `copier` template rather than a GitHub template or a fork.
    - Forks of public repos must stay public, which many labs may not want.
    - Unlike Github templates, `copier` gives users updates through `copier update`.
- Users only need two `copier` commands (`copy`, `update`), in the `install` skill and `docs/setup.md`. Both take `--trust`, because `copier.yml` has `_tasks`: on first copy only, they `git init` the repo and make an initial commit.
- Not a Python package (`[tool.uv] package = false`, no build system). Dev tools are a `[dependency-groups]` group, installed by plain `uv sync`. Users' analysis packages go in `dependencies` via `uv add`, approved by the user and committed with `uv.lock`; no per-domain extras.

**Setup wizard**
- The `copier` questions cover the "mechanical" choices. So far only one: include the Claude Code hooks (`.claude/`).
- An agent-led setup (the `install` skill) creates `data_locations.local.yaml` from the example and opens it for the user to fill in dataset paths, then checks them (users can also give paths in chat).
- The agent then inspects the data and drafts the domain skill, including notes on each dataset (tables, what one row represents, fields).
- "Setup done" = the `install` prerequisite checks pass (environment, data paths). `TODO(domain)` markers appear only in the domain skill: the agent removes each as it fills the section (keeping the guidance comment) and lists leftovers at the end of setup, but they don't fail anything. Users don't need to know the convention.
- Skills split by who edits them: core skills updated from the template (`analysis`: default workflow, loading rules, metric validation, statistics; plus `install`, `scientific-coding-style`, `skill-maintenance`) and a single user-filled `domain` skill (dataset notes, derived quantities, packages, prerequisites, domain terms, QC rules, optional remote access; caveat cards, loading examples and house style in its `references/`). Fixed name `domain`, no renaming. `domain-access` and the `AGENT_DATA_OFFLINE` mode are dropped.
- Users don't edit core skills (that would conflict with `copier update`). When a core rule doesn't suit their data, the agent proposes an entry under "Exceptions to template rules" in the domain skill (rule overridden, what instead, why); once approved it takes precedence, as stated in `AGENTS.md`. Rules wrong for everyone go upstream as an issue.

**Default workflow**
- Clarify → plan → test small → scale up → figures.
- Keep the generic science habits: validate metrics with diagnostic plots, state the statistical unit, avoid pseudoreplication, explain parameter choices, and check with the user before large runs.
- Drop the data split and the exploratory/confirmatory phases from the default. They could come back later as an optional mode (see README "Next steps").

**Project files**
- Each project has `question.md` and `TODO.md`, plus git.
- `TODO.md` is the plan only: the user reviews it before execution, and a new agent session reads it to see what's done and what's next (git log shows only the past). Done steps are ticked with the script(s) they added, not their outputs: those are in each script's docstring and the step's commit.
- Drop `change-log.md`. Don't add a worklog. Commit messages carry the reason for each change. Approvals are implicit in the commits, which the user approves.

**Code layout**
- Two kinds of script, both percent-format (`# %%`) `.py` files:
  - `pipeline/NNN_name.py` writes everything it produces, QC plots included, to `processed/NNN_name/`.
  - `figures/figN_name.py` reads only from `processed/*/` and writes publication figures as PDF and PNG, using the shared `figures.mplstyle` at the repo root.
- Every script starts with a docstring listing its inputs and outputs in a structured way (templates in `skills/analysis/references/script_template.md`).
- Gitignore `processed/` entirely (QC figures included) and the PDF/PNG/SVG outputs in `figures/`: scripts can regenerate them. If outputs are too large for the repo folder, `processed/` can point to another location (e.g. a server or scratch disk) set in `data_locations.local.yaml`.

**Data locations**
- `data_locations.local.yaml` (gitignored) maps each dataset name to a path, plus an optional `processed` path and optional `code:` paths to local checkouts of the code that generated each dataset (a GitHub link and commit go in the domain skill's Datasets table, since they are shared across machines). It is the only list of available datasets; names are up to the user. Scripts read it directly with `yaml`; no resolver helper.
- The domain skill's dataset inventory holds optional notes keyed by the same names; for datasets without notes, the agent inspects the files. Notes stay out of the YAML because they should be versioned and shared across machines.
- Single-file goal: the YAML is the only config file users edit by hand (and the agent can write it). Users also drop their own analyses into `examples/`; everything else (domain skill, house style, `figures.mplstyle`) the agent edits with approval. The agent drafts and updates the inventory notes, with approval.
- Dropped from IBL: config lookup chain (`AGENT_DATA_LOCATIONS`, per-project overrides), version folders with `preferred_version`, and required `schema.yaml` per dataset. To pin a version, point the path at its folder.

**Version control**
- One branch per analysis (`analysis/<slug>`).
    - One commit per completed `TODO.md` step. The agent proposes the files and message and the user approves. The agent never pushes without asking.
    - Tags are optional: the agent suggests one at moments worth finding again, and the user names it or declines.
- Changes to the agent's own skills go on a separate branch from the analysis.
- Rules live in a short section of `AGENTS.md`. At most, a Stop hook that only reminds the user to commit.

**Template-only files**
- `copier.yml`, `DESIGN.md`, `NOTES.md` (gitignored maintainer handoff notes) and `tests/test_template.py` are excluded from generated repos (`_exclude` in `copier.yml`).

**Examples**
- The user's own example analyses go in `examples/`, read only when needed. Alternatively, local paths (`examples:` in `data_locations.local.yaml`) or pinned GitHub links (Sources in the house style, so they are shared). External code, examples or generating code alike, is cloned to `.cache/code/` and never run (rule in AGENTS.md).
- During setup, the agent distils them into a short `skills/domain/references/house_style.md`, to avoid loading large examples into the context every time.

**Docs**
- Three Markdown pages (plus an index): setup, adapting to your data, and day-to-day workflow. No docs site for now.
- `docs/` is for users only; agent guidance and long technical detail go in `skills/*/references/`.

**Checks**
- Move checks if possible and fast to a local pre-commit hook.
- CI already runs pre-commit.
- Added `gitleaks`, `check-added-large-files`, and a local `instruction-links` hook that runs `tests/test_skill_references.py` (every local path cited in `AGENTS.md`, `skills/` and `docs/` exists).
- Type checking with `ty` (replaces mypy). Pre-commit and CI check helper code and tests only (`[tool.ty.src]`), so scientists are never blocked at commit time. Agent-agnostic `scripts/check_python.py <file>` runs `ruff` and `ty`; `AGENTS.md` tells every agent to run it after editing Python, and a Claude Code `PostToolUse` hook (`.claude/hooks/`) runs it automatically. Other agents' hooks can be added as thin adapters when needed.
- Style rule: annotate function signatures; array shapes go in docstrings.


**Tests**
- pytest covers only what the template ships (`scripts/`, `.claude/hooks/`, `figures.mplstyle`, skill references, later helpers).
    - It doesn't cover analysis scripts users write.
    - Agent behaviour is covered by Evals.

Current tests:
- Unit tests for the template's own tooling: `scripts/check_python.py` and its Claude Code hook.
- `figures.mplstyle` loads in matplotlib.
- Template generation (`tests/test_template.py`, template-only):
    - `copier copy` into a temp dir, once per value of `claude_code`,
    - template-only files are excluded,
    - the generated repo passes `pytest` and `prek run --all-files` (the prek check needs network access).
- Skill structure:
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
