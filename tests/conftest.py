"""Shared fixtures: a fake workshop repo with one demo track."""

from __future__ import annotations

from pathlib import Path

import pytest

from workshop_cli.config import Paths

DEMO_CHECKS = '''
from workshop_cli.checks import conventional_commits, file_exists

CHECKS = [
    file_exists("CLAUDE.md", min_lines=2),
    conventional_commits(min_count=1),
]
'''


@pytest.fixture
def fake_paths(tmp_path: Path) -> Paths:
    """A repo with track ``demo`` (beginner starter, 2 solution steps, checks)."""
    repo = tmp_path / "repo"
    track = repo / "tracks" / "demo_track"
    (track / "starters" / "beginner" / "src").mkdir(parents=True)
    (track / "track.toml").write_text(
        'short = "dm"\ntitle = "Demo"\nuniverse = "Test"\nprofile = "Tester"\n'
        'stack = ["Python"]\n[vars]\nkey_file = "src/main.py"\n',
        encoding="utf-8",
    )
    (track / "starters" / "beginner" / "src" / "main.py").write_text("print('hi')\n", encoding="utf-8")
    (track / "starters" / "beginner" / "_env").write_text("TOKEN=secret\n", encoding="utf-8")
    (track / "starters" / "beginner" / "_gitignore").write_text(".env\n", encoding="utf-8")
    for number, name in ((1, "one.txt"), (2, "two.txt")):
        files = track / "solutions" / "beginner" / f"step-{number:02d}" / "files"
        files.mkdir(parents=True)
        (files / name).write_text(f"step {number}\n", encoding="utf-8")
    (track / "checks").mkdir()
    (track / "checks" / "beginner.py").write_text(DEMO_CHECKS, encoding="utf-8")
    return Paths(repo_root=repo, workspace_home=tmp_path / "home")
