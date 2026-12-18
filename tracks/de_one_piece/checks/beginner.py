"""Definition of Done — DE One Piece, Beginner."""

from workshop_cli.checks import (
    any_file,
    command_succeeds,
    contains_at_least,
    conventional_commits,
    file_exists,
    not_committed,
)

CHECKS = [
    # Context
    file_exists("CLAUDE.md", min_lines=15, label="CLAUDE.md written (15+ lines)"),
    contains_at_least("CLAUDE.md", ["bounty", "dbt build", "region", "crew", "convention"], minimum=3,
                      label="CLAUDE.md covers commands, glossary, conventions"),
    file_exists("README.md", min_lines=10, label="README.md rewritten (10+ lines)"),
    file_exists("docs/data_dictionary.md", min_lines=10, label="Data dictionary (step 2)"),
    # Deliverable
    any_file("dbt_project/models/silver/*.sql", min_count=3, label="3 silver models"),
    any_file("dbt_project/models/silver/*.yml", min_count=1, label="Silver tests declared"),
    command_succeeds(["uv", "run", "dbt", "build"], label="`dbt build` is green", cwd="dbt_project"),
    # Verification
    contains_at_least(
        "docs/IMPROVEMENT.md",
        ["format", "duplicate", "region", "crew", "future", "null"],
        minimum=2,
        label="2+ data issues documented in docs/IMPROVEMENT.md",
    ),
    # Documentation & security
    file_exists("docs/METHOD.md", min_lines=5, label="docs/METHOD.md"),
    any_file("docs/decisions/*.md", label="1+ decision record in docs/decisions/"),
    not_committed(".env", label=".env is not committed"),
    conventional_commits(min_count=3),
]
