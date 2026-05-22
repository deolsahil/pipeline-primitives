# SQL Dependency Map

Scans SQL files and maps table dependencies from `FROM` and `JOIN` clauses. Output can be JSON or Mermaid flowchart syntax.

Run:

```bash
python3 projects/sql_dependency_map/sql_dependency_map.py sql
python3 projects/sql_dependency_map/sql_dependency_map.py sql --format mermaid
```

