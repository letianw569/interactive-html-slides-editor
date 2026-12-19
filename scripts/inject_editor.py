#!/usr/bin/env python3
"""
Idempotently inject (or update) the Editable HTML Slides Live Edit Mode
into one or more single-file HTML presentations.

Usage:
    python inject_editor.py path/to/index.html [other.html ...]
"""
from __future__ import annotations

import datetime
import pathlib
import re
import sys

START_MARKER = "<!-- ES-EDITOR:START -->"
END_MARKER = "<!-- ES-EDITOR:END -->"
SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
SNIPPET_PATH = SCRIPT_DIR.parent / "assets" / "editor-snippet.html"


def inject_into_file(target: pathlib.Path, snippet: str) -> str:
    html = target.read_text(encoding="utf-8")
    rev = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    # Ensure or update <meta name="es-rev" content="..."> in <head>
    meta_tag = f'<meta name="es-rev" content="{rev}" />'
    if re.search(r'<meta\s+name=["\']es-rev["\'][^>]*>', html, flags=re.IGNORECASE):
        html = re.sub(
            r'<meta\s+name=["\']es-rev["\'][^>]*>',
            meta_tag,
            html,
            count=1,
            flags=re.IGNORECASE,
        )
    elif re.search(r"</head>", html, flags=re.IGNORECASE):
        html = re.sub(
            r"</head>",
            f"  {meta_tag}\n</head>",
            html,
            count=1,
            flags=re.IGNORECASE,
        )

    # Replace existing injected block if present, else insert before </body>
    if START_MARKER in html and END_MARKER in html:
        pattern = re.compile(
            re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
            flags=re.DOTALL,
        )
        html = pattern.sub(lambda _: snippet, html, count=1)
        action = "Updated"
    elif re.search(r"</body>", html, flags=re.IGNORECASE):
        html = re.sub(
            r"</body>",
            lambda _: snippet + "\n</body>",
            html,
            count=1,
            flags=re.IGNORECASE,
        )
        action = "Injected"
    else:
        raise ValueError(f"Could not find </body> tag in {target}")

    target.write_text(html, encoding="utf-8")
    return action


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python inject_editor.py <file1.html> [file2.html ...]")
        return 1

    snippet = SNIPPET_PATH.read_text(encoding="utf-8").strip()
    for raw in argv[1:]:
        path = pathlib.Path(raw).resolve()
        if not path.exists():
            print(f"ERROR: File not found: {path}")
            return 1
        action = inject_into_file(path, snippet)
        print(f"{action} Live Edit Mode in {path} ({path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
