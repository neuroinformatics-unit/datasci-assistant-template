# Setup

You need [uv](https://docs.astral.sh/uv/), git, and a coding agent such as
Claude Code.

## Create your repo

```bash
uvx copier copy <template-url> my-lab-analysis
```

Copier asks whether to include the Claude Code hooks (they make the agent
check every Python file it writes). Then open `my-lab-analysis` in your agent
and type `install`. The agent will:

1. set up the Python environment and git;
2. ask where your data are and write `data_locations.local.yaml`;
3. look at a small slice of each dataset and draft notes about it, asking you
   about terms and QC rules;
4. if you put example analyses in `examples/`, distil your lab's style from
   them.

It shows you each draft before saving it. Setup is done when its checks pass;
any `TODO(domain)` markers left are optional.

## Data locations

Data do not live in this repository. `data_locations.local.yaml` at the repo
root says where they are on this machine. It is gitignored, so each person
keeps their own. The agent writes it during setup, or you can copy and edit it
yourself:

```bash
cp data_locations.example.yaml data_locations.local.yaml
```

```yaml
datasets:
  <dataset_name>: /path/to/<dataset_name>

# Optional: where pipeline outputs go. Default: processed/ inside each project.
# processed: /path/to/scratch/processed
```

- Dataset names are up to you. This is the only file you need to edit by hand.
- The agent writes notes about each dataset in `skills/domain/SKILL.md`, which
  is committed, so they are shared across machines. Notes that only apply to
  this machine can go in a YAML comment.
- To pin a dataset version, point the path at that version's folder.
- Set `processed` if pipeline outputs are too large for the repo folder (e.g.
  a scratch disk).

## Updating from the template

To get improvements to the core skills and checks, run from the repo root with
everything committed:

```bash
uvx copier update
```

Files you adapted (your domain notes, house style) are kept; ask the agent to
help resolve any conflicts.
