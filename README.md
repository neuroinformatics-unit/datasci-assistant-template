# Data Analysis Agent Template (draft)

Draft of a domain-neutral data-analysis agent, extracted from the IBL AI Agent repo. See `NOTES.md` for status and next steps.

- `AGENTS.md`: generic runtime instructions (workflow, project layout, gates, offline mode).
- Core skills (domain-neutral): `skills/exploration-confirmation/`, `skills/report/`, `skills/install/`, `skills/scientific-coding-style/`, `skills/skill-maintenance/`.
- `skills/domain-access/`, `skills/domain-load/`, `skills/domain-analyze/`: stubs for a domain pack. Rename to `<domain>-*`.

To adapt: `grep -rn "TODO(domain)\|<DOMAIN>" .` and fill in every hit. `TODO(template)` marks gaps in the template itself.

Setup: `uv sync --extra dev`, then `uv run prek install` to run the pre-commit hooks (ruff, mypy, codespell, file hygiene, `uv.lock` sync) on every commit. Run them on demand with `uv run prek run --all-files`, and the tests (including the instruction link check) with `uv run pytest`. CI runs both.

## Not yet in this draft

- `data_locations.example.yaml` and an example `schema.yaml` (referenced by `docs/data_locations.md`).
- The Python package (config resolution, report publishing, `doctor`). `skills/report/` and `docs/data_locations.md` use placeholders until then.

Renamed identifiers vs the IBL version: `IBL_AGENT_DATA_OFFLINE` → `AGENT_DATA_OFFLINE`, `IBL_AGENT_DATA_LOCATIONS` → `AGENT_DATA_LOCATIONS`, `ibl-agent.local.yaml` → `agent.local.yaml`.
