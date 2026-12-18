# 010 — Participant setup guide

- **Date:** 2026-12-18
- **Status:** Accepted

## Context
Setup is the biggest risk of the 1h15 session. Participants are beginners on Windows or macOS, often behind a corporate proxy. The README only gave a short summary.

## Options
1. **Short README only**: cheap, but too terse for beginners.
2. **Illustrated `SETUP.md` with real screenshots**: realistic, but screenshots go stale and depend on the author's machine.
3. **Illustrated `SETUP.md` with generated SVG terminal images**: accurate and regenerable, but non-terminal screens (browser login, installers) are not covered.

## Decision
Option 3. `SETUP.md` covers Windows and macOS (Linux in one line) and assumes v2 is the default branch (`main`). Images come from `authoring/build_setup_images.py`, and a test fails when they are stale or not referenced by the guide.

## Consequences
- When CLI output changes, update the transcripts in `authoring/build_setup_images.py` and rebuild.
- `rebuild/workshop-v2` must be merged into `main` before the session.
- Real screenshots can be added later for the non-terminal screens.
