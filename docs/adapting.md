# Adapting to your data

During the Setup stage, the agent fills in most of the project-specific data for you (see `setup.md`). This page says where each kind of knowledge lives, so you know what to review or change later.

| What | Where | Who edits |
|---|---|---|
| Where datasets are on this machine | `data_locations.local.yaml` | The agent during setup or you |
| Dataset notes, derived quantities, preferred packages, terms, QC rules | `skills/domain/SKILL.md` | The agent, with your approval |
| Code to load each dataset | `skills/domain/references/loading_examples.md` | The agent, with your approval |
| Known pitfalls of specific metrics | `skills/domain/references/caveats/` | The agent, with your approval |
| Your desired coding conventions | `skills/domain/references/house_style.md`, distilled from `examples/` | The agent, with your approval |
| Figure style | `figures.mplstyle` | You, based on the provided example |
| Python packages | `pyproject.toml`, via `uv add` | The agent, with your approval |

Everything else in `skills/` (`analysis`, `install`, `exploration-confirmation`,
`scientific-coding-style`, `skill-maintenance`) and `AGENTS.md` comes from the
template and is updated with `copier update`. Avoid editing these: your changes
would conflict with updates.

If a rule there does not suit your data, tell the agent. It will propose an
entry under "Exceptions to template rules" in `skills/domain/SKILL.md`, naming
the rule it overrides, what to do instead, and why; once you approve it, the
entry takes precedence over the template rule. For example:

```markdown
- `skills/analysis/SKILL.md`, independent unit: treat each session, not each
  animal, as independent, because sessions use different cohorts.
```

For coding conventions, use `skills/domain/references/house_style.md`, which
already takes precedence over `scientific-coding-style`. If the rule seems
wrong for everyone, suggest the change to the template instead.

When the agent gets something wrong about your data, tell it. It will propose
a durable fix to the domain skill and apply it after you approve.

To see what is still unfilled: `git grep -n "TODO(domain)"`.
