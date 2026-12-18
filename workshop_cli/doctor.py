"""Environment checks run by ``workshop.py doctor`` before the session."""

from __future__ import annotations

import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

MIN_PYTHON = (3, 12)
NETWORK_PROBE_PACKAGE = "six\n"


@dataclass(frozen=True)
class DoctorResult:
    """Outcome of one environment check.

    Attributes:
        name: What was checked.
        ok: Whether it passed.
        detail: Version or error found.
        fix: What to do if it failed.
        required: False for recommendations that do not block the workshop.
    """

    name: str
    ok: bool
    detail: str = ""
    fix: str = ""
    required: bool = True


def _command_output(command: list[str]) -> str | None:
    """Return the first line of a command's output, or None if it cannot run."""
    executable = shutil.which(command[0])
    if executable is None:
        return None
    try:
        result = subprocess.run(
            [executable, *command[1:]],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    output = (result.stdout or result.stderr).strip()
    return output.splitlines()[0] if output else ""


def check_python() -> DoctorResult:
    """Python version is at least 3.12."""
    version = ".".join(str(part) for part in sys.version_info[:3])
    return DoctorResult(
        "Python >= 3.12",
        sys.version_info[:2] >= MIN_PYTHON,
        version,
        "Run the CLI with `uv run workshop.py ...` (uv installs Python 3.12 automatically).",
    )


def check_git() -> DoctorResult:
    """git is installed."""
    output = _command_output(["git", "--version"])
    fix = "Install git: https://git-scm.com/downloads"
    if sys.platform == "win32":
        fix = "Install Git for Windows (also needed by Claude Code): https://git-scm.com/downloads/win"
    return DoctorResult("git", output is not None, output or "not found", fix)


def check_git_identity() -> DoctorResult:
    """git user.name and user.email are set (needed to commit)."""
    name = _command_output(["git", "config", "--global", "user.name"])
    email = _command_output(["git", "config", "--global", "user.email"])
    ok = bool(name) and bool(email)
    return DoctorResult(
        "git identity",
        ok,
        f"{name} <{email}>" if ok else "user.name / user.email not set",
        'git config --global user.name "Your Name" && '
        'git config --global user.email "you@example.com"',
    )


def check_uv() -> DoctorResult:
    """uv is installed."""
    output = _command_output(["uv", "--version"])
    return DoctorResult(
        "uv", output is not None, output or "not found",
        "Install uv: https://docs.astral.sh/uv/getting-started/installation/",
    )


def check_claude() -> DoctorResult:
    """Claude Code CLI is installed."""
    output = _command_output(["claude", "--version"])
    return DoctorResult(
        "Claude Code", output is not None, output or "not found",
        "Install Claude Code: https://docs.claude.com/en/docs/claude-code/setup "
        "then run `claude` once to log in.",
    )


def check_workspace_home(workspace_home: Path) -> DoctorResult:
    """The workspace folder can be created and written."""
    try:
        workspace_home.mkdir(parents=True, exist_ok=True)
        probe = workspace_home / ".write_test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
    except OSError as error:
        return DoctorResult("workspace folder writable", False, str(error),
                            "Set CLAUDE_WORKSHOP_HOME to a writable folder.")
    return DoctorResult("workspace folder writable", True, str(workspace_home))


def _uv_can_resolve(system_certs: bool) -> bool:
    """Whether uv can reach PyPI (resolves a tiny package without installing it)."""
    uv_executable = shutil.which("uv")
    if uv_executable is None:
        return False
    command = [uv_executable, "pip", "compile", "-", "--no-cache", "--quiet", "--python-version", "3.12"]
    if system_certs:
        command.append("--system-certs")
    try:
        result = subprocess.run(command, input=NETWORK_PROBE_PACKAGE, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


def check_network() -> DoctorResult:
    """uv can download packages; detects proxies that need ``--system-certs``.

    The probe goes through uv itself: Python may trust the OS certificate store
    while uv does not, so a Python-only probe would miss the problem.
    """
    name = "network (uv → PyPI)"
    if shutil.which("uv") is None:
        return DoctorResult(name, False, "skipped: uv not found", "Install uv first.", required=False)
    if _uv_can_resolve(system_certs=False):
        return DoctorResult(name, True, "OK", required=False)
    if _uv_can_resolve(system_certs=True):
        return DoctorResult(
            name, False, "works only with system certificates (corporate proxy)",
            "Nothing to do for `workshop.py start` (it retries automatically). "
            "For manual commands, add --system-certs: `uv sync --system-certs`.",
            required=False,
        )
    return DoctorResult(name, False, "PyPI unreachable",
                        "Check your internet connection / proxy settings.", required=False)


def run_doctor(workspace_home: Path) -> list[DoctorResult]:
    """Run every environment check."""
    return [
        check_python(),
        check_git(),
        check_git_identity(),
        check_uv(),
        check_claude(),
        check_workspace_home(workspace_home),
        check_network(),
    ]
