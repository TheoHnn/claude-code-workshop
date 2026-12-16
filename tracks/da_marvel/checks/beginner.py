"""Definition of Done — DA Marvel, Beginner."""

from workshop_cli.checks import (
    any_file,
    command_succeeds,
    contains_all,
    contains_at_least,
    conventional_commits,
    file_exists,
    not_committed,
)

CHECKS = [
    # Context
    file_exists("CLAUDE.md", min_lines=15, label="CLAUDE.md written (15+ lines)"),
    contains_at_least("CLAUDE.md", ["build_report", "box office", "phase", "alignment", "convention"], minimum=3,
                      label="CLAUDE.md covers commands, glossary, conventions"),
    file_exists("README.md", min_lines=10, label="README.md rewritten (10+ lines)"),
    file_exists("docs/data_dictionary.md", min_lines=10, label="Data dictionary (step 2)"),
    # Deliverable
    any_file("sql/*.sql", min_count=4, label="3+ business queries in sql/ (plus the example)"),
    command_succeeds(["uv", "run", "python", "src/build_report.py"], label="`src/build_report.py` runs"),
    file_exists("output/report.html", label="output/report.html generated"),
    contains_all("output/report.html", ["plotly"], label="Report contains at least one chart"),
    # Verification
    contains_at_least(
        "docs/IMPROVEMENT.md",
        ["million", "unit", "duplicate", "alive", "status", "null", "year"],
        minimum=2,
        label="2+ data issues documented in docs/IMPROVEMENT.md",
    ),
    # Documentation & security
    file_exists("docs/METHOD.md", min_lines=5, label="docs/METHOD.md"),
    any_file("docs/decisions/*.md", label="1+ decision record in docs/decisions/"),
    not_committed(".env", label=".env is not committed"),
    conventional_commits(min_count=3),
]
