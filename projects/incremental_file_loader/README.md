# Incremental File Loader

Loads newline-delimited JSON events into a CSV file while tracking a checkpoint. Re-running the loader only appends records after the last processed byte offset.

Run:

```bash
python3 projects/incremental_file_loader/incremental_loader.py data/raw/events.jsonl data/warehouse/events.csv
```

