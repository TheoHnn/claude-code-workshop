"""Tests for workspace lifecycle and the CLI commands built on it."""

from __future__ import annotations

import pytest

from workshop_cli.cli import main
from workshop_cli.config import WorkshopError, find_track
from workshop_cli.workspace import (
    apply_solution,
    commit_all,
    load_state,
    run_git,
    start_workspace,
)


def test_find_track_by_short_alias(fake_paths):
    assert find_track(fake_paths, "DM").id == "demo_track"


def test_find_track_unknown_lists_available(fake_paths):
    with pytest.raises(WorkshopError, match="dm \\(demo_track\\)"):
        find_track(fake_paths, "zz")


def test_start_creates_git_workspace_outside_repo(fake_paths):
    track = find_track(fake_paths, "dm")
    state = start_workspace(fake_paths, track, "beginner")

    workspace = state.workspace_path
    assert workspace.parent == fake_paths.workspace_home
    assert (workspace / "src" / "main.py").is_file()
    assert run_git(["log", "--format=%s"], workspace).startswith("chore(workshop): start")
    assert load_state(fake_paths).level == "beginner"


def test_start_renames_template_dotfiles_and_ignores_env(fake_paths):
    track = find_track(fake_paths, "dm")
    workspace = start_workspace(fake_paths, track, "beginner").workspace_path

    assert (workspace / ".env").is_file() and (workspace / ".gitignore").is_file()
    assert not (workspace / "_env").exists()
    tracked = run_git(["ls-files"], workspace).split()
    assert ".gitignore" in tracked and ".env" not in tracked


def test_start_refuses_existing_workspace_without_force(fake_paths):
    track = find_track(fake_paths, "dm")
    start_workspace(fake_paths, track, "beginner")
    with pytest.raises(WorkshopError, match="already exists"):
        start_workspace(fake_paths, track, "beginner")
    start_workspace(fake_paths, track, "beginner", force=True)


def test_start_unavailable_level(fake_paths):
    track = find_track(fake_paths, "dm")
    with pytest.raises(WorkshopError, match="not available"):
        start_workspace(fake_paths, track, "advanced")


def test_apply_solution_overlays_steps_in_order(fake_paths):
    track = find_track(fake_paths, "dm")
    state = start_workspace(fake_paths, track, "beginner")

    applied = apply_solution(fake_paths, state, track, up_to_step=2)

    assert applied == [1, 2]
    assert (state.workspace_path / "one.txt").is_file()
    assert (state.workspace_path / "two.txt").is_file()
    assert load_state(fake_paths).solution_step == 2


def test_apply_solution_protects_uncommitted_work(fake_paths):
    track = find_track(fake_paths, "dm")
    state = start_workspace(fake_paths, track, "beginner")
    (state.workspace_path / "mine.txt").write_text("work in progress", encoding="utf-8")

    with pytest.raises(WorkshopError, match="uncommitted"):
        apply_solution(fake_paths, state, track, up_to_step=1)
    apply_solution(fake_paths, state, track, up_to_step=1, force=True)


def test_cli_check_reports_failures_then_success(fake_paths, capsys):
    assert main(["start", "--track", "dm", "--level", "beginner", "--no-install"], fake_paths) == 0
    assert main(["check"], fake_paths) == 1
    assert "0/2 checks passed" in capsys.readouterr().out

    workspace = load_state(fake_paths).workspace_path
    (workspace / "CLAUDE.md").write_text("# Project\nContext line\n", encoding="utf-8")
    commit_all(workspace, "docs: add CLAUDE.md")

    assert main(["check"], fake_paths) == 0
    assert "2/2 checks passed" in capsys.readouterr().out


def test_cli_reset_recreates_workspace(fake_paths):
    main(["start", "--track", "dm", "--level", "beginner", "--no-install"], fake_paths)
    workspace = load_state(fake_paths).workspace_path
    (workspace / "scratch.txt").write_text("x", encoding="utf-8")

    assert main(["reset", "--yes", "--no-install"], fake_paths) == 0
    assert not (workspace / "scratch.txt").exists()


def test_cli_error_is_reported_without_traceback(fake_paths, capsys):
    assert main(["check"], fake_paths) == 1
    assert "No active workspace" in capsys.readouterr().err
