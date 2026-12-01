# Day-to-day workflow

Ask the agent a scientific question about your data. For an analysis, it will:

1. **Clarify** the question and vague terms, and write them to `question.md`.
2. **Plan** the steps in `TODO.md` and ask for your feedback.
3. **Propose metrics**, then validate them on one replicate and a small pilot,
   showing you diagnostic plots.
4. **Scale up** after you approve, with a runtime estimate for large runs.
5. **Make figures** from the saved outputs.

It pauses for your approval after the plan, after the validation plots, and
before large runs. Tell it if you want to be consulted more or less often.

## Project folder

Each analysis gets its own folder:

```
projects/<project-slug>/
├── question.md        # the question and definitions
├── TODO.md            # steps done and planned
├── pipeline/          # 000_load.py, 001_detect_events.py, ...
├── processed/         # one folder per pipeline step (gitignored)
└── figures/           # fig1_name.py -> fig1_name.pdf, .png
```

Pipeline steps write everything they produce, including diagnostic plots, to their own
folder in `processed/`. Figure scripts read only from `processed/`. Outputs are
not committed: rerun the scripts to regenerate them.

## Version control

- Each analysis has its own branch, `analysis/<project-slug>`.
- After each step in `TODO.md`, the agent proposes a commit; it commits only
  when you approve.
- It may suggest a tag at results worth finding again, such as the version
  behind figures sent to collaborators or shown in a talk or paper.
- It never pushes without asking.
