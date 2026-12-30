# ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline in Python that cleans sales data and saves it to a database.

## How it works

1. **Extract:** reads the raw sales data from `sales.csv`.
2. **Transform:** removes duplicate rows and rows with no quantity or price, then calculates the `total` of each sale.
3. **Load:** saves the clean data to the `sales` table in a PostgreSQL database. Each run replaces the whole table, so rows are never duplicated.

## Set up PostgreSQL

You need a running PostgreSQL server. Do these steps only once, on Linux.

1. Create a PostgreSQL user with the same name as your system user, so you can connect without a password:

   ```bash
   sudo -u postgres createuser --createdb "$USER"
   ```

2. Create the database:

   ```bash
   createdb sales
   ```

## How to run

You need [uv](https://docs.astral.sh/uv/), which installs the Python libraries for you:

- `pandas` reads and cleans the data.
- `sqlalchemy` and `psycopg` connect Python to PostgreSQL.

Run the pipeline:

```bash
uv run python etl.py
```

See the result:

```bash
psql sales -c "SELECT product, SUM(total) FROM sales GROUP BY product ORDER BY 2 DESC;"
```

## Use another database

By default, the pipeline connects to the local `sales` database. To use another one, set the `DATABASE_URL` environment variable:

```bash
export DATABASE_URL="postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE"
```

Never commit passwords.
