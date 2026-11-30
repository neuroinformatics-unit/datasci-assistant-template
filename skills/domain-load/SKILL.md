---
name: domain-load
# TODO(domain): rename to `<domain>-load` and rewrite the description.
description: Use this skill when loading <DOMAIN> data, preferring the smallest sufficient local surface before remote or per-replicate loaders.
---

# <DOMAIN> Load

## Use this skill when
- A scientific question requires loading data.
- You need to choose between configured local datasets, aggregate tables, and per-replicate loaders.

## Dataset inventory
<!-- TODO(domain): one row per dataset surface the agent may use. Order rows from
preferred to last resort. Full schemas belong in docs/<dataset>.md, not here. -->

| Dataset | Config key | Row grain | Contents | Size | Preferred for |
|---|---|---|---|---|---|
| `<local_dataset>` | `datasets.<local_dataset>.root` | e.g. one row per unit / trial / sample | | | |
| `<remote_api>` | n/a | per replicate | everything else | | fields missing locally |

## Shipped derived quantities
<!-- TODO(domain): list precomputed features the agent must reuse instead of
recomputing (cf. "Save intermediate results" in AGENTS.md). For each: name,
definition, parameters used, version introduced. -->
- `<feature>`: <definition, window/parameters>, available from `<dataset>` ≥ `<version>`.

## Replicates and split units
<!-- TODO(domain): what counts as an independent replicate in this data, and the
recommended unit for the exploration/confirmation split. exploration-confirmation
reads this section. -->
- Independent replicate: `<subject | session | site | ...>`.
- Recommended split unit: `<...>`, because `<reason>`.
- Known non-independence: `<e.g. repeated recordings of the same subject>`.
- Useful exploration subsets: `<e.g. a standardized pilot cohort>`, see `references/<file>.md`.

## References
<!-- TODO(domain): add task-shaped references; keep this list in sync with files. -->
- `references/loading_examples.md`: minimal working code for each dataset surface.
- `../../docs/data_locations.md`: machine-local data-root configuration.

## Prerequisites
<!-- TODO(domain): what `skills/install/SKILL.md` must check before loading this
data. Leave a bullet as "none" rather than deleting it. -->
- Extra Python packages / `uv` extras: `<e.g. uv sync --extra <domain>>`.
- Credentials or accounts: `<env var or credential file; never print secrets>`.
- Dataset download: `<script or URL, destination folder, whether user authorization is needed>`.
- Citation / acknowledgement wording for reports: `<text the report's Data section must include>`.

## Standard APIs
<!-- TODO(domain): the libraries/classes the agent should use before writing custom code. -->
- `<package.Loader>`: <when to use>.

## Workflow
1. Resolve dataset roots from `data_locations.local.yaml`; do not assume reusable data live in this repo.
2. Inspect the dataset's `schema.yaml`; confirm the needed fields and row grain exist.
3. Load the smallest surface that answers the question; restrict columns, replicates, and time ranges.
4. Prefer configured local datasets and cached files over remote loading when present and sufficient.
5. Use per-replicate or remote loaders only when the requested metric cannot be obtained locally; state why.
6. Record dataset path/version, data scope, and cache assumptions.

## Quality gates
- Reject plans that bypass an adequate local dataset.
- Reject table choices with the wrong row grain when a correct-grain table exists.
- Reject high-fanout per-replicate loops when a narrow local path is available.
- Fail fast on missing critical fields.
- Emit explicit warnings for optional missing modalities.
<!-- TODO(domain): add domain QC gates (e.g. quality labels that must be applied). -->
