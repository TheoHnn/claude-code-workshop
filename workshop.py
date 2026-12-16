"""Workshop CLI entry point.

Usage (from the repo root):
    uv run workshop.py doctor
    uv run workshop.py start --track de --level beginner
    uv run workshop.py status | check | skip --step 3 | reset

Run ``uv run workshop.py --help`` for details.
"""

import sys

from workshop_cli.cli import main

if __name__ == "__main__":
    sys.exit(main())
