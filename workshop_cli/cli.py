"""Command-line interface: ``uv run workshop.py <command>``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .checks import CheckContext, load_level_checks, run_checks
from .config import LEVELS, Paths, WorkshopError, find_track, load_tracks, validate_level
from .doctor import run_doctor
from .workspace import (
    apply_solution,
    install_dependencies,
    list_solution_steps,
    list_step_files,
    load_state,
    require_state,
    start_workspace,
)

OK = "✓"
KO = "✗"
WARN = "!"


def _configure_output() -> None:
    """Force UTF-8 output so symbols render on Windows consoles."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def _relative_to_repo(paths: Paths, target: Path) -> str:
    """Path relative to the repo root, with forward slashes."""
    try:
        return target.relative_to(paths.repo_root).as_posix()
    except ValueError:
        return str(target)


def _install(state_workspace: Path, args: argparse.Namespace) -> None:
    """Install workspace dependencies unless --no-install was given."""
    if args.no_install:
        return
    print("→ Installing project dependencies (uv sync)...")
    success, message = install_dependencies(state_workspace, system_certs=args.system_certs)
    print(f"  {OK if success else KO} {message}")


def _print_next_steps(paths: Paths, workspace: Path, step_files: list[Path]) -> None:
    """Show how to open the workspace and the first step."""
    print("\nNext:")
    print(f'  1. cd "{workspace}"')
    print("  2. claude")
    if step_files:
        print(f"  3. Open the first step: {_relative_to_repo(paths, step_files[0])}")


def cmd_doctor(paths: Paths, _args: argparse.Namespace) -> int:
    """Check the participant environment."""
    results = run_doctor(paths.workspace_home)
    for result in results:
        symbol = OK if result.ok else (KO if result.required else WARN)
        print(f"{symbol} {result.name}: {result.detail}")
        if not result.ok:
            print(f"    → {result.fix}")
    blocking = [result for result in results if result.required and not result.ok]
    print("\nReady for the workshop!" if not blocking else f"\n{len(blocking)} blocking issue(s).")
    return 0 if not blocking else 1


def cmd_tracks(paths: Paths, _args: argparse.Namespace) -> int:
    """List tracks and available levels."""
    tracks = load_tracks(paths)
    if not tracks:
        print("No track found.")
        return 1
    for track in tracks:
        levels = ", ".join(
            level if track.is_available(level) else f"{level} (soon)" for level in LEVELS
        )
        print(f"{track.short:<4} {track.profile:<16} {track.universe} — {track.title}")
        print(f"     levels: {levels}")
    return 0


def cmd_start(paths: Paths, args: argparse.Namespace) -> int:
    """Create a workspace for a track and level."""
    track = find_track(paths, args.track)
    level = validate_level(args.level)
    state = start_workspace(paths, track, level, force=args.force)
    print(f"{OK} Workspace ready: {state.workspace}")
    _install(state.workspace_path, args)
    _print_next_steps(paths, state.workspace_path, list_step_files(track, level))
    return 0


def cmd_status(paths: Paths, _args: argparse.Namespace) -> int:
    """Show the active workspace, steps and solutions."""
    state = load_state(paths)
    if state is None:
        print("No active workspace. Start one with: uv run workshop.py start --track de --level beginner")
        return 0
    track = find_track(paths, state.track_id)
    print(f"Track     : {track.profile} — {track.universe} — {track.title}")
    print(f"Level     : {state.level}")
    print(f"Workspace : {state.workspace}")
    if state.solution_step:
        print(f"Solutions : applied up to step {state.solution_step}")
    step_files = list_step_files(track, state.level)
    solution_numbers = {number for number, _folder in list_solution_steps(track, state.level)}
    if step_files:
        print("\nSteps:")
        for index, step_file in enumerate(step_files, start=1):
            marker = "  (solution available)" if index in solution_numbers else ""
            print(f"  {_relative_to_repo(paths, step_file)}{marker}")
    return 0


