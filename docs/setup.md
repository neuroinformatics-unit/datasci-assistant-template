# Setup

You need [uv](https://docs.astral.sh/uv/), git, and a coding agent such as
Claude Code.

## Create your repo

With Claude Code:

```bash
uvx copier copy --trust <template-url> my-lab-analysis \
  && cd my-lab-analysis && claude "set up this repo"
```
With another agent, replace `claude` with your agent's starting
command; if it does not take a first message on the command line, start the agent
and type `install`. Don't run `claude install`: that is Claude Code's own
command to reinstall itself.

Answer the copier questions. The agent then will:

1. set up the Python environment and pre-commit checks (copier has already
   made the folder a git repository with an initial commit);
2. create `data_locations.local.yaml` and open it for you to fill in where your
   data are, then check the paths;
3. look at a small slice of each dataset and draft notes about it, asking you
   about terms and quality-control (QC) rules;
4. if you give it example analyses (copied into `examples/`, local paths, or
   GitHub links), it will distill your coding style from them.

It asks before writing any file, and shows you its notes on your data and
style for approval.

Setup is finished once the checks listed under
[Prerequisite checks](../skills/install/SKILL.md#prerequisite-checks) pass.
At the end, the agent lists any notes it could not fill in; you can add
them later, and they do not block analysis.

## Data locations

Datasets do not live in this repository. `data_locations.local.yaml` at the repo
root says where they are on this machine. The YAML file is gitignored, so
that each machine can run the same code but use potentially different paths. The agent creates and opens the YAML file for you during setup, but you can also create it yourself from a copy of the provided example:

```bash
cp data_locations.example.yaml data_locations.local.yaml
```

The format of the YAML file is as follows:
```yaml
datasets:
  <dataset_name>: /path/to/<dataset_name>

# Optional: where pipeline outputs go. Default: processed/ inside each project.
# processed: /path/to/scratch/processed

# Optional: local checkout of the code that generated a dataset, keyed by
# dataset name. A GitHub link goes in skills/domain/SKILL.md instead.
# code:
#   <dataset_name>: /path/to/generating/repo

# Optional: local example analyses (files or folders) to distil the house style
# from, instead of copying them into examples/. GitHub links go in
# skills/domain/references/house_style.md (Sources) instead.
# examples:
#   - /path/to/an/analysis.py
```

- Dataset names are up to you.
- The agent writes notes about each dataset in `skills/domain/SKILL.md`, which
  is committed, so they are shared across machines.
- Notes that only apply to this machine can go in a YAML comment.
- Optionally, point the agent at the code that generated a dataset (a local
  checkout under `code:`, or a GitHub link it records in the domain skill), so
  it can answer questions about the data from the code instead of asking you.
- You can optionally set a `processed` folder to be outside the repo. This may be convenient for example if pipeline outputs are too large for the repo folder.

## Updating from the template

To get any updates to the skills and programmatic checks, make sure everything is committed and then run from the repo root:

```bash
uvx copier update --trust
```

Files you adapted (your domain notes, house style) are kept; ask the agent to
help resolve any conflicts.
