# Data Analysis Agent Template

A repository template for analysing your lab's data with a coding agent such as
Claude Code. The agent follows a scientific workflow (clarify the question,
plan, validate on a small scale, scale up, make figures). It saves each
analysis as reproducible scripts and keeps them under version control with git,
checking with you at each step. You adapt the template to your data once,
during setup. Adapted from the
[IBL AI agent](https://github.com/int-brain-lab/ibl-ai-agent).

## Quickstart

Create a repo for your data analysis project, then start your agent in it and
ask it to run the setup.

With Claude Code, from the project directory the command is:

```bash
uvx copier copy --trust <template-url> . && claude "set up this repo"
```

This is a plain message, not a slash command: `AGENTS.md` tells the agent to run
the setup when asked. Inside a running session, typing `install` also works (but
not `claude install` on the command line, which reinstalls Claude Code itself).
Any agent that reads `AGENTS.md` works the same way.

> [!WARNING]
> `--trust` lets copier run shell commands defined in the template's
> `copier.yml` (here: `git init` and an initial commit). Only use it with a
> template URL you trust, and check `_tasks` in `copier.yml` if in doubt.

See [docs/setup.md](docs/setup.md) for further details.

## Setup workflow
```mermaid
flowchart LR
    subgraph You
        A["copier copy"] --> B["Type install"]
        R["Review and approve"]
    end
    subgraph Agent
        C["Set up environment"] --> D["Open data paths file<br/>for you to fill in"]
        D --> E["Inspect data,<br/>draft domain notes"]
        E --> F["Propose packages,<br/>house style"]
        F --> G(["Run checks"])
    end
    B --> C
    E -.-> R
    F -.-> R
```

## Repository structure

**For humans to read**

| Path | What |
|---|---|
| `README.md` | This overview. |
| `docs/` | [Setup](docs/setup.md), [Adapting to your data](docs/adapting.md), and [Day-to-day workflow](docs/workflow.md). |

**For humans to fill in**

| Path | What |
|---|---|
| `examples/` | Your own example analyses. The agent turns them into a short house style. |
| `data_locations.local.yaml` (optional) | Where your data is on this machine. During setup the agent creates this file and opens it for you to fill in. It is gitignored, and there is an example format in `data_locations.example.yaml`. |


**For the agent to write, humans review**

| Path | What |
|---|---|
| `projects/<name>/` | One folder per analysis, created by the agent. It logs question, plan, pipeline and figure scripts. |
| `skills/domain/` | Knowledge about your data (datasets, terms, QC rules, house style). Drafted by the agent during setup; you review it. |
| `figures.mplstyle` | Shared style for publication figures. The agent can change it if requested. |

**For the agent only**

| Path | What |
|---|---|
| `AGENTS.md` | Main instructions: workflow, project layout, version control, rules. |
| `skills/` | Core skills: generic rules, updated from the template. Avoid editing them. |
| `CLAUDE.md` | Specific to Claude Code, it redirects Claude to `AGENTS.md`. |
| `.claude/` | Specific to Claude Code: a hook that checks every Python file the agent writes. Other agents are told in `AGENTS.md` to run the same check (`scripts/check_python.py`) themselves; for an agent that supports hooks, a similar adapter can call it automatically. |

**Tooling**

| Path | What |
|---|---|
| `pyproject.toml`, `uv.lock` | Project metadata and Python dependencies (`uv sync`). |
| `scripts/check_python.py` | Lints and type-checks a file (`ruff`, `ty`); used by agents. |
| `.pre-commit-config.yaml`, `.github/` | Checks run on every commit and in CI. |
| `tests/` | Tests for the tooling and for paths in the agent instructions. |
| `copier.yml`, `{{ _copier_conf.answers_file }}.jinja` | Template config. Not copied into your repo; your repo gets `.copier-answers.yml` instead. |
| `DESIGN.md` | Design decisions for template maintainers. Not copied into your repo. |

## Development

```bash
uv sync                          # environment, including dev tools

uv run prek install              # install prek for pre-commit hooks
uv run prek run --all-files      # run the checks now on all files
uv run pytest                    # run tests
```

## Next steps
* evals of the agent's behaviour (see `DESIGN.md`).
* an optional exploration/confirmation mode for confirmatory hypothesis testing: split the data along independent replicates, explore and lock statistical tests on one subset, then run them once on the other. A draft skill based on a similar one from IBL AI agent was removed in commit `2509bc1`; recover it with `git checkout 2509bc1~1 -- skills/exploration-confirmation`.
