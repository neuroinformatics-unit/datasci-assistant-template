# Script templates

Starting points for the two kinds of script in `AGENTS.md` (Project directory). Keep the docstring's `Inputs:` and `Outputs:` lists accurate; they are how a reader traces where each file comes from.

## Pipeline step: `projects/<slug>/pipeline/NNN_name.py`

```python
# %%
"""<One line: what this step computes.>

Inputs:
    datasets.<dataset_name> (data_locations.local.yaml)
    processed/<NNN_previous_step>/<file>
Outputs:
    processed/NNN_name/<file>
    processed/NNN_name/qc_<what>.png
"""

from pathlib import Path

import yaml

PROJECT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_DIR.parents[1]
config = yaml.safe_load((REPO_ROOT / "data_locations.local.yaml").read_text())
DATA_DIR = Path(config["datasets"]["<dataset_name>"])
if "processed" in config:
    PROCESSED = Path(config["processed"]) / PROJECT_DIR.name
else:
    PROCESSED = PROJECT_DIR / "processed"
OUT_DIR = PROCESSED / Path(__file__).stem
OUT_DIR.mkdir(parents=True, exist_ok=True)

# %% Load
# %% Compute
# %% QC plots
# %% Save
```

## Figure: `projects/<slug>/figures/figN_name.py`

```python
# %%
"""<One line: what the figure shows.>

Inputs:
    processed/<NNN_step>/<file>
Outputs:
    figures/figN_name.pdf
    figures/figN_name.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import yaml

PROJECT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_DIR.parents[1]
config = yaml.safe_load((REPO_ROOT / "data_locations.local.yaml").read_text())
if "processed" in config:
    PROCESSED = Path(config["processed"]) / PROJECT_DIR.name
else:
    PROCESSED = PROJECT_DIR / "processed"
plt.style.use(REPO_ROOT / "figures.mplstyle")

# %% Load
# %% Plot
fig, ax = plt.subplots(figsize=(3.5, 2.5))
# %% Save
for suffix in (".pdf", ".png"):
    fig.savefig(Path(__file__).with_suffix(suffix))
```
