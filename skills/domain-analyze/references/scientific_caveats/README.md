# Scientific Caveats

This directory stores reusable scientific background that should inform metric proposals, validation diagnostics, and metric risk notes. These files are descriptive, not fixed instructions: use them to recognize possible biological and technical interpretations, then design diagnostics appropriate to the current question and data.

New cards follow `_TEMPLATE.md`.

## Caveat Index

<!-- TODO(domain): one row per card. Aim for 2-5 cards to start. -->

| Caveat | Keep In Mind When | Core Risk |
| --- | --- | --- |
| [Example caveat](./_TEMPLATE.md) | `<analysis types where it applies>` | `<how it produces a misleading effect>` |

## How To Use

- Mention applicable caveats in the metric proposal or validation report.
- Use caveats to choose adversarial metric checks.
- If diagnostics reveal unexpected structure, write a free-text metric risk note rather than forcing a pass/fail label.
- Keep validation artifacts in the project's `exploratory-analyses/` directory, following `AGENTS.md`; keep only approved, durable caveat summaries here.
