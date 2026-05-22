#!/usr/bin/env python3
"""Profile CSV data quality with no external dependencies."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable


NULL_MARKERS = {"", "null", "none", "na", "n/a"}


def is_null(value: str) -> bool:
    return value.strip().lower() in NULL_MARKERS


def infer_type(values: Iterable[str]) -> str:
    non_null = [value.strip() for value in values if not is_null(value)]
    if not non_null:
        return "empty"

    checks = [
        ("integer", lambda item: int(item)),
        ("float", lambda item: float(item)),
        ("datetime", lambda item: datetime.fromisoformat(item.replace("Z", "+00:00"))),
    ]
    for label, parser in checks:
        try:
            for value in non_null:
                parser(value)
            return label
        except ValueError:
            continue
    return "string"


def profile_csv(path: Path, top_n: int = 5) -> dict:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = reader.fieldnames or []
        values_by_column: dict[str, list[str]] = defaultdict(list)
        row_count = 0

        for row in reader:
            row_count += 1
            for column in columns:
                values_by_column[column].append(row.get(column, ""))

    column_profiles = {}
    for column in columns:
        values = values_by_column[column]
        non_null_values = [value for value in values if not is_null(value)]
        counts = Counter(non_null_values)
        column_profiles[column] = {
            "null_count": row_count - len(non_null_values),
            "null_pct": round((row_count - len(non_null_values)) / row_count, 4) if row_count else 0,
            "distinct_count": len(counts),
            "unique_ratio": round(len(counts) / len(non_null_values), 4) if non_null_values else 0,
            "inferred_type": infer_type(values),
            "top_values": counts.most_common(top_n),
        }

    return {
        "file": str(path),
        "row_count": row_count,
        "column_count": len(columns),
        "columns": column_profiles,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Profile a CSV file for basic data quality signals.")
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--top-n", type=int, default=5)
    args = parser.parse_args()

    print(json.dumps(profile_csv(args.csv_path, args.top_n), indent=2))


if __name__ == "__main__":
    main()

