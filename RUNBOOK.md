# Runbook

This runbook explains what Pipeline Primitives contains, how to run each project, and how to verify the code.

## Purpose

Pipeline Primitives is a compact data engineering portfolio. It focuses on practical patterns that appear in real data work:

- profiling raw CSV files before ingestion
- loading append-only event files incrementally
- documenting SQL pipeline dependencies

All projects use only the Python standard library so they are easy to run on a fresh machine.

## Requirements

- Python 3.10 or newer
- Git

No package installation is required.

## Repository Layout

```text
data/raw/                         sample input files
data/warehouse/                   generated local outputs, ignored by git
projects/csv_quality_profiler/    CSV profiling utility
projects/incremental_file_loader/ checkpointed JSONL ingestion utility
projects/sql_dependency_map/      SQL lineage utility
sql/                              sample SQL models
tests/                            unit tests
```

## Project 1: CSV Quality Profiler

Profiles nulls, inferred data types, distinct counts, uniqueness ratios, and common values.

```bash
python3 projects/csv_quality_profiler/profiler.py data/raw/customers.csv
```

Useful when reviewing a new file before loading it into a warehouse.

## Project 2: Incremental File Loader

Reads newline-delimited JSON and appends only new records to a CSV output. The loader stores the last processed byte offset in a checkpoint file.

```bash
python3 projects/incremental_file_loader/incremental_loader.py data/raw/events.jsonl data/warehouse/events.csv
```

Run the command again to confirm idempotency. The second run should write zero rows unless the input file has new lines.

## Project 3: SQL Dependency Map

Scans SQL files and extracts dependencies from `FROM` and `JOIN` clauses.

JSON output:

```bash
python3 projects/sql_dependency_map/sql_dependency_map.py sql
```

Mermaid output:

```bash
python3 projects/sql_dependency_map/sql_dependency_map.py sql --format mermaid
```

The Mermaid output can be pasted into GitHub Markdown to visualize lineage.

## Test

Run all tests:

```bash
python3 -m unittest discover -s tests
```

Expected result:

```text
Ran 4 tests
OK
```

## Development Workflow

1. Pick a small improvement from `PROJECT_IDEAS.md`.
2. Add or update a focused test.
3. Make the smallest useful code change.
4. Run the full test suite.
5. Commit with a clear message.

## Generated Files

`data/warehouse/` is for local demo output. Generated CSV files and checkpoints are ignored by git, while `data/warehouse/.gitkeep` keeps the folder visible in the repository.
