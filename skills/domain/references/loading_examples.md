# Loading examples

## Resolving dataset paths

Scripts read `data_locations.local.yaml` at the repo root directly:

```python
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]  # projects/<slug>/pipeline/
config = yaml.safe_load((REPO_ROOT / "data_locations.local.yaml").read_text())
data_dir = Path(config["datasets"]["<dataset_name>"])
```

## Per-dataset examples

<!-- TODO(domain): minimal working code for each dataset surface in the SKILL.md inventory: load a narrow slice (few columns, one replicate). Keep it short and task-shaped. -->
