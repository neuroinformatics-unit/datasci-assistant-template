# Metric Semantics

<!-- Generic method; keep it. Add one worked example from your domain at the end. -->

Natural-language questions use terms ("activity", "timescale", "engagement") that do not map one-to-one onto data columns. Before computing anything, resolve each term.

## Metric classes
- **Direct**: the data field is the quantity (e.g. a recorded event time).
- **Operationalized**: a defined computation from direct fields (e.g. mean rate in a window).
- **Proxy**: a measurable quantity assumed to track an unmeasured one. State the assumption and how it could fail.

## Checklist for each metric
- Row grain: what one row/value represents.
- Anchor and window: aligned to which event, over what interval.
- Statistic: mean, median, peak, slope, fitted parameter, ...
- Denominator and inclusion criteria.
- Independent statistical unit (must match the split unit in `../../domain-load/SKILL.md`).
- Stored vs recomputed: if a stored feature exists, does its definition match the question?

## Worked example
<!-- TODO(domain): one question → term → metric class → checklist → chosen metric. -->
