## Purpose
QC, statistical hygiene, and interpretation rules for scientific analyses.

## QC rules
- State the QC filter used at each level (e.g. unit, session, trial).
- Prefer QC labels or thresholds shipped with the dataset over improvised local ones.
- Apply the QC rules in `../../domain/SKILL.md`; it also lists which measurements are known to be robust or fragile.
- When comparing groups, avoid overclaiming from a single fragile metric; broad summaries and full response profiles tend to be more robust than isolated single-number summaries.
- A non-replicated effect in one subgroup may reflect instability of the test rather than absence of the effect.

## General statistical hygiene
- Align paired samples before computing any paired statistic.
- Drop or impute missing values explicitly; report excluded counts when they affect denominators.
- Check that each statistic's inputs meet minimal assumptions, such as numeric dtype, adequate sample size, and nonzero variance where relevant.
- Use deterministic seeds for stochastic steps.
- Record sample size, excluded counts, seed, and any fallback behavior alongside the results.

## Agent behavior
1. Prefer robust summaries when the user asks a broad exploratory question.
2. When using a fragile metric (e.g. many response-modulation metrics, which depend more on analysis choices than counts or rates), say that it is more analysis-dependent.
3. Include sample sizes and exclusions alongside results whenever possible.
