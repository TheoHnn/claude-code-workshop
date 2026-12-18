"""Tests for the participant setup guide (SETUP.md) and its generated images."""

from __future__ import annotations

import re
from xml.etree import ElementTree

from authoring.build_setup_images import IMAGES, REPO_ROOT, build_all, main


def test_setup_images_are_up_to_date():
    assert main(["--check"]) == 0, "run: uv run --no-sync python -m authoring.build_setup_images"


def test_setup_images_are_valid_svg():
    for svg in build_all().values():
        root = ElementTree.fromstring(svg)
        assert root.tag.endswith("svg")


def test_setup_guide_references_every_image_and_only_existing_ones():
    guide = (REPO_ROOT / "SETUP.md").read_text(encoding="utf-8")
    referenced = set(re.findall(r"\]\((assets/setup/[^)]+\.svg)\)", guide))
    generated = {f"assets/setup/{image.name}.svg" for image in IMAGES}
    assert referenced == generated
