"""Shared helpers for track data builders: download cache, CSV writing, registry."""

from __future__ import annotations

import urllib.request
from pathlib import Path

import pandas as pd

from authoring.defects import DefectRegistry
from workshop_cli.config import REPO_ROOT

CACHE_DIR = REPO_ROOT / "authoring" / ".cache"
FACILITATOR_DIR = REPO_ROOT / "facilitator"
TRACKS_DIR = REPO_ROOT / "tracks"


def download(url: str, filename: str) -> Path:
    """Download a file once into ``authoring/.cache`` and return its path.

    Uses urllib (OS certificate store) so it works behind TLS-intercepting proxies.
    """
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    target = CACHE_DIR / filename
    if not target.is_file():
        with urllib.request.urlopen(url, timeout=60) as response:  # noqa: S310 - fixed https URLs
            target.write_bytes(response.read())
    return target


def raw_data_dir(track_id: str, level: str = "beginner") -> Path:
    """``data/raw`` folder of a track starter."""
    path = TRACKS_DIR / track_id / "starters" / level / "data" / "raw"
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_csv(df: pd.DataFrame, path: Path) -> None:
    """Write a CSV with LF line endings and no index."""
    df.to_csv(path, index=False, lineterminator="\n")


def open_registry() -> DefectRegistry:
    """Open the facilitator defects registry."""
    return DefectRegistry(FACILITATOR_DIR / "defects_registry.json")


def save_registry(registry: DefectRegistry) -> None:
    """Save the registry as JSON + Markdown."""
    registry.save(FACILITATOR_DIR / "defects_registry.md")
