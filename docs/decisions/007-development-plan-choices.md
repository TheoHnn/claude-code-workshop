# 007 — Development plan choices (workspace, shared steps, slides, data volume)

- **Date:** 2026-12-15
- **Status:** Accepted

## Context
Four open questions (D1–D4) in [framing/development_plan.md](../../framing/development_plan.md) had to be settled before Phase 0.

## Options
- D1 workspace: outside the repo vs inside (`workspace/` + deny rules).
- D2 shared Beginner steps: common template + track variants vs one hand-written file per track.
- D3 slides: content + generated `.pptx` vs content only.
- D4 data volume: as proposed / smaller / bigger.

## Decision
- D1: workspace **outside the repo**, `~/claude-workshop/<track>-<level>/`, created by `workshop.py start`.
- D2: **common template + track variants**, assembled by a build script into one file per step.
- D3: slides written, generated (python-pptx) **and styled** by Claude, reusing the theme (colours, fonts, layouts) of the owner's eXalt Value PowerPoint. Theme only; its content is personal and must not be copied.
- D4: DE ~5–20 k rows, DS ~800 Pokémon / 50 k battles, DA ~16 k characters, runtime < 10 s.

## Consequences
- `workshop.py` must handle home-directory paths on Windows/macOS/Linux; solutions stay out of Claude's reach without extra rules.
- Step sources (templates) and step outputs (built files) are separate; a build step is needed before a release.
- Phase 4 needs `python-pptx` and read access to the reference PowerPoint at build time (path not stored in the public repo).
