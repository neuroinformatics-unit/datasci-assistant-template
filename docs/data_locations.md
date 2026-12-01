# Data Locations

Data do not live in this repository. Tell the agent where your data are on
this machine by creating `data_locations.local.yaml` at the repo root. It is
gitignored, so each person keeps their own.

```bash
cp data_locations.example.yaml data_locations.local.yaml
```

Then edit it:

```yaml
datasets:
  <dataset_name>: /path/to/<dataset_name>

# Optional: where pipeline outputs go. Default: processed/ inside each project.
# processed: /path/to/scratch/processed
```

- Dataset names are up to you.
- This is the only file you need to edit.
  - The agent reads this file to see which datasets
  exist.
  - The agent will write notes about each of the datasets in the "Dataset inventory" of `skills/domain-load/SKILL.md`, which is committed so
  they are shared across machines.
  - The YAML file is not committed since it includes local paths. Therefore notes about datasets that only apply to this machine can go in a YAML comment.
- Optionally you can set `processed`, which by default is set under the project folder.
