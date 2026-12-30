# ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline in Python that cleans sales data and saves it to a database.

## How it works

1. **Extract:** reads the raw sales data from `sales.csv`.
2. **Transform:** removes duplicate rows and rows with no quantity or price, then calculates the `total` of each sale.
3. **Load:** saves the clean data to the `sales` table in a SQLite database, `sales.db`.

## How to run

You need [uv](https://docs.astral.sh/uv/) installed.

```bash
uv run python etl.py
```

This creates `sales.db` and prints the clean data.
