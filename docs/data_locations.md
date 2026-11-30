# Data Locations

Large local datasets do not belong in this repository. The repo defines dataset
schemas and loading rules; each user records where the actual data live on their
own computer.

## Local config

Copy `data_locations.example.yaml` to `data_locations.local.yaml` at the repo
root and fill in paths for this machine. `data_locations.local.yaml` is
gitignored.

<!-- TODO(template): data_locations.example.yaml is not in the template yet. -->

```bash
cp data_locations.example.yaml data_locations.local.yaml
```

```yaml
datasets:
  <dataset_a>:
    root: "/path/to/data/<dataset_a>"
    preferred_version: latest

  <dataset_b>:
    root: "/path/to/data/<dataset_b>/1.0.0"   # exact version: a manual pin

# Optional: other machine-local caches the domain pack uses, e.g. a remote
# client's download cache.
# <cache_name>:
#   root: "/path/to/cache"
```

Dataset names are the keys the domain pack lists in the "Dataset inventory" of
`skills/domain-load/SKILL.md`, and the keys reports use in `data_version`.

`root` may be either:
- a directory containing version folders, each with its own `schema.yaml`
  (e.g. `<root>/1.1.0/schema.yaml`); or
- one exact dataset directory containing `schema.yaml`.

With a version-parent root and `preferred_version: latest`, the newest version
folder is used, so installing a new version needs no config change. Pointing
`root` at an exact version directory pins that version; tools should not
install newer versions into a pinned path.

Every dataset version must ship a `schema.yaml` describing its tables, row
grain, and fields. Agents inspect it before choosing a loading path (see
`AGENTS.md`, "Dataset Defaults").

## Downloading data

If the domain pack provides a download script, it is listed in the
"Prerequisites" section of `skills/domain-load/SKILL.md`, together with its
default destination and whether downloads need user authorization. A download
script may write `data_locations.local.yaml` for its default destination, but
must not overwrite manually configured roots; it should report missing or
invalid schemas instead.

<!-- TODO(domain): if your pack ships a downloader, document its default
destination, sizes, and opt-in datasets here or in a pack-specific doc. -->

## Overrides

Use a project-level override only when a project has a special data location:

```text
<project_root>/<project_slug>/data_locations.local.yaml
```

Set `AGENT_DATA_LOCATIONS` to an explicit config path when running scripts from
another directory or when a project override should be forced.

Resolution order: `AGENT_DATA_LOCATIONS`, then the project-level file, then the
repo-root `data_locations.local.yaml`.

## Runtime rule

Agents and scripts resolve datasets through the config above instead of
assuming a fixed path inside the repo.

<!-- TODO(template): the resolver is not yet ported from the IBL repo
(`data_locations.py`). Once it is, show its usage here, e.g.:

```python
from <package>.data_locations import resolve_dataset_dir

dataset_dir = resolve_dataset_dir("<dataset_a>")
```
-->

If no data location is configured for a needed dataset, agents may offer to run
the pack's downloader (outside data-offline mode) or ask the user for the path.
They should not silently fall back to slower remote or per-replicate loaders
when a sufficient local dataset is missing. If a user has manually configured
dataset roots, agents and scripts should not overwrite them.

## Provenance and access

Record the dataset name, version, and data scope used in every analysis; reports
list them in `data_version` (see `skills/report/SKILL.md`). Never put local paths
in reports.

If an analysis requires private or access-controlled data, the agent should say
so explicitly before attempting access (see `skills/domain-access/SKILL.md`).
