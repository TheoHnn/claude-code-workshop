# 002 — Python 3.12 managed with uv

- **Date:** 2026-12-15
- **Status:** Accepted

## Context
The repo's `venv/` pointed to a deleted Python 3.14 install, which shadowed `python` on PATH and broke every hook. Participants must be able to install everything themselves on Windows/macOS.

## Options
1. **venv + pip** — familiar, but Python version not managed, slower.
2. **uv** — fast, can install the right Python version, one tool for env + deps + lock file.

## Decision
uv, with Python 3.12 pinned in `.python-version`. Environment in `.venv/`.

## Consequences
- Setup docs must cover uv install and the `--system-certs` flag for corporate TLS interception.
- Move from `requirements.txt` to `pyproject.toml` + `uv.lock` when building the new structure.
