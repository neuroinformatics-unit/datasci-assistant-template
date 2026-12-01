## Purpose
Canonical lifecycle for interactive scientific analysis.

Use this for scientific analysis by default. The goal is to prevent the agent from guessing a convenient metric when a scientist expects careful discussion, and to make metric-validation diagnostics the normal first analysis step unless the user explicitly says not to bother.

## Core rule
Do not silently choose arbitrary metrics. First make the scientific quantity, candidate operational definitions, metric-validation diagnostics, and statistical unit explicit. Validate the metric itself before using it for downstream analysis, unless the user explicitly requests a quick draft or says to skip validation.

Metric validation means showing that the metric measures the intended quantity from the raw or closest reconstructable source signal. Coverage tables, downstream correlations, condition splits, decoding scores, or group differences are not sufficient metric validation by themselves.

Metric validation is a user-facing gate, not only a section inside the final script or report. For custom, ambiguous, proxy, stored-derived, event-aligned, trial-aligned, or state metrics, produce the graphical validation diagnostics first, present them to the user, and wait for feedback before writing or running the main downstream analysis. Continue without waiting only when the user explicitly requests a quick draft, explicitly says to skip validation, or explicitly delegates continuation after seeing the diagnostic plan or metric risk note.

## Stepwise consent for open-ended analyses
Read-only repository inspection and planning are autonomous. A reply approving a clearly proposed next action authorizes that action; do not request the same approval again. If the proposed action was ambiguous, clarify before execution. Do not infer authorization for downloads, metric acceptance, scale-up, confirmation, or publication from a generic "proceed" unless that specific action was clearly proposed. Preserve the metric-validation and large-run approval points in `../SKILL.md`, and the split and confirmatory gates of `skills/exploration-confirmation/SKILL.md` when that mode is used.

## Artifact routing
Follow the project-directory contract in `AGENTS.md`, including its configured `project_root`. Save validation scripts, diagnostics, and metric risk notes in the project directory. Proposed durable guidance changes follow `skills/skill-maintenance/SKILL.md`; analysis feedback alone does not authorize editing repo guidance.

## Lifecycle
1. **Clarify the scientific intent.** Identify the scientific motivation, hypothesis or comparison, desired scale, data scope, and expected output. Ask targeted questions when these choices would materially change the answer.
2. **Propose metrics before coding.** List plausible operational definitions. For each one, state event anchors/windows, what one row represents, QC/population scope, denominators, available data source, and whether it is direct, operationalized, or a proxy.
3. **Recommend a default, not a guess.** If one metric is clearly best, say why. If alternatives are scientifically different, ask the user to choose before full analysis.
4. **Validate metrics first.** Before downstream analysis, inspect a few example replicates/units/trials and make graphical diagnostics showing the source signal, event anchor/window, derived metric value, and failure modes.
5. **Present diagnostics and pause.** Show the rendered validation figures, metric values, coverage/failure modes, and a free-text metric risk note to the user. Ask whether to proceed, revise, or stop before implementing or running the main analysis.
6. **Validate answerability.** Use metric diagnostics, the metric risk note, and user feedback to decide whether the scientific question can be answered with the proposed metric(s), or whether the question, metric, data scope, or assumptions need refinement before continuing.
7. **Refine from diagnostics.** Use pilot plots to revise windows, thresholds, exclusions, or metric definitions. Do not treat the first operationalization as final if diagnostics reveal mismatch or artifacts.
8. **Scale after validation.** Apply the agreed metric and QC rules consistently. If the metric changes after seeing pilot results, state the change and why.
9. **Report across scales.** Present evidence from the smallest relevant unit, then an intermediate level (e.g. session, group, subject), then the aggregate result.

## Staged runtime rule
Early metric-validation code must run quickly enough to support interactive scientific judgment. Do not start validation by fanning out over the full dataset when a small slice can test the metric mapping.

