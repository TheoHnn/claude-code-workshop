"""Definition of Done checks framework.

Each level defines ``tracks/<track>/checks/<level>.py`` exposing a ``CHECKS``
list built from the factories below, e.g.::

    from workshop_cli.checks import file_exists, conventional_commits

    CHECKS = [
        file_exists("CLAUDE.md", min_lines=20),
        conventional_commits(min_count=3),
    ]
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from .config import Track, WorkshopError
from .workspace import TOOL_COMMIT_PREFIX, run_git

CONVENTIONAL_COMMIT = re.compile(
    r"^(feat|fix|refactor|docs|test|chore|style|perf|build|ci)(\([^)]+\))?!?: .+"
)


@dataclass(frozen=True)
class CheckResult:
    """Outcome of one check."""

    name: str
    passed: bool
    detail: str = ""


@dataclass(frozen=True)
class CheckContext:
    """What a check can inspect."""

    workspace: Path
    track: Track
    level: str

    def path(self, relative: str) -> Path:
        """Absolute path of a workspace file."""
        return self.workspace / relative

    def participant_commit_subjects(self) -> list[str]:
        """Commit subjects written by the participant (workshop tool commits excluded)."""
        log = run_git(["log", "--format=%s"], self.workspace)
        return [line for line in log.splitlines()
                if line and not line.startswith(TOOL_COMMIT_PREFIX)]

    def claude_settings(self) -> dict:
        """Merge ``.claude/settings.json`` and ``.claude/settings.local.json``."""
        merged: dict = {"permissions": {"allow": [], "deny": [], "ask": []}, "hooks": {}}
        for name in ("settings.json", "settings.local.json"):
            settings_file = self.workspace / ".claude" / name
            if not settings_file.is_file():
                continue
            try:
                settings = json.loads(settings_file.read_text(encoding="utf-8"))
            except ValueError:
                continue
            for kind in ("allow", "deny", "ask"):
                merged["permissions"][kind] += settings.get("permissions", {}).get(kind, [])
            for event, matchers in settings.get("hooks", {}).items():
                merged["hooks"].setdefault(event, []).extend(matchers)
        return merged


Check = Callable[[CheckContext], CheckResult]


def file_exists(relative: str, min_lines: int = 0, label: str | None = None) -> Check:
    """Check that a file exists and has at least ``min_lines`` non-empty lines."""
    name = label or f"{relative} exists" + (f" ({min_lines}+ lines)" if min_lines else "")

    def check(context: CheckContext) -> CheckResult:
        target = context.path(relative)
        if not target.is_file():
            return CheckResult(name, False, f"{relative} not found")
        lines = [line for line in target.read_text(encoding="utf-8", errors="replace").splitlines()
                 if line.strip()]
        if len(lines) < min_lines:
            return CheckResult(name, False, f"only {len(lines)} non-empty lines")
        return CheckResult(name, True)

    return check


def contains_all(relative: str, keywords: list[str], label: str | None = None) -> Check:
    """Check that a file mentions every keyword (case-insensitive)."""
    name = label or f"{relative} covers: {', '.join(keywords)}"

    def check(context: CheckContext) -> CheckResult:
        target = context.path(relative)
        if not target.is_file():
            return CheckResult(name, False, f"{relative} not found")
        content = target.read_text(encoding="utf-8", errors="replace").lower()
        missing = [keyword for keyword in keywords if keyword.lower() not in content]
        if missing:
            return CheckResult(name, False, f"missing: {', '.join(missing)}")
        return CheckResult(name, True)

    return check


def any_file(pattern: str, min_count: int = 1, label: str | None = None) -> Check:
    """Check that at least ``min_count`` files match a glob pattern."""
    name = label or f"{min_count}+ file(s) matching {pattern}"

    def check(context: CheckContext) -> CheckResult:
        matches = [path for path in context.workspace.glob(pattern) if path.is_file()]
        if len(matches) < min_count:
            return CheckResult(name, False, f"found {len(matches)}")
        return CheckResult(name, True, f"found {len(matches)}")

    return check


def conventional_commits(min_count: int) -> Check:
    """Check the participant made ``min_count`` conventional commits."""
    name = f"{min_count}+ conventional commits (type(scope): description)"

    def check(context: CheckContext) -> CheckResult:
        subjects = context.participant_commit_subjects()
        valid = [subject for subject in subjects if CONVENTIONAL_COMMIT.match(subject)]
        if len(valid) < min_count:
            return CheckResult(name, False, f"{len(valid)} conventional / {len(subjects)} commits")
        return CheckResult(name, True, f"{len(valid)} conventional commits")

    return check


def contains_at_least(relative: str, keywords: list[str], minimum: int, label: str | None = None) -> Check:
    """Check that a file mentions at least ``minimum`` of the keywords (case-insensitive)."""
    name = label or f"{relative} mentions {minimum}+ of: {', '.join(keywords)}"

    def check(context: CheckContext) -> CheckResult:
        target = context.path(relative)
        if not target.is_file():
            return CheckResult(name, False, f"{relative} not found")
        content = target.read_text(encoding="utf-8", errors="replace").lower()
        found = [keyword for keyword in keywords if keyword.lower() in content]
        return CheckResult(name, len(found) >= minimum, f"found {len(found)}: {', '.join(found) or 'none'}")

    return check


def not_committed(relative: str, label: str | None = None) -> Check:
    """Check that a file is not tracked by git (e.g. ``.env``)."""
    name = label or f"{relative} is not committed"

    def check(context: CheckContext) -> CheckResult:
        tracked = run_git(["ls-files", "--", relative], context.workspace).strip()
        if tracked:
            return CheckResult(name, False, f"{relative} is tracked: `git rm --cached {relative}`")
        return CheckResult(name, True)

    return check


def command_succeeds(command: list[str], label: str, timeout: int = 300, cwd: str = ".") -> Check:
    """Check that a command exits with code 0 in the workspace (or a sub-folder ``cwd``)."""

    def check(context: CheckContext) -> CheckResult:
        executable = shutil.which(command[0]) or command[0]
        environment = {key: value for key, value in os.environ.items() if key != "VIRTUAL_ENV"}
        try:
            result = subprocess.run(
                [executable, *command[1:]],
                cwd=context.workspace / cwd,
                env=environment,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
            )
        except FileNotFoundError:
            return CheckResult(label, False, f"command not found: {command[0]}")
        except subprocess.TimeoutExpired:
            return CheckResult(label, False, f"timed out after {timeout}s")
        if result.returncode != 0:
            tail = (result.stderr or result.stdout).strip().splitlines()[-3:]
            return CheckResult(label, False, " | ".join(tail))
        return CheckResult(label, True)

    return check


def permission_rule(kind: str, contains: str, label: str | None = None) -> Check:
    """Check a permission rule of ``kind`` (allow/deny/ask) contains a substring."""
    name = label or f"permission {kind} rule containing '{contains}'"

    def check(context: CheckContext) -> CheckResult:
        rules = context.claude_settings()["permissions"][kind]
        if any(contains in rule for rule in rules):
            return CheckResult(name, True)
        return CheckResult(name, False, f"{kind} rules: {rules or 'none'}")

    return check


def hook_configured(event: str, label: str | None = None) -> Check:
    """Check at least one hook is configured for an event (PreToolUse, Stop, ...)."""
    name = label or f"{event} hook configured"

    def check(context: CheckContext) -> CheckResult:
        if context.claude_settings()["hooks"].get(event):
            return CheckResult(name, True)
        return CheckResult(name, False, "not found in .claude/settings*.json")

    return check


def load_level_checks(track: Track, level: str) -> list[Check]:
    """Import ``tracks/<track>/checks/<level>.py`` and return its ``CHECKS``.

    Raises:
        WorkshopError: If the module is missing or has no ``CHECKS``.
    """
    checks_file = track.checks_file(level)
    if not checks_file.is_file():
        raise WorkshopError(f"No checks defined yet for {track.id} / {level}.")
    spec = importlib.util.spec_from_file_location(f"checks_{track.id}_{level}", checks_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checks = getattr(module, "CHECKS", None)
    if not isinstance(checks, list):
        raise WorkshopError(f"{checks_file} must define a CHECKS list.")
    return checks


def run_checks(context: CheckContext, checks: list[Check]) -> list[CheckResult]:
    """Run checks; an exception inside a check counts as a failure."""
    results = []
    for check in checks:
        try:
            results.append(check(context))
        except Exception as error:  # noqa: BLE001 - one broken check must not stop the others
            name = getattr(check, "__qualname__", "check")
            results.append(CheckResult(name, False, f"error: {error}"))
    return results
