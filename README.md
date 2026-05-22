# Pipeline Primitives

Small, practical data engineering utilities that are easy to run, inspect, and extend. Each project solves a real workflow problem without heavy dependencies.

## Projects

| Project | What it does | Why it is useful |
| --- | --- | --- |
| `csv_quality_profiler` | Profiles CSV files for nulls, uniqueness, inferred types, and common values | Quick first-pass data quality checks before loading a dataset |
| `incremental_file_loader` | Loads JSONL files into partitioned CSV output with checkpoint tracking | Demonstrates idempotent batch ingestion patterns |
| `sql_dependency_map` | Extracts table dependencies from SQL files and emits JSON or Mermaid | Helps document pipeline lineage from plain SQL |

## Quick Start

```bash
python3 projects/csv_quality_profiler/profiler.py data/raw/customers.csv
python3 projects/incremental_file_loader/incremental_loader.py data/raw/events.jsonl data/warehouse/events.csv
python3 projects/sql_dependency_map/sql_dependency_map.py sql --format mermaid
python3 -m unittest discover -s tests
```

For the full operating guide, see `RUNBOOK.md`.

## Repo Principles

- Standard-library Python only.
- Tiny sample datasets included.
- Tests cover the core behavior.
- No generated build artifacts checked in.
