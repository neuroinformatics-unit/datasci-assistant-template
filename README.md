# Data Analysis Agent Template (draft)

Draft of a domain-neutral data-analysis agent, extracted from the IBL AI Agent repo. See `NOTES.md` for status and next steps.

- `AGENTS.md`: generic runtime instructions (workflow, project layout, gates).
- Core skills (domain-neutral): `skills/analysis/`, `skills/exploration-confirmation/`, `skills/install/`, `skills/scientific-coding-style/`, `skills/skill-maintenance/`.
- `skills/domain/`: dataset-specific notes, filled in during setup.

To adapt: `grep -rn "TODO(domain)\|<DOMAIN>" .` and fill in every hit. `TODO(template)` marks gaps in the template itself.

Setup: `uv sync --extra dev`, then `uv run prek install` to run the pre-commit hooks (ruff, ty, codespell, file hygiene, `uv.lock` sync) on every commit. Run them on demand with `uv run prek run --all-files`, and the tests (including the instruction link check) with `uv run pytest`. CI runs both.

## Not yet in this draft

- A `doctor` command to check setup.

Renamed identifiers vs the IBL version: `ibl-agent.local.yaml` → `agent.local.yaml`.
