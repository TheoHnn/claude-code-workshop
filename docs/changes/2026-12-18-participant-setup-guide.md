# 2026-12-18 — Participant setup guide

- **Type:** docs
- **Scope:** setup
- **Related:** [decision 010](../decisions/010-participant-setup-guide.md), [IMPROVEMENT #1, #11–13](../IMPROVEMENT.md)

## What
- `SETUP.md`: step-by-step, illustrated setup guide for participants. Part A covers installing git, uv and Claude Code, logging in and setting the git identity. Part B covers the clone and `doctor`. Part C covers what to do on the day: `tracks`, `start`, opening Claude Code in a second terminal, and finding the first step. It ends with useful commands and a troubleshooting table.
- `authoring/build_setup_images.py`: renders 8 SVG terminal windows in `assets/setup/` from scripted transcripts of the real CLI output, with paths anonymised to `C:\Users\you`. A `--check` mode reports stale images.
- `README.md`: section 1 links to `SETUP.md`.
- `tests/test_setup_guide.py`: checks that the images are up to date and are valid SVG, and that the guide references exactly the generated images.

## Why
- The owner identified setup as the biggest risk of the session, because participants have barely used a terminal or Claude Code.
- The README summary was too short for beginners. It did not explain the proxy (`--system-certs`), the "open a new terminal after install" pitfall or the two-terminal workflow.

## Choices made
| Choice | Alternatives considered | Reason |
|---|---|---|
| Generated SVG terminal images | Real screenshots only; mixed with a capture checklist | Owner's choice: accurate, sharp, and regenerated when the CLI output changes |
| Windows + macOS sections, Linux as one line | Windows only; all 3 OS | Owner's choice |
| Plain `git clone` (assumes v2 is merged into `main`) | `git clone -b rebuild/workshop-v2` | Owner's choice: simplest for participants. The merge is tracked as a next step |
| PowerShell on Windows | Git Bash | Default terminal, and the official uv and Claude Code installers target it |
| Two-terminal workflow made explicit | A single terminal with `cd` back and forth | Avoids running `workshop.py` from the project folder or `claude` from the repo |

## Files touched
- `SETUP.md`, `README.md`
- `CLAUDE.md`: adds the `authoring.build_setup_images` command to the Commands section, so authors know how to rebuild the images
- `authoring/build_setup_images.py`, `assets/setup/*.svg`
- `tests/test_setup_guide.py`

## Verification
- Transcripts come from real runs of `doctor`, `tracks`, `start` and `status` (temporary `CLAUDE_WORKSHOP_HOME`) on Windows.
- `uv run --system-certs workshop.py --help` works, which confirms the proxy workaround syntax.
- Images were rendered with headless Edge and checked visually.
- `pytest`: 29 passed; `ruff check`: clean.

## Follow-ups
- Merge `rebuild/workshop-v2` into `main` before the session (IMPROVEMENT #11).
- Optional real screenshots of the browser login, the trust prompt and the installers (#12).
- Owner dry run on a clean Windows machine and a Mac (#13).
