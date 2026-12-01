"""Claude Code PostToolUse hook: check a Python file the agent just edited.

Adapter for scripts/check_python.py. Reads the hook payload (JSON) from
stdin; on problems, prints them to stderr and exits 2, which feeds them back
to the agent.
"""

import json
import os
import sys

sys.path.insert(0, os.environ["CLAUDE_PROJECT_DIR"])
from scripts.check_python import check  # noqa: E402

path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
if path.endswith(".py") and (output := check([path])):
    print(f"Fix these issues in {path}:\n{output}", file=sys.stderr)
    sys.exit(2)
