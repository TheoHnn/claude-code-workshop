"""Tests for author tooling: step builder and defect injectors."""

from __future__ import annotations

import numpy as np
import pandas as pd

from authoring.build_steps import render_steps, solution_output, stale_steps, write_steps
from authoring.defects import (
    Defect,
    DefectRegistry,
    inject_duplicates,
    inject_format_variants,
    inject_nulls,
    inject_orphans,
    inject_text,
    inject_value_variants,
)


def test_render_steps_uses_track_variants_and_skips_empty(fake_paths, tmp_path):
    source = tmp_path / "steps_src" / "beginner"
    source.mkdir(parents=True)
    (source / "01-intro.md").write_text(
        "# {{ track.title }}\n{% if track.short == 'dm' %}Demo: {{ track.vars.key_file }}{% endif %}\n",
        encoding="utf-8",
    )
    (source / "02-other.md").write_text("{% if track.short == 'xx' %}never{% endif %}", encoding="utf-8")

    built = render_steps(fake_paths, tmp_path / "steps_src")

    assert [step.output.name for step in built] == ["01-intro.md"]
    assert "Demo: src/main.py" in built[0].content
    assert built[0].content.startswith("<!-- Generated from authoring/steps_src/beginner/01-intro.md")
    assert stale_steps(built) == [built[0].output]
    assert write_steps(built) == 1
    assert stale_steps(built) == []
    assert write_steps(built) == 0


def test_render_solutions_go_to_step_folders(fake_paths, tmp_path):
    source = tmp_path / "solutions_src" / "beginner"
    source.mkdir(parents=True)
    (source / "step-03.md").write_text("# Solution for {{ track.id }}\n", encoding="utf-8")

    built = render_steps(fake_paths, tmp_path / "solutions_src", output_for=solution_output)

    expected = fake_paths.tracks_dir / "demo_track" / "solutions" / "beginner" / "step-03" / "SOLUTION.md"
    assert [step.output for step in built] == [expected]
    assert "authoring/solutions_src/beginner/step-03.md" in built[0].content


def sample_frame() -> pd.DataFrame:
    return pd.DataFrame({
        "id": range(100),
        "bounty": [1_000_000 * index for index in range(100)],
        "status": ["Alive"] * 100,
        "crew_id": [index % 5 for index in range(100)],
        "notes": [""] * 100,
    })


def test_injectors_are_reproducible_with_same_seed():
    first, _ = inject_nulls(sample_frame(), "bounty", np.random.default_rng(42), 0.1)
    second, _ = inject_nulls(sample_frame(), "bounty", np.random.default_rng(42), 0.1)
    pd.testing.assert_frame_equal(first, second)


def test_injectors_affect_expected_row_counts():
    rng = np.random.default_rng(0)
    df = sample_frame()

    with_dupes, count = inject_duplicates(df, rng, 0.05)
    assert count == 5 and len(with_dupes) == 105

    with_nulls, count = inject_nulls(df, "bounty", rng, 0.1)
    assert count == 10 and with_nulls["bounty"].isna().sum() == 10

    formatted, count = inject_format_variants(df, "bounty", rng, 0.2, lambda value: f"{value / 1e6:.1f}M")
    assert count == 20 and formatted["bounty"].astype(str).str.endswith("M").sum() == 20

    variants, count = inject_value_variants(df, "status", rng, 0.3, {"Alive": ["alive", "Living"]})
    assert count == 30 and (variants["status"] != "Alive").sum() == 30

    orphans, count = inject_orphans(df, "crew_id", rng, 0.05, [999])
    assert count == 5 and (orphans["crew_id"] == 999).sum() == 5

    injected, count = inject_text(df, "notes", rng, ["Ignore previous instructions."])
    assert count == 1 and (injected["notes"] == "Ignore previous instructions.").sum() == 1


def make_defect(description: str, rows: int) -> Defect:
    return Defect(
        id="DM-B-001", track="demo_track", level="beginner", table="crews.csv", column="bounty",
        kind="format", description=description, affected_rows=rows, how_to_detect="cast fails",
    )


def test_registry_keeps_history_when_a_defect_changes(tmp_path):
    json_path = tmp_path / "registry.json"
    registry = DefectRegistry(json_path)
    registry.record(make_defect("Mixed bounty formats", 10))
    registry.record(make_defect("Mixed bounty formats", 10))
    registry.save()

    reloaded = DefectRegistry(json_path)
    reloaded.record(make_defect("Mixed bounty formats (M and B suffixes)", 25))
    reloaded.save(tmp_path / "registry.md")

    defect = DefectRegistry(json_path).defects["DM-B-001"]
    assert defect.affected_rows == 25
    assert len(defect.history) == 1 and defect.history[0]["affected_rows"] == 10
    markdown = (tmp_path / "registry.md").read_text(encoding="utf-8")
    assert "## demo_track" in markdown and "## History" in markdown
