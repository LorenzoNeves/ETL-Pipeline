# ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline in Python that cleans sales data and saves it to a database.

## How it works

1. **Extract:** reads the raw sales data from `sales.csv`.
2. **Transform:** removes duplicate rows and rows with no quantity or price, then calculates the `total` of each sale.
3. **Load:** saves the clean data to the `sales` table in a PostgreSQL database.

## How to run

You need [uv](https://docs.astral.sh/uv/) and a running PostgreSQL server, with a user that has the same name as your system user.

Create the database (only once):

```bash
createdb sales
```

Run the pipeline:

```bash
uv run python etl.py
```

See the result:

```bash
psql sales -c "SELECT * FROM sales LIMIT 5;"
```

To use another database, set the `DATABASE_URL` environment variable. Never commit passwords.
