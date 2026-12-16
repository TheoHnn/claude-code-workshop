"""Build participant step files from shared Jinja templates.

Sources: ``authoring/steps_src/<level>/NN-slug.md`` (one template shared by all
tracks, with ``{% if track.short == "de" %}`` blocks for track variants).
Output:  ``tracks/<track>/steps/<level>/NN-slug.md`` (never edit by hand).

A template that renders to an empty document for a track is skipped for it.

Usage:
    uv run python -m authoring.build_steps            # build
    uv run python -m authoring.build_steps --check    # fail if outputs are stale
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from workshop_cli.config import LEVELS, Paths, Track, load_tracks

GENERATED_HEADER = "<!-- Generated from authoring/steps_src/{source} — edit the template, not this file. -->\n"


@dataclass(frozen=True)
class BuiltStep:
    """One rendered step file."""

    track_id: str
    level: str
    output: Path
    content: str


def template_context(track: Track, level: str) -> dict:
    """Variables available in step templates."""
    return {
        "track": {
            "id": track.id,
            "short": track.short,
            "title": track.title,
            "universe": track.universe,
            "profile": track.profile,
            "stack": list(track.stack),
            "vars": track.variables,
        },
        "level": level,
    }


def render_steps(paths: Paths, source_dir: Path) -> list[BuiltStep]:
    """Render every template for every track.

    Args:
        paths: Workshop paths (tracks are read from ``paths.tracks_dir``).
        source_dir: Templates root (``authoring/steps_src``).

    Returns:
        Rendered steps (not written).
    """
    environment = Environment(
        loader=FileSystemLoader(source_dir),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    built: list[BuiltStep] = []
    for track in load_tracks(paths):
        for level in LEVELS:
            level_dir = source_dir / level
            if not level_dir.is_dir():
                continue
            for template_file in sorted(level_dir.glob("*.md")):
                relative = template_file.relative_to(source_dir).as_posix()
                rendered = environment.get_template(relative).render(
                    template_context(track, level)
                )
                if not rendered.strip():
                    continue
                built.append(
                    BuiltStep(
                        track_id=track.id,
                        level=level,
                        output=track.steps_dir(level) / template_file.name,
                        content=GENERATED_HEADER.format(source=relative) + rendered,
                    )
                )
    return built


def write_steps(built: list[BuiltStep]) -> int:
    """Write rendered steps; returns the number of files changed."""
    changed = 0
    for step in built:
        step.output.parent.mkdir(parents=True, exist_ok=True)
        current = step.output.read_text(encoding="utf-8") if step.output.is_file() else None
        if current != step.content:
            step.output.write_text(step.content, encoding="utf-8", newline="\n")
            changed += 1
    return changed


def stale_steps(built: list[BuiltStep]) -> list[Path]:
    """Outputs that differ from what the templates would produce."""
    return [
        step.output for step in built
        if not step.output.is_file() or step.output.read_text(encoding="utf-8") != step.content
    ]


def main(argv: list[str] | None = None) -> int:
    """Build or check step files."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if built steps are stale")
    args = parser.parse_args(argv)

    paths = Paths.default()
    built = render_steps(paths, paths.repo_root / "authoring" / "steps_src")
    if args.check:
        stale = stale_steps(built)
        for path in stale:
            print(f"stale: {path.relative_to(paths.repo_root).as_posix()}")
        return 1 if stale else 0
    changed = write_steps(built)
    print(f"{len(built)} step file(s) rendered, {changed} changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
