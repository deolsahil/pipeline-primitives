#!/usr/bin/env python3
"""Create a simple dependency map from SQL files."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


SOURCE_PATTERN = re.compile(r"\b(?:from|join)\s+([a-zA-Z_][\w.]*)(?:\s+|$)", re.IGNORECASE)
TARGET_PATTERN = re.compile(r"\bcreate\s+(?:or\s+replace\s+)?table\s+([a-zA-Z_][\w.]*)", re.IGNORECASE)


def parse_dependencies(sql_text: str) -> tuple[str | None, list[str]]:
    target_match = TARGET_PATTERN.search(sql_text)
    target = target_match.group(1) if target_match else None
    sources = sorted({match.group(1) for match in SOURCE_PATTERN.finditer(sql_text)})
    return target, sources


def scan_sql_directory(sql_dir: Path) -> dict[str, dict[str, list[str] | str | None]]:
    lineage = {}
    for path in sorted(sql_dir.rglob("*.sql")):
        target, sources = parse_dependencies(path.read_text(encoding="utf-8"))
        lineage[str(path)] = {"target": target, "sources": sources}
    return lineage


def to_mermaid(lineage: dict[str, dict[str, list[str] | str | None]]) -> str:
    lines = ["flowchart LR"]
    for metadata in lineage.values():
        target = metadata["target"]
        if not target:
            continue
        for source in metadata["sources"]:
            lines.append(f'  "{source}" --> "{target}"')
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Map SQL table dependencies.")
    parser.add_argument("sql_dir", type=Path)
    parser.add_argument("--format", choices=["json", "mermaid"], default="json")
    args = parser.parse_args()

    lineage = scan_sql_directory(args.sql_dir)
    if args.format == "mermaid":
        print(to_mermaid(lineage))
    else:
        print(json.dumps(lineage, indent=2))


if __name__ == "__main__":
    main()