def cmd_check(paths: Paths, _args: argparse.Namespace) -> int:
    """Run the Definition of Done checks of the active level."""
    state = require_state(paths)
    track = find_track(paths, state.track_id)
    checks = load_level_checks(track, state.level)
    context = CheckContext(workspace=state.workspace_path, track=track, level=state.level)
    results = run_checks(context, checks)
    for result in results:
        detail = f" — {result.detail}" if result.detail else ""
        print(f"{OK if result.passed else KO} {result.name}{detail}")
    passed = sum(result.passed for result in results)
    print(f"\n{passed}/{len(results)} checks passed.")
    if passed == len(results):
        print(f"🎉 Level '{state.level}' done!")
        return 0
    return 1


def cmd_skip(paths: Paths, args: argparse.Namespace) -> int:
    """Apply the solution up to a step to catch up."""
    state = require_state(paths)
    track = find_track(paths, state.track_id)
    applied = apply_solution(paths, state, track, args.step, force=args.force)
    print(f"{OK} Solution applied for step(s): {', '.join(map(str, applied))}")
    print("  Committed as 'chore(workshop): apply solution ...'. Read what changed with `git show`.")
    return 0


def cmd_reset(paths: Paths, args: argparse.Namespace) -> int:
    """Delete the active workspace and start the level again."""
    state = load_state(paths)  # the workspace folder itself may be missing: reset recreates it
    if state is None:
        raise WorkshopError("No active workspace to reset.")
    if not args.yes:
        answer = input(f"Delete {state.workspace} and start over? Your work will be lost [y/N] ")
        if answer.strip().lower() not in ("y", "yes"):
            print("Cancelled.")
            return 0
    track = find_track(paths, state.track_id)
    new_state = start_workspace(paths, track, state.level, force=True)
    print(f"{OK} Workspace reset: {new_state.workspace}")
    _install(new_state.workspace_path, args)
    return 0


def _add_install_options(parser: argparse.ArgumentParser) -> None:
    """Options shared by commands that install dependencies."""
    parser.add_argument("--no-install", action="store_true", help="skip `uv sync`")
    parser.add_argument("--system-certs", action="store_true",
                        help="use system TLS certificates (corporate proxy)")


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="workshop.py", description="Claude Code workshop helper."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("doctor", help="check your environment").set_defaults(handler=cmd_doctor)
    commands.add_parser("tracks", help="list tracks and levels").set_defaults(handler=cmd_tracks)

    start = commands.add_parser("start", help="create your workspace")
    start.add_argument("--track", required=True, help="de, ds or da")
    start.add_argument("--level", required=True, choices=LEVELS)
    start.add_argument("--force", action="store_true", help="overwrite an existing workspace")
    _add_install_options(start)
    start.set_defaults(handler=cmd_start)

    commands.add_parser("status", help="show workspace and steps").set_defaults(handler=cmd_status)
    commands.add_parser("check", help="check the Definition of Done").set_defaults(handler=cmd_check)

    skip = commands.add_parser("skip", help="apply the solution up to a step")
    skip.add_argument("--step", type=int, required=True)
    skip.add_argument("--force", action="store_true", help="overwrite uncommitted changes")
    skip.set_defaults(handler=cmd_skip)

    reset = commands.add_parser("reset", help="start the current level over")
    reset.add_argument("--yes", action="store_true", help="do not ask for confirmation")
    _add_install_options(reset)
    reset.set_defaults(handler=cmd_reset)
    return parser


def main(argv: list[str] | None = None, paths: Paths | None = None) -> int:
    """CLI entry point.

    Args:
        argv: Arguments (defaults to ``sys.argv[1:]``).
        paths: Workshop paths (defaults to the repo and ``~/claude-workshop``).

    Returns:
        Process exit code.
    """
    _configure_output()
    args = build_parser().parse_args(argv)
    try:
        return args.handler(paths or Paths.default(), args)
    except WorkshopError as error:
        print(f"{KO} {error}", file=sys.stderr)
        return 1
