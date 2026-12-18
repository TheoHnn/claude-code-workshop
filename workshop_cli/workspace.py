"""Create, update and reset participant workspaces.

A workspace is a copy of a level's starter, living outside the repo
(``~/claude-workshop/<track>-<level>/``) with its own git repository, so that
Claude Code only sees the project and never the solutions.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import stat
import subprocess
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path

from .config import Paths, Track, WorkshopError

TOOL_COMMIT_PREFIX = "chore(workshop):"
_GIT_IDENTITY = [
    "-c",
    "user.name=Claude Code Workshop",
    "-c",
    "user.email=workshop@localhost.invalid",
]
_COPY_IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", ".venv", "target")
_STEP_DIR_PATTERN = re.compile(r"^step-(\d+)$")
# Starters store dotfiles under template names so they are versioned in the workshop
# repo (a real `.gitignore` would hide the starter's own `.env` from it).
TEMPLATE_RENAMES = {"_gitignore": ".gitignore", "_env": ".env"}


def _rename_templates(root: Path) -> None:
    """Rename template dotfiles (``_gitignore`` → ``.gitignore``...) everywhere under root."""
    for template_name, real_name in TEMPLATE_RENAMES.items():
        for template in root.rglob(template_name):
            template.replace(template.with_name(real_name))


@dataclass
class WorkshopState:
    """Active workspace, persisted in ``.workshop_state.json``.

    Attributes:
        track_id: Track folder name.
        level: Level name.
        workspace: Absolute workspace path.
        started_at: ISO timestamp of the last start/reset.
        solution_step: Highest step whose solution was applied (0 = none).
    """

    track_id: str
    level: str
    workspace: str
    started_at: str
    solution_step: int = 0

    @property
    def workspace_path(self) -> Path:
        """Workspace as a Path."""
        return Path(self.workspace)


def load_state(paths: Paths) -> WorkshopState | None:
    """Return the active workspace state, or None if there is none."""
    if not paths.state_file.is_file():
        return None
    try:
        return WorkshopState(**json.loads(paths.state_file.read_text(encoding="utf-8")))
    except (ValueError, TypeError):
        return None


def save_state(paths: Paths, state: WorkshopState) -> None:
    """Persist the active workspace state."""
    paths.state_file.write_text(json.dumps(asdict(state), indent=2), encoding="utf-8")


def require_state(paths: Paths) -> WorkshopState:
    """Return the active state or raise a helpful error."""
    state = load_state(paths)
    if state is None:
        raise WorkshopError(
            "No active workspace. Start one with: uv run workshop.py start --track de --level beginner"
        )
    if not state.workspace_path.is_dir():
        raise WorkshopError(
            f"Workspace not found: {state.workspace_path}. Run `uv run workshop.py reset` to recreate it."
        )
    return state


def run_git(args: list[str], cwd: Path) -> str:
    """Run a git command and return its stdout.

    Raises:
        WorkshopError: If git is missing or the command fails.
    """
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError as error:
        raise WorkshopError("git is not installed or not on PATH.") from error
    if result.returncode != 0:
        raise WorkshopError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def commit_all(cwd: Path, message: str) -> None:
    """Stage everything and commit with the workshop identity."""
    run_git(["add", "-A"], cwd)
    run_git([*_GIT_IDENTITY, "commit", "-q", "--allow-empty", "-m", message], cwd)


def is_clean(cwd: Path) -> bool:
    """Whether the git working tree has no uncommitted change."""
    return run_git(["status", "--porcelain"], cwd).strip() == ""


def _force_remove(function, path, _exception) -> None:
    """rmtree error handler: clear the read-only flag (git objects on Windows) and retry."""
    os.chmod(path, stat.S_IWRITE)
    function(path)


def remove_tree(path: Path) -> None:
    """Delete a folder, including read-only files."""
    shutil.rmtree(path, onexc=_force_remove)


def workspace_path(paths: Paths, track: Track, level: str) -> Path:
    """Workspace location for a track and level."""
    return paths.workspace_home / f"{track.id}-{level}"


def start_workspace(paths: Paths, track: Track, level: str, force: bool = False) -> WorkshopState:
    """Copy a level's starter into a fresh workspace with its own git repo.

    Args:
        paths: Workshop paths.
        track: Track to start.
        level: Level to start.
        force: Delete an existing workspace instead of failing.

    Returns:
        The new active state.

    Raises:
        WorkshopError: If the level is not available or the workspace exists.
    """
    starter = track.starter_dir(level)
    if not starter.is_dir():
        raise WorkshopError(f"Level '{level}' of track '{track.id}' is not available yet.")

    target = workspace_path(paths, track, level)
    if target.exists():
        if not force:
            raise WorkshopError(
                f"Workspace already exists: {target}\n"
                "  Continue working in it, or start over with `uv run workshop.py reset`."
            )
        remove_tree(target)

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(starter, target, ignore=_COPY_IGNORE)
    _rename_templates(target)
    run_git(["init", "-q", "-b", "main"], target)
    commit_all(target, f"{TOOL_COMMIT_PREFIX} start {track.id} {level}")

    state = WorkshopState(
        track_id=track.id,
        level=level,
        workspace=str(target),
        started_at=datetime.now(UTC).isoformat(timespec="seconds"),
    )
    save_state(paths, state)
    return state


def list_solution_steps(track: Track, level: str) -> list[tuple[int, Path]]:
    """List available solutions as ``(step_number, folder)``, sorted by step."""
    solutions_dir = track.solutions_dir(level)
    if not solutions_dir.is_dir():
        return []
    steps = []
    for folder in solutions_dir.iterdir():
        match = _STEP_DIR_PATTERN.match(folder.name)
        if folder.is_dir() and match:
            steps.append((int(match.group(1)), folder))
    return sorted(steps)


def list_step_files(track: Track, level: str) -> list[Path]:
    """List built step instruction files of a level, sorted."""
    steps_dir = track.steps_dir(level)
    if not steps_dir.is_dir():
        return []
    return sorted(path for path in steps_dir.glob("*.md") if path.is_file())


def apply_solution(
    paths: Paths, state: WorkshopState, track: Track, up_to_step: int, force: bool = False
) -> list[int]:
    """Overlay the solution files of steps 1..N onto the workspace and commit.

    Each ``solutions/<level>/step-NN/files/`` folder is copied over the
    workspace in step order, so a participant can catch up at any step.

    Args:
        paths: Workshop paths.
        state: Active state.
        track: Active track.
        up_to_step: Last step to apply.
        force: Overwrite even if the workspace has uncommitted changes.

    Returns:
        Step numbers applied.

    Raises:
        WorkshopError: If there are uncommitted changes or no solution.
    """
    workspace = state.workspace_path
    if not force and not is_clean(workspace):
        raise WorkshopError(
            "You have uncommitted changes. Commit them first (your work stays in git history), "
            "or use --force to overwrite them."
        )
    steps = [(number, folder) for number, folder in list_solution_steps(track, state.level)
             if number <= up_to_step]
    if not steps:
        raise WorkshopError(f"No solution available up to step {up_to_step}.")

    for _number, folder in steps:
        files_dir = folder / "files"
        if files_dir.is_dir():
            shutil.copytree(files_dir, workspace, dirs_exist_ok=True, ignore=_COPY_IGNORE)
            _rename_templates(workspace)
    commit_all(workspace, f"{TOOL_COMMIT_PREFIX} apply solution up to step {up_to_step}")

    state.solution_step = max(state.solution_step, up_to_step)
    save_state(paths, state)
    return [number for number, _folder in steps]


def _uv_sync(uv_executable: str, workspace: Path, system_certs: bool) -> subprocess.CompletedProcess:
    """Run ``uv sync`` in the workspace, outside any activated virtualenv."""
    command = [uv_executable, "sync"] + (["--system-certs"] if system_certs else [])
    environment = {key: value for key, value in os.environ.items() if key != "VIRTUAL_ENV"}
    return subprocess.run(
        command,
        cwd=workspace,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=environment,
    )


def install_dependencies(workspace: Path, system_certs: bool = False) -> tuple[bool, str]:
    """Run ``uv sync`` in the workspace if it has a ``pyproject.toml``.

    On a certificate error (corporate proxy intercepting TLS), retries once
    with ``--system-certs`` so participants do not have to know the flag.

    Args:
        workspace: Workspace folder.
        system_certs: Use ``--system-certs`` from the first attempt.

    Returns:
        ``(success, message)``.
    """
    if not (workspace / "pyproject.toml").is_file():
        return True, "No pyproject.toml: nothing to install."
    uv_executable = shutil.which("uv")
    if uv_executable is None:
        return False, "uv not found. Run `uv run workshop.py doctor` for install instructions."

    result = _uv_sync(uv_executable, workspace, system_certs)
    if result.returncode != 0 and not system_certs and "certificate" in result.stderr.lower():
        result = _uv_sync(uv_executable, workspace, system_certs=True)
        if result.returncode == 0:
            return True, "Dependencies installed (with system certificates: corporate proxy detected)."
    if result.returncode == 0:
        return True, "Dependencies installed."
    return False, result.stderr.strip()[-1500:]
