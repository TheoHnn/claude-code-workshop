"""Build the terminal illustrations of the participant setup guide (SETUP.md).

Each image is a fake terminal window rendered as SVG from a scripted transcript.
Transcripts reproduce the real output of the commands (captured on Windows),
with personal paths anonymised to ``C:\\Users\\you``. Update them here when the
CLI output changes, then rebuild.

Colouring rules (per line):

* ``PS <path>> <command>``  → grey prompt + bold white command
* lines starting with ✓ / ✗ / ! / →  → green / red / yellow / cyan symbol
* ``# comment``             → dimmed

Usage:
    uv run --no-sync python -m authoring.build_setup_images            # build
    uv run --no-sync python -m authoring.build_setup_images --check    # fail if outputs are stale
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = REPO_ROOT / "assets" / "setup"

FONT_SIZE = 14
CHAR_WIDTH = 8.45
LINE_HEIGHT = 21
PADDING_X = 18
TITLE_BAR_HEIGHT = 34
MIN_COLUMNS = 60

BACKGROUND = "#1e1e2e"
TITLE_BAR = "#2b2b3c"
TEXT = "#cdd6f4"
DIM = "#7f849c"
PROMPT = "#89b4fa"
COMMAND = "#ffffff"
SYMBOL_COLOURS = {"✓": "#a6e3a1", "✗": "#f38ba8", "!": "#f9e2af", "→": "#89dceb"}

REPO = r"C:\Users\you\dev\claude-code-workshop"
HOME = r"C:\Users\you"
WORKSPACE = r"C:\Users\you\claude-workshop\de_one_piece-beginner"


@dataclass(frozen=True)
class TerminalImage:
    """One terminal illustration.

    Attributes:
        name: Output file stem.
        title: Window title.
        lines: Transcript, one string per line.
    """

    name: str
    title: str
    lines: tuple[str, ...]


def _prompt(path: str, command: str) -> str:
    return f"PS {path}> {command}"


IMAGES: tuple[TerminalImage, ...] = (
    TerminalImage(
        "01-check-tools",
        "PowerShell — check the 3 tools",
        (
            _prompt(HOME, "git --version"),
            "git version 2.49.0.windows.1",
            _prompt(HOME, "uv --version"),
            "uv 0.13.15 (4beab0863 2026-12-12 x86_64-pc-windows-msvc)",
            _prompt(HOME, "claude --version"),
            "2.1.325 (Claude Code)",
        ),
    ),
    TerminalImage(
        "02-clone",
        "PowerShell — download the workshop",
        (
            _prompt(HOME, "mkdir dev"),
            _prompt(HOME, "cd dev"),
            _prompt(HOME + r"\dev", "git clone https://github.com/TheoHnn/claude-code-workshop.git"),
            "Cloning into 'claude-code-workshop'...",
            "remote: Enumerating objects: 1342, done.",
            "Receiving objects: 100% (1342/1342), 2.10 MiB | 8.40 MiB/s, done.",
            "Resolving deltas: 100% (512/512), done.",
            _prompt(HOME + r"\dev", "cd claude-code-workshop"),
            _prompt(REPO, ""),
        ),
    ),
    TerminalImage(
        "03-doctor-ok",
        "PowerShell — doctor: everything is green",
        (
            _prompt(REPO, "uv run workshop.py doctor"),
            "Using CPython 3.12.10",
            "Creating virtual environment at: .venv",
            "✓ Python >= 3.12: 3.12.10",
            "✓ git: git version 2.49.0.windows.1",
            "✓ git identity: Ada Lovelace <ada@example.com>",
            "✓ uv: uv 0.13.15 (4beab0863 2026-12-12 x86_64-pc-windows-msvc)",
            "✓ Claude Code: 2.1.325 (Claude Code)",
            rf"✓ workspace folder writable: {HOME}\claude-workshop",
            "✓ network (uv → PyPI): OK",
            "",
            "Ready for the workshop!",
        ),
    ),
    TerminalImage(
        "04-doctor-ko",
        "PowerShell — doctor: something to fix",
        (
            _prompt(REPO, "uv run workshop.py doctor"),
            "✓ Python >= 3.12: 3.12.10",
            "✓ git: git version 2.49.0.windows.1",
            "✗ git identity: user.name / user.email not set",
            '    → git config --global user.name "Your Name" && git config --global user.email "you@example.com"',
            "✓ uv: uv 0.13.15 (4beab0863 2026-12-12 x86_64-pc-windows-msvc)",
            "✗ Claude Code: not found",
            "    → Install Claude Code: https://docs.claude.com/en/docs/claude-code/setup then run `claude` once"
            " to log in.",
            rf"✓ workspace folder writable: {HOME}\claude-workshop",
            "! network (uv → PyPI): works only with system certificates (corporate proxy)",
            "    → Nothing to do for `workshop.py start` (it retries automatically). For manual commands, add"
            " --system-certs: `uv sync --system-certs`.",
            "",
            "2 blocking issue(s).",
        ),
    ),
    TerminalImage(
        "05-tracks",
        "PowerShell — list the tracks",
        (
            _prompt(REPO, "uv run workshop.py tracks"),
            "da   Data Analyst     Marvel — MCU Report",
            "     levels: beginner, intermediate (soon), advanced (soon)",
            "de   Data Engineer    One Piece — Marine Intelligence Pipeline",
            "     levels: beginner, intermediate (soon), advanced (soon)",
            "ds   Data Scientist   Pokémon — Battle Predictor",
            "     levels: beginner, intermediate (soon), advanced (soon)",
        ),
    ),
    TerminalImage(
        "06-start",
        "PowerShell (terminal 1, workshop repo) — create your project",
        (
            _prompt(REPO, "uv run workshop.py start --track de --level beginner"),
            f"✓ Workspace ready: {WORKSPACE}",
            "→ Installing project dependencies (uv sync)...",
            "  ✓ Dependencies installed.",
            "",
            "Next:",
            f'  1. cd "{WORKSPACE}"',
            "  2. claude",
            "  3. Open the first step: tracks/de_one_piece/steps/beginner/01-first-contact.md",
        ),
    ),
    TerminalImage(
        "07-open-claude",
        "PowerShell (terminal 2, your project) — open Claude Code",
        (
            "# A NEW terminal window. Copy the cd line printed by `start`:",
            _prompt(HOME, f'cd "{WORKSPACE}"'),
            _prompt(WORKSPACE, "claude"),
        ),
    ),
    TerminalImage(
        "08-status",
        "PowerShell (terminal 1, workshop repo) — where am I?",
        (
            _prompt(REPO, "uv run workshop.py status"),
            "Track     : Data Engineer — One Piece — Marine Intelligence Pipeline",
            "Level     : beginner",
            f"Workspace : {WORKSPACE}",
            "",
            "Steps:",
            "  tracks/de_one_piece/steps/beginner/01-first-contact.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/02-prompting.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/03-build-context.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/04-manage-context.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/05-plan-and-execute.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/06-verify.md  (solution available)",
            "  tracks/de_one_piece/steps/beginner/07-document-and-secure.md  (solution available)",
        ),
    ),
)


def _span(content: str, colour: str, bold: bool = False) -> str:
    weight = ' font-weight="bold"' if bold else ""
    return f'<tspan fill="{colour}"{weight}>{escape(content)}</tspan>'


def _line_spans(line: str) -> list[str]:
    """Coloured segments of one transcript line."""
    if line.startswith("PS ") and ">" in line:
        prompt_end = line.index(">") + 1
        prompt, command = line[:prompt_end], line[prompt_end:]
        return [_span(prompt, PROMPT)] + ([_span(command, COMMAND, bold=True)] if command else [])
    if line.startswith("#"):
        return [_span(line, DIM)]
    stripped = line.lstrip()
    if stripped[:1] in SYMBOL_COLOURS:
        indent = line[: len(line) - len(stripped)]
        spans = [_span(indent, TEXT)] if indent else []
        spans.append(_span(stripped[0], SYMBOL_COLOURS[stripped[0]], bold=True))
        return spans + ([_span(stripped[1:], TEXT)] if stripped[1:] else [])
    return [_span(line, TEXT)]


def _render_line(line: str, y: int) -> list[str]:
    """SVG text element for one transcript line (none for an empty line)."""
    if not line:
        return []
    spans = "".join(_line_spans(line))
    return [f'<text x="{PADDING_X}" y="{y}" xml:space="preserve">{spans}</text>']


def render_svg(image: TerminalImage) -> str:
    """Render a terminal window as an SVG document."""
    columns = max(MIN_COLUMNS, *(len(line) for line in image.lines))
    width = int(PADDING_X * 2 + columns * CHAR_WIDTH)
    height = TITLE_BAR_HEIGHT + 16 + LINE_HEIGHT * len(image.lines) + 12
    elements = [
        f'<rect width="{width}" height="{height}" rx="10" fill="{BACKGROUND}"/>',
        f'<path d="M0 10 a10 10 0 0 1 10 -10 H{width - 10} a10 10 0 0 1 10 10 V{TITLE_BAR_HEIGHT} H0 Z" '
        f'fill="{TITLE_BAR}"/>',
        '<circle cx="20" cy="17" r="6" fill="#f38ba8"/>',
        '<circle cx="40" cy="17" r="6" fill="#f9e2af"/>',
        '<circle cx="60" cy="17" r="6" fill="#a6e3a1"/>',
        f'<text x="{width / 2:.0f}" y="22" fill="{DIM}" text-anchor="middle" font-size="13">'
        f"{escape(image.title)}</text>",
    ]
    for index, line in enumerate(image.lines):
        y = TITLE_BAR_HEIGHT + 16 + LINE_HEIGHT * index + FONT_SIZE - 2
        elements.extend(_render_line(line, y))
    body = "\n  ".join(elements)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Cascadia Mono, Consolas, Menlo, monospace" '
        f'font-size="{FONT_SIZE}" role="img" aria-label="{escape(image.title)}">\n'
        f"  <title>{escape(image.title)}</title>\n  {body}\n</svg>\n"
    )


def build_all() -> dict[Path, str]:
    """Render every image, keyed by output path."""
    return {OUTPUT_DIR / f"{image.name}.svg": render_svg(image) for image in IMAGES}


def main(argv: list[str] | None = None) -> int:
    """Build (or check) the setup guide images."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if images are stale")
    args = parser.parse_args(argv)

    outputs = build_all()
    if args.check:
        stale = [path for path, svg in outputs.items()
                 if not path.exists() or path.read_text(encoding="utf-8") != svg]
        for path in stale:
            print(f"stale: {path.relative_to(REPO_ROOT).as_posix()}")
        return 1 if stale else 0

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for path, svg in outputs.items():
        path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(REPO_ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
