---
name: domain-analyze
# TODO(domain): rename to `<domain>-analyze` and rewrite the description.
description: Use this skill for quantitative <DOMAIN> analysis and scientific questions requiring metric semantics, QC, or statistical-unit guidance.
---

# <DOMAIN> Analyze

## Use this skill when
- The user asks a scientific question requiring quantitative analysis.
- You need metric semantics, operator selection, QC, or statistical-unit guidance.

## Required first step
For empirical analysis projects, apply the `AGENTS.md` scientific workflow. Before running metric validation or downstream analysis, define and validate the metric as described below. For conceptual answers, consult the applicable references without starting an analysis project.

## References
- `references/interactive_scientific_analysis.md`: default lifecycle: propose metrics, validate them with diagnostics, pause for feedback, then scale up.
- `references/reproducibility_qc.md`: QC, statistical hygiene, and which metrics are robust vs fragile.
- `references/metric_semantics.md`: how to turn vague terms into direct, operationalized, or proxy metrics.
- `references/scientific_caveats/README.md`: caveat index for metric proposals and adversarial checks.
<!-- TODO(domain): add references, e.g. operator routing, analysis patterns, specialised recipes. -->

## Default analysis policy
1. Define the scientific quantity, metric, row grain, event/window, QC scope, denominators, and independent statistical unit.
2. Classify each metric as direct, operationalized, or proxy.
3. Do not map natural-language terms directly onto convenient stored columns.
4. Use stored derived features only within their documented definition (see `../domain-load/SKILL.md`).
5. Validate custom, ambiguous, or proxy metrics with source-to-metric diagnostic plots before downstream analysis unless explicitly skipped.
6. Consult applicable caveats and choose at least one adversarial metric check when validating a metric.
7. Use the domain's standard analysis library when it matches the metric semantics; otherwise use question-specific NumPy/Pandas/SciPy code and state why.
8. Use deterministic seeds for stochastic analysis.
<!-- TODO(domain): add domain rules, e.g. "normalize labels to one declared ontology before grouping". -->

## Stored derived feature rule
When using a stored derived feature:
- load and report its window, statistic, sign convention, and denominator when available;
- state what statistic it measures (peak, baseline, onset, mean, modulation, ...);
- restrict to the analyzable subset when the question implies a response property rather than all items;
- do not overinterpret the feature beyond its documented definition.

## Domain terms that need explication
<!-- TODO(domain): list vague terms users commonly ask about and the candidate
metrics for each. This is where domain expertise matters most. -->

| Term | Candidate metrics | Common pitfall |
|---|---|---|
| `<e.g. "timescale">` | `<metric A>`, `<metric B>` | `<what it confounds>` |
