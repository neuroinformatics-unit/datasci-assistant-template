## Purpose
QC, statistical hygiene, and interpretation rules for scientific analyses.

## General implications for analysis
1. Standardized QC matters materially.
2. Broad summary features tend to be more robust than every specific subgroup test.
3. Full response-profile approaches can be more reliable than isolated single-number summaries.
4. A non-replicated effect in one subgroup may reflect instability of the test, not necessarily failure of the whole dataset.

## QC rules
- State the QC filter used at each level (e.g. unit, session, trial).
- Prefer the dataset's canonical release QC when available over improvised local thresholds.
- When comparing sites, labs, or groups, avoid overclaiming from a fragile single metric.
- When feasible, report unit/replicate counts alongside the main estimate.
- Apply the QC rules in `../../domain/SKILL.md`; it also lists which measurements are known to be robust or fragile.

## General statistical hygiene
- Align paired samples before computing any paired statistic.
- Drop or impute missing values explicitly; report excluded counts when they affect denominators.
- Check that each statistic's inputs meet minimal assumptions, such as numeric dtype, adequate sample size, and nonzero variance where relevant.
- Use deterministic seeds for stochastic steps.
- Record sample size, excluded counts, seed, and any fallback behavior alongside the results.

## Stored-versus-recomputed consequences
- QC labels and some quality summaries may be stored in the dataset.
- Reproducibility judgments are not stored fields; they depend on explicit cross-site analysis design.
- Many response-modulation metrics require recomputation and are more sensitive to analysis choices than basic yield or rate metrics.

## Agent behavior
1. Prefer robust summaries when the user asks a broad exploratory question.
2. When using a fragile metric, state that it is more analysis-dependent.
3. Distinguish reproducible preprocessing/QC pipelines from reproducibility of every downstream scientific contrast.
4. Include sample sizes and exclusions alongside results whenever possible.
