---
name: domain
# TODO(domain): rewrite the description for your data, e.g. "Use this skill when loading or analysing two-photon imaging data from the X lab."
description: Use this skill when loading or analysing this repository's data - dataset notes, packages, prerequisites, domain terms, and QC rules.
---

# Domain notes

Knowledge specific to this lab's data. Generic analysis rules live in `skills/analysis/SKILL.md`. The user and agent fill this in during setup (`skills/install/SKILL.md`); every section is optional, so delete what does not apply. Update sections when you learn something durable about the data, with the user's approval. Users may answer setup questions in place, but otherwise should not need to edit this file by hand.

## Datasets
The datasets available on this machine are the keys under `datasets:` in `data_locations.local.yaml`. This table holds optional notes on them, keyed by the same names; for a dataset with no notes, inspect its files before loading. A row with no path in the YAML is not available on this machine.
<!-- TODO(domain): one row per dataset, from preferred to last resort. Full
schemas belong in references/<dataset>.md, not here. -->

| Dataset | One row = | Contents | Size | Preferred for |
|---|---|---|---|---|
| `<dataset_name>` | e.g. one unit / trial / sample | | | |

## Derived quantities to reuse
<!-- TODO(domain): precomputed features to reuse instead of recomputing: name,
definition, parameters, and which dataset has them. -->
- `<feature>`: `<definition, window/parameters>`, in `<dataset>`.

## Packages and APIs
<!-- TODO(domain): libraries/classes to use before writing custom code. -->
- `<package.Loader>`: `<when to use>`.

## Prerequisites
<!-- TODO(domain): what `skills/install/SKILL.md` must check before loading this
data. Write "none" rather than deleting a bullet. Python packages are not
listed here: they are in pyproject.toml (see "Packages and APIs"). -->
- Credentials or accounts: `<env var or credential file; never print secrets>`.
- Dataset download: `<script or URL, destination folder, whether user authorization is needed>`.
- Citation / acknowledgement wording: `<text to include when sharing results>`.

## Domain terms
<!-- TODO(domain): vague terms users commonly ask about, the candidate metrics
for each, and what each can confound. This is where domain expertise matters
most. -->

| Term | Candidate metrics | Common pitfall |
|---|---|---|
| `<e.g. "timescale">` | `<metric A>`, `<metric B>` | `<what it confounds>` |

## QC rules
<!-- TODO(domain): canonical QC labels/thresholds that must be applied, which
measurements are known to be robust or fragile (with sources), and what counts
as an independent unit in this data. -->
- `<e.g. use only units with label == 1>`

## Remote access
<!-- TODO(domain): only if data come from a remote service: endpoint, how to
authenticate (env var; never print secrets), and which calls reach the network.
Do not connect unless the user asks for live data. -->

## Exceptions to template rules
<!-- Only when a rule in another skill (`analysis`, `install`,
`skill-maintenance`) or AGENTS.md does not suit this data. Each
entry: the file and rule it overrides, what to do instead, and why. Coding
conventions go in `references/house_style.md` instead. -->
- `<skills/analysis/SKILL.md: rule>`: `<what to do instead>`, because `<reason>`.

## References
- `references/loading_examples.md`: code to read the data.
- `references/house_style.md`: lab coding conventions, distilled from `examples/`.
- `references/caveats/README.md`: caveat cards for metric proposals and adversarial checks.
