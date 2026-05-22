# Fresh Data Engineering Project Ideas

These are intentionally short and practical, so they can be built as steady, credible GitHub activity.

1. Add anomaly flags to `csv_quality_profiler`
   - Flag columns with high null percentages, low cardinality, or duplicate-heavy values.

2. Add partitioned output to `incremental_file_loader`
   - Write events by `event_date=YYYY-MM-DD` folders based on `occurred_at`.

3. Add model-level lineage to `sql_dependency_map`
   - Emit a combined dependency graph across many SQL files.

4. Add a small data contract checker
   - Validate required columns, type expectations, and accepted value lists from a YAML or JSON contract.

5. Add a freshness monitor
   - Check whether input files or tables have been updated within an expected SLA.

