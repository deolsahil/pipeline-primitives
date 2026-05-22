#!/usr/bin/env python3
"""Incrementally load JSONL records into CSV with checkpoint tracking."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def checkpoint_path(output_path: Path) -> Path:
    return output_path.with_suffix(output_path.suffix + ".checkpoint.json")


def read_checkpoint(output_path: Path) -> int:
    path = checkpoint_path(output_path)
    if not path.exists():
        return 0
    return int(json.loads(path.read_text(encoding="utf-8")).get("offset", 0))


def write_checkpoint(output_path: Path, offset: int) -> None:
    checkpoint_path(output_path).write_text(json.dumps({"offset": offset}, indent=2), encoding="utf-8")


def load_incremental(input_path: Path, output_path: Path) -> int:
    offset = read_checkpoint(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rows_written = 0
    fieldnames: list[str] | None = None

    if output_path.exists() and output_path.stat().st_size:
        with output_path.open(newline="", encoding="utf-8") as existing:
            fieldnames = csv.DictReader(existing).fieldnames

    with input_path.open("rb") as source:
        source.seek(offset)
        for raw_line in source:
            offset += len(raw_line)
            if not raw_line.strip():
                continue
            record = json.loads(raw_line.decode("utf-8"))
            if fieldnames is None:
                fieldnames = sorted(record)
                with output_path.open("a", newline="", encoding="utf-8") as target:
                    csv.DictWriter(target, fieldnames=fieldnames).writeheader()
            with output_path.open("a", newline="", encoding="utf-8") as target:
                writer = csv.DictWriter(target, fieldnames=fieldnames, extrasaction="ignore")
                writer.writerow(record)
            rows_written += 1

    write_checkpoint(output_path, offset)
    return rows_written


def main() -> None:
    parser = argparse.ArgumentParser(description="Incrementally load JSONL into CSV.")
    parser.add_argument("input_path", type=Path)
    parser.add_argument("output_path", type=Path)
    args = parser.parse_args()

    rows = load_incremental(args.input_path, args.output_path)
    print(json.dumps({"rows_written": rows, "output_path": str(args.output_path)}, indent=2))


if __name__ == "__main__":
    main()

