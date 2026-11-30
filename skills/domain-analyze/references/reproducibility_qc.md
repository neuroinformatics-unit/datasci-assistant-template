## Purpose
QC, statistical hygiene, and interpretation rules for scientific analyses.

## Domain reproducibility evidence
<!-- TODO(domain): summarize what is known about the reproducibility of
measurements in this dataset (e.g. a multi-site replication study), with source
links and the date you verified them. Then fill in the robust / fragile lists
under "Interpretation warnings". Delete this section if nothing is known. -->
- Source: `<paper or report URL>`, verified `<YYYY-MM-DD>`.
- Summary: `<which measurements replicated across sites/labs/batches and which did not>`.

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
<!-- TODO(domain): name the canonical QC labels/thresholds, or point to `../../domain-load/SKILL.md` "Quality gates". -->

## General statistical hygiene
- Align paired samples before computing any paired statistic.
- Drop or impute missing values explicitly; report excluded counts when they affect denominators.
- Check that each statistic's inputs meet minimal assumptions, such as numeric dtype, adequate sample size, and nonzero variance where relevant.
- Use deterministic seeds for stochastic steps.
- Record sample size, excluded counts, seed, and any fallback behavior in the report or provenance.

## Stored-versus-recomputed consequences
- QC labels and some quality summaries may be stored in the dataset.
- Reproducibility judgments are not stored fields; they depend on explicit cross-site analysis design.
- Many response-modulation metrics require recomputation and are more sensitive to analysis choices than basic yield or rate metrics.

## Interpretation warnings
<!-- TODO(domain): replace the examples with measurements from your domain. -->
### Robust
- `<e.g. counts, mean rates, broad spectral power>`

### More fragile
- `<e.g. proportion of units modulated by a specific variable in a specific subgroup>`
- `<e.g. precise effect size for a single decision variable>`

## Agent behavior
1. Prefer robust summaries when the user asks a broad exploratory question.
2. When using a fragile metric, state that it is more analysis-dependent.
3. Distinguish reproducible preprocessing/QC pipelines from reproducibility of every downstream scientific contrast.
4. Include sample sizes and exclusions in reports whenever possible.
