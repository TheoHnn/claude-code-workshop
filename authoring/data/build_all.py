"""Build the raw data of every track and refresh the defects registry.

Usage: ``uv run --no-sync python -m authoring.data.build_all``
"""

from __future__ import annotations

from authoring.data import build_da, build_de, build_ds
from authoring.data.common import open_registry, save_registry


def main() -> None:
    """Build all tracks, then save the registry once."""
    registry = open_registry()
    for builder in (build_de, build_ds, build_da):
        print(f"{builder.TRACK_ID}: {builder.build(registry)}")
    save_registry(registry)
    print(f"registry: {len(registry.defects)} defects")


if __name__ == "__main__":
    main()
