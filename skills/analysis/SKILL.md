---
name: analysis
description: Use this skill for any empirical data analysis in this repo - clarifying the question, loading data, defining and validating metrics, scaling up, and making figures.
---

# Analysis

Generic rules for every analysis. Dataset-specific knowledge (dataset notes, packages, domain terms, QC rules) lives in `skills/domain/SKILL.md`; read both.

## Workflow
1. **Clarify** the question, its vague terms, the data scope, and the expected output. Draft the project's `question.md` with a proposed refinement, the data scope, and a `Q:` comment for each choice that would materially change the answer, and open it for the user (see `AGENTS.md`, Communication style).
2. **Plan** the steps in `TODO.md`, including when to check in with the user. Show the plan and ask for feedback before executing.
3. **Load** the smallest sufficient data (see Loading data).
4. **Propose metrics before coding.** For each, state what it measures, its class (direct, operationalized, or proxy), and its parameters; recommend a default rather than guessing. See `references/metric_semantics.md`.
5. **Validate on a small scale.** Run on one replicate, then a small pilot. Show diagnostic plots, at least one adversarial check, and a short risk note, then pause for feedback before downstream analysis. See `references/metric_validation.md`.
6. **Scale up** only after validation. Estimate the runtime from the pilot and check with the user before large runs, offering speed-ups such as vectorization or parallelization.
7. **Make figures** from saved outputs, not by recomputing.

Metric parameters (windows, thresholds, bin sizes) should be chosen systematically, e.g. by comparing a grid of plausible values, and the choice explained to the user.

## Loading data
- Available datasets and their paths are the keys under `datasets:` in `data_locations.local.yaml`; path-resolution code in `references/script_template.md`, dataset-specific code in `skills/domain/references/loading_examples.md`. Never hard-code data paths.
- If a needed dataset has no path, ask the user for it and add it; do not overwrite paths the user set.
- Check the dataset's notes in `skills/domain/SKILL.md`, or inspect its files if there are none; confirm the needed fields exist and what one row represents.
- Load the smallest surface that answers the question: restrict columns, replicates, and time ranges.
- Prefer derived quantities listed in the domain skill over recomputing them, within their documented definition.
- Prefer local data over remote or per-replicate loaders; use those only when the needed fields are missing locally, and say why.
- Record the dataset name and data scope used. Never put local paths in shared outputs.

## Metrics and statistics
- Do not map natural-language terms directly onto convenient stored columns.
- When using a stored derived feature, state its window, statistic, sign convention, and denominator, and do not interpret it beyond its documented definition.
- Use the domain's standard library when it matches the metric; otherwise write question-specific NumPy/Pandas/SciPy code and say why.
- Consult the caveat cards in `skills/domain/references/caveats/` when proposing or validating a metric.
- Before any statistical test or population-level claim, state the independent unit (e.g. subject, session). Trials within a session, or units recorded together, are not independent samples.
- Use deterministic seeds for stochastic steps. Report sample sizes and exclusions. See `references/reproducibility_qc.md`.

## Quality gates
- Reject plans that bypass an adequate local dataset.
- Reject a table whose rows represent the wrong thing when a table with the right rows exists.
- Reject high-fanout per-replicate loops when a narrow local path is available.
- Fail fast on missing critical fields; warn explicitly about optional missing ones.

## References
- `references/metric_validation.md`: how to propose, validate, and scale up metrics, with approval points.
- `references/metric_semantics.md`: turning vague terms into direct, operationalized, or proxy metrics.
- `references/reproducibility_qc.md`: QC and statistical hygiene.
- `references/script_template.md`: pipeline and figure script templates.
