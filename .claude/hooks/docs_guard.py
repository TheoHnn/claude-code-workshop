#!/usr/bin/env python3
"""Documentation guard hook for Claude Code.

Two modes, wired in .claude/settings.json:

* ``record`` (PostToolUse on Write|Edit|NotebookEdit): remembers which
  codebase files Claude modified. Editing anything under ``docs/`` marks the
  documentation as up to date.
* ``check`` (Stop): if the codebase changed and ``docs/`` was not updated
  afterwards, makes Claude update ``docs/`` with the ``project-docs`` skill
  before finishing. Fires once per batch of changes and never loops
  (``stop_hook_active`` guard).

Every file outside ``docs/`` counts as the codebase, except local/generated
artifacts (see ``IGNORED_PREFIXES`` / ``IGNORED_SUFFIXES``). Edits made
through Bash are not tracked.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

IGNORED_PREFIXES = (
    ".claude/state/",
    ".claude/settings.local.json",
    ".idea/",
    ".vscode/",
    ".git/",
    ".venv/",
    "target/",
    "logs/",
)
IGNORED_SUFFIXES = (".duckdb", ".log", ".pyc")


def get_project_dir(payload: dict) -> Path:
    """Return the project root directory.

    Args:
        payload: Hook JSON payload received on stdin.

    Returns:
        Absolute path of the project root.
    """
    root = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()
    return Path(root).resolve()


def get_state_file(project_dir: Path, session_id: str) -> Path:
    """Return the per-session state file path.

    Args:
        project_dir: Project root directory.
        session_id: Claude Code session identifier.

    Returns:
        Path of the JSON state file for this session.
    """
    state_dir = project_dir / ".claude" / "state"
    state_dir.mkdir(parents=True, exist_ok=True)
    return state_dir / f"docs_guard_{session_id}.json"


def load_state(state_file: Path) -> dict:
    """Load the session state, or an empty state if missing or corrupt."""
    try:
        return json.loads(state_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"pending_files": []}


def to_relative_path(file_path: str, project_dir: Path) -> str | None:
    """Convert a tool file path to a POSIX path relative to the project.

    Returns:
        The relative path, or None if the file is outside the project.
    """
    try:
        relative = Path(file_path).resolve().relative_to(project_dir)
    except ValueError:
        return None
    return relative.as_posix()


def record(payload: dict, project_dir: Path, state_file: Path) -> None:
    """Record a file modification made by Write/Edit/NotebookEdit."""
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not file_path:
        return
    relative = to_relative_path(file_path, project_dir)
    if relative is None:
        return

    state = load_state(state_file)
    if relative.startswith("docs/"):
        state["pending_files"] = []
    elif not relative.startswith(IGNORED_PREFIXES) and not relative.endswith(IGNORED_SUFFIXES):
        if relative not in state["pending_files"]:
            state["pending_files"].append(relative)
    else:
        return
    state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")


def check(payload: dict, state_file: Path) -> None:
    """Make Claude update docs/ once if the codebase changed without it."""
    if payload.get("stop_hook_active"):
        return
    state = load_state(state_file)
    pending = state.get("pending_files", [])
    if not pending:
        return

    state["pending_files"] = []
    state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")

    file_list = ", ".join(pending[:15]) + (" ..." if len(pending) > 15 else "")
    reason = (
        f"The codebase changed but docs/ was not updated: {file_list}. "
        "Update docs/ now with the project-docs skill (mode 'init' if docs/ does not exist, "
        "otherwise 'log'): what changed, why, the choices made and how it was verified."
    )
    print(json.dumps({"decision": "block", "reason": reason}))


def main() -> None:
    """Entry point: ``docs_guard.py record|check`` with the hook payload on stdin."""
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return
    project_dir = get_project_dir(payload)
    state_file = get_state_file(project_dir, payload.get("session_id", "default"))

    if mode == "record":
        record(payload, project_dir, state_file)
    elif mode == "check":
        check(payload, state_file)


if __name__ == "__main__":
    main()
