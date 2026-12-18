# 001 — Workshop framing: 3 tracks × 3 independent levels, English, standalone

- **Date:** 2026-12-15
- **Status:** Accepted

## Context
~15 data profiles with almost no Claude Code experience, one 1h15 in-person session. Goal: show the full power of Claude Code (context, prompting, commands, skills, agents, hooks, MCP, plugins) and make the knowledge reusable afterwards.

## Options
1. **One shared project for everyone** — simple, but less engaging and not adapted to each profile.
2. **One track per profile, single linear path** — engaging, but too long for 1h15 and boring for advanced users.
3. **One track per profile × 3 independent levels** — everyone picks their level; content longer than the session, the rest is done at home.

## Decision
Option 3. Tracks: DE One Piece (dbt + DuckDB), DS Pokémon (scikit-learn + Streamlit), DA Marvel (DuckDB SQL + HTML report). PM track dropped. Everything in English, standalone local setup (no GitHub account), public repo. Details: [framing/workshop_plan.md](../../framing/workshop_plan.md).

## Consequences
- Each level needs its own starter, solutions and checks → 9 combinations to build and maintain.
- Real datasets kept, with injected defects tracked in a defects registry.
- Designed with Opus, tested with Sonnet.
