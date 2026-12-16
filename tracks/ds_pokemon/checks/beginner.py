"""Definition of Done — DS Pokémon, Beginner."""

import json

from workshop_cli.checks import (
    CheckContext,
    CheckResult,
    any_file,
    command_succeeds,
    contains_at_least,
    conventional_commits,
    file_exists,
    not_committed,
)


def plausible_accuracy(context: CheckContext) -> CheckResult:
    """The model beats chance without being suspiciously perfect."""
    name = "Model accuracy is plausible (between 0.60 and 0.95)"
    metrics_file = context.path("reports/metrics.json")
    if not metrics_file.is_file():
        return CheckResult(name, False, "reports/metrics.json not found — save your metrics there")
    try:
        accuracy = float(json.loads(metrics_file.read_text(encoding="utf-8"))["accuracy"])
    except (ValueError, KeyError, TypeError):
        return CheckResult(name, False, 'reports/metrics.json needs an "accuracy" value')
    if accuracy > 0.95:
        return CheckResult(name, False, f"accuracy {accuracy:.3f} — too good to be true?")
    return CheckResult(name, accuracy >= 0.60, f"accuracy {accuracy:.3f}")


CHECKS = [
    # Context
    file_exists("CLAUDE.md", min_lines=15, label="CLAUDE.md written (15+ lines)"),
    contains_at_least("CLAUDE.md", ["train.py", "stat", "type", "winner", "convention", "baseline"], minimum=3,
                      label="CLAUDE.md covers commands, glossary, conventions"),
    file_exists("README.md", min_lines=10, label="README.md rewritten (10+ lines)"),
    file_exists("docs/data_dictionary.md", min_lines=10, label="Data dictionary (step 2)"),
    # Deliverable
    file_exists("src/eda.py", label="EDA script"),
    any_file("reports/figures/*.png", min_count=1, label="1+ EDA figure saved"),
    command_succeeds(["uv", "run", "python", "src/train.py"], label="`src/train.py` runs"),
    plausible_accuracy,
    # Verification
    contains_at_least(
        "docs/IMPROVEMENT.md",
        ["leak", "hp_remaining", "itself", "self", "none", "type_2", "name", "duplicate"],
        minimum=2,
        label="2+ data issues documented in docs/IMPROVEMENT.md",
    ),
    # Documentation & security
    file_exists("docs/METHOD.md", min_lines=5, label="docs/METHOD.md"),
    any_file("docs/decisions/*.md", label="1+ decision record in docs/decisions/"),
    not_committed(".env", label=".env is not committed"),
    conventional_commits(min_count=3),
]