Default staged execution:
- **single example:** first run one replicate, unit, or short trial slice that can render source-signal diagnostics quickly;
- **small pilot:** then run a few representative replicates to test variability, failure modes, and code robustness;
- **scale-up:** only after the metric, diagnostics, and runtime look acceptable, run the full dataset.

Validation scripts should make this staging explicit with constants such as `MAX_REPLICATES`, `MAX_EXAMPLES`, or `PILOT_IDS`, or by writing reusable intermediate metric tables. If a validation step is expected to take more than a short interactive wait, state the expected scope/cost before running it and prefer a smaller pilot first.

## Clarification triggers
Ask the user or produce a narrow metric proposal when the answer depends on:
- ambiguous scientific terms such as response, latency, modulation, selectivity, engagement, strongest group, good unit, or reliability (see the domain-terms table in `../../domain/SKILL.md`);
- event anchor/window choices;
- what one output row represents (e.g. trial, unit, session, subject, group);
- QC thresholds or inclusion/exclusion scope;
- whether a stored derived feature is acceptable or recomputation is needed;
- the statistical unit of independent variability;
- live data access, long-running computation, or large fan-out downloads.

## Metric proposal checklist
For each proposed metric, state:
- scientific quantity being approximated;
- direct / operationalized / proxy classification (see `metric_semantics.md`);
- event anchor, baseline window, response/search window, and sign convention when applicable;
- what one row represents in the input and in the output;
- QC filters, denominators, and missing-modality handling;
- whether it uses shipped aggregates, per-replicate files, raw signals, or recomputation;
- applicable scientific caveats from `../../domain/references/caveats/` and why they matter here;
- independent unit for statistical inference and what would be pseudoreplication.

## Metric-validation diagnostic expectations
For scientific analyses, metric-validation figures should show enough raw or reconstructed structure that a scientist can judge whether the metric is valid before it is used in downstream analysis. This is required by default for custom, ambiguous, proxy, stored-derived, event-aligned, trial-aligned, state, or response metrics. Skip only when the user explicitly asks not to bother, or when producing a clearly labeled quick draft.

Prefer:
- example aligned traces or rasters with baseline/response windows marked;
- per-example metric values linked to the underlying traces;
- distributions that reveal censoring, edge effects, missing values, and pathological cases;
- side-by-side typical and problematic examples when available;
- quality flags, confidence scores, event counts, denominators, and missing-modality coverage when available;
- obvious confound checks, such as a co-varying nuisance signal that could drive the metric.

Metric validation should include at least one adversarial check chosen to reveal how the metric could mislead scientifically. Choose this check from the active scientific caveats and the current data shape rather than from a fixed recipe. Examples include drift with time-in-session, contamination by a nuisance variable, edge censoring for latency metrics, or label leakage for decoding.

Metric validation should end with a short free-text metric risk note:
- what the diagnostics support;
- what they do not rule out;
- plausible scientific and technical interpretations of unexpected structure;
- what would most change the interpretation;
- whether downstream scale-up should proceed, pause, or be revised.

Do not count downstream outcome plots as metric validation by themselves. Outcome curves split by a proxy, proxy/outcome scatter plots, decoding performance, and group differences can follow validation, but they do not demonstrate that the metric itself measures the intended quantity.

Do not treat a final combined analysis figure as satisfying this gate if the user has not already seen and accepted the metric-validation diagnostics. The first executed artifact should be a pilot/validation artifact unless the user explicitly chose a quick draft or skip-validation path.

## Quick-draft exception
If the user explicitly asks for a quick script, draft implementation, non-executed scaffold, or says to skip validation, proceed without waiting for approval, but keep assumptions visible in constants, Methods, Caveats, and TODOs. Never present a quick-draft or unvalidated metric as a validated scientific choice.

## Statistical unit rule
Before statistical tests or population-level claims, state the independent unit of variability. Trials nested in a session, units nested in a session or subject, and groups summarized from the same sessions are not automatically independent population samples. Check the domain skill's QC rules (`../../domain/SKILL.md`) for what counts as an independent unit in this data; otherwise agree it with the user.
