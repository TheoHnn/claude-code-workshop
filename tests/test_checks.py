"""Tests for the Definition of Done check helpers."""

from __future__ import annotations

import json
import sys

from workshop_cli.checks import (
    CheckContext,
    any_file,
    command_succeeds,
    contains_all,
    conventional_commits,
    file_exists,
    hook_configured,
    permission_rule,
    run_checks,
)
from workshop_cli.config import find_track
from workshop_cli.workspace import commit_all, start_workspace


def make_context(fake_paths) -> CheckContext:
    track = find_track(fake_paths, "dm")
    state = start_workspace(fake_paths, track, "beginner")
    return CheckContext(workspace=state.workspace_path, track=track, level="beginner")


def test_file_exists_counts_non_empty_lines(fake_paths):
    context = make_context(fake_paths)
    (context.workspace / "notes.md").write_text("a\n\n\nb\n", encoding="utf-8")
    assert file_exists("notes.md", min_lines=2)(context).passed
    assert not file_exists("notes.md", min_lines=3)(context).passed
    assert not file_exists("missing.md")(context).passed


def test_contains_all_is_case_insensitive(fake_paths):
    context = make_context(fake_paths)
    (context.workspace / "CLAUDE.md").write_text("## Glossary\nBounty", encoding="utf-8")
    assert contains_all("CLAUDE.md", ["glossary", "BOUNTY"])(context).passed
    result = contains_all("CLAUDE.md", ["glossary", "haki"])(context)
    assert not result.passed and "haki" in result.detail


def test_any_file_glob(fake_paths):
    context = make_context(fake_paths)
    assert any_file("src/*.py")(context).passed
    assert not any_file("docs/*.md")(context).passed


def test_conventional_commits_ignores_workshop_commits(fake_paths):
    context = make_context(fake_paths)
    check = conventional_commits(min_count=2)
    assert not check(context).passed

    commit_all(context.workspace, "feat(data): load crews")
    commit_all(context.workspace, "updated stuff")
    commit_all(context.workspace, "fix: handle nulls")
    result = check(context)
    assert result.passed and "2 conventional" in result.detail


def test_command_succeeds(fake_paths):
    context = make_context(fake_paths)
    assert command_succeeds([sys.executable, "-c", "pass"], "ok")(context).passed
    assert not command_succeeds([sys.executable, "-c", "raise SystemExit(1)"], "ko")(context).passed


def test_settings_checks_merge_shared_and_local(fake_paths):
    context = make_context(fake_paths)
    claude_dir = context.workspace / ".claude"
    claude_dir.mkdir()
    (claude_dir / "settings.json").write_text(
        json.dumps({"permissions": {"deny": ["Read(./.env)"]}}), encoding="utf-8"
    )
    (claude_dir / "settings.local.json").write_text(
        json.dumps({"hooks": {"PreToolUse": [{"matcher": "Read", "hooks": []}]}}), encoding="utf-8"
    )
    assert permission_rule("deny", ".env")(context).passed
    assert not permission_rule("allow", "Bash")(context).passed
    assert hook_configured("PreToolUse")(context).passed
    assert not hook_configured("Stop")(context).passed


def test_run_checks_turns_exceptions_into_failures(fake_paths):
    context = make_context(fake_paths)

    def broken(_context):
        raise RuntimeError("boom")

    results = run_checks(context, [broken])
    assert not results[0].passed and "boom" in results[0].detail
