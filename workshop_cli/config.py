"""Paths, levels and track metadata used by the workshop CLI."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

LEVELS: tuple[str, ...] = ("beginner", "intermediate", "advanced")
REPO_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_HOME_ENV = "CLAUDE_WORKSHOP_HOME"
DEFAULT_WORKSPACE_DIRNAME = "claude-workshop"


class WorkshopError(Exception):
    """User-facing error, printed without a traceback."""


@dataclass(frozen=True)
class Paths:
    """Filesystem locations used by the CLI.

    Attributes:
        repo_root: Root of the workshop repository.
        workspace_home: Folder where participant workspaces are created
            (outside the repo, so Claude cannot read the solutions).
    """

    repo_root: Path
    workspace_home: Path

    @property
    def tracks_dir(self) -> Path:
        """Folder containing one sub-folder per track."""
        return self.repo_root / "tracks"

    @property
    def state_file(self) -> Path:
        """JSON file remembering the active workspace (gitignored)."""
        return self.repo_root / ".workshop_state.json"

    @classmethod
    def default(cls) -> Paths:
        """Build paths from the repo location and the optional env override.

        Returns:
            Paths with ``workspace_home`` = ``$CLAUDE_WORKSHOP_HOME`` or ``~/claude-workshop``.
        """
        override = os.environ.get(WORKSPACE_HOME_ENV)
        home = Path(override).expanduser() if override else Path.home() / DEFAULT_WORKSPACE_DIRNAME
        return cls(repo_root=REPO_ROOT, workspace_home=home)


@dataclass(frozen=True)
class Track:
    """A workshop track (one per profile), loaded from ``tracks/<id>/track.toml``.

    Attributes:
        id: Folder name, e.g. ``de_one_piece``.
        short: Short alias used on the command line, e.g. ``de``.
        title: Project title shown to participants.
        universe: Pop-culture universe of the track.
        profile: Target profile (Data Engineer, ...).
        stack: Main technologies.
        root: Track folder.
        variables: Free-form values used by step templates (``[vars]`` table).
    """

    id: str
    short: str
    title: str
    universe: str
    profile: str
    stack: tuple[str, ...]
    root: Path
    variables: dict = field(default_factory=dict, compare=False, hash=False)

    def steps_dir(self, level: str) -> Path:
        """Built step instructions for a level."""
        return self.root / "steps" / level

    def starter_dir(self, level: str) -> Path:
        """Starting state of a level, copied into the workspace."""
        return self.root / "starters" / level

    def solutions_dir(self, level: str) -> Path:
        """Per-step solutions of a level (``step-NN/``)."""
        return self.root / "solutions" / level

    def checks_file(self, level: str) -> Path:
        """Python module defining the Definition of Done checks of a level."""
        return self.root / "checks" / f"{level}.py"

    def is_available(self, level: str) -> bool:
        """Whether the level can be started (its starter exists)."""
        return self.starter_dir(level).is_dir()


def load_tracks(paths: Paths) -> list[Track]:
    """Load every track that has a ``track.toml``.

    Args:
        paths: Workshop paths.

    Returns:
        Tracks sorted by folder name.
    """
    tracks: list[Track] = []
    if not paths.tracks_dir.is_dir():
        return tracks
    for track_dir in sorted(paths.tracks_dir.iterdir()):
        metadata_file = track_dir / "track.toml"
        if not metadata_file.is_file():
            continue
        metadata = tomllib.loads(metadata_file.read_text(encoding="utf-8"))
        tracks.append(
            Track(
                id=track_dir.name,
                short=metadata["short"],
                title=metadata["title"],
                universe=metadata["universe"],
                profile=metadata["profile"],
                stack=tuple(metadata.get("stack", [])),
                root=track_dir,
                variables=metadata.get("vars", {}),
            )
        )
    return tracks


def find_track(paths: Paths, name: str) -> Track:
    """Find a track by id or short alias (case-insensitive).

    Raises:
        WorkshopError: If no track matches.
    """
    wanted = name.strip().lower()
    tracks = load_tracks(paths)
    for track in tracks:
        if wanted in (track.id.lower(), track.short.lower()):
            return track
    available = ", ".join(f"{track.short} ({track.id})" for track in tracks) or "none"
    raise WorkshopError(f"Unknown track '{name}'. Available tracks: {available}.")


def validate_level(level: str) -> str:
    """Normalise and validate a level name.

    Raises:
        WorkshopError: If the level is unknown.
    """
    normalised = level.strip().lower()
    if normalised not in LEVELS:
        raise WorkshopError(f"Unknown level '{level}'. Choose one of: {', '.join(LEVELS)}.")
    return normalised
