# Glossary

| Term | Definition | Where it appears |
|---|---|---|
| Harness | Everything added around Claude Code so it works your way: CLAUDE.md, skills, commands, agents, hooks, MCP, plugins | Framing, common intro |
| Track | One workshop path per profile: DE (One Piece), DS (Pokémon), DA (Marvel) | Framing §2 |
| Level | Beginner / Intermediate / Advanced, each with its own starting point | Framing §5 |
| Starter | Starting state of a level, copied into `workspace/` | Framing §6 |
| Definition of Done | Checklist that defines the end of a level | Framing §5 |
| Hidden defect | Data problem injected on purpose and not announced to participants | Framing §2, defects registry |
| Skill | Reusable instructions Claude loads on demand (`.claude/skills/<name>/SKILL.md`) | `.claude/skills/` |
| Hook | Command run by Claude Code on an event (PostToolUse, Stop…) | `.claude/settings.json` |
| MCP | Model Context Protocol: connects Claude to external tools (here a local ticket tracker) | Advanced level |
| ADR | Architecture Decision Record | `docs/decisions/` |
