#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path


def count_sources(text: str) -> int:
    return sum(1 for line in text.splitlines() if "http://" in line or "https://" in line)


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: merge_research.py <skill_dir>")
        return 1

    skill_dir = Path(sys.argv[1]).expanduser().resolve()
    research_dir = skill_dir / "references" / "research"
    files = sorted(research_dir.glob("[0-9][0-9]-*.md"))
    if not files:
        print("No research files found.")
        return 1

    print("| File | Lines | Source Links |")
    print("|------|------:|-------------:|")
    for path in files:
        text = path.read_text()
        lines = len(text.splitlines())
        links = count_sources(text)
        print(f"| {path.name} | {lines} | {links} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
