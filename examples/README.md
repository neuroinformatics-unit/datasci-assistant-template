# Example analyses

Put a few of your own analyses here (scripts or notebooks) that show how you like
analyses done: libraries, naming, plot conventions, statistics.

During setup the agent distils them into
`skills/domain/references/house_style.md`, which it reads when writing code. It
opens the examples themselves only when the house style does not cover something.

Clear notebook outputs before committing; files over 500 kB are rejected by the
pre-commit checks. Ideally add them as percent-format (`# %%`) `.py` files.

Instead of copying, you can point the agent at examples elsewhere: local paths
under `examples:` in `data_locations.local.yaml`, or GitHub links pinned to a
commit, which the agent lists under Sources in the house style. Copied files are
the most robust: they are versioned with the repo and work offline.
