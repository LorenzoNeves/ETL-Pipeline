import os

import pandas as pd
from sqlalchemy import create_engine

# Where the database is. Set DATABASE_URL to use another one,
# and never write a password in this file.
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql+psycopg:///sales")

def extract():
    return pd.read_csv("sales.csv")

def transform(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["quantity", "price"])
    df["total"] = df["quantity"] * df["price"]
    return df

def load(df):
    engine = create_engine(DATABASE_URL)
    with engine.begin() as connection:
        df.to_sql("sales", connection, if_exists="replace", index=False)

data = extract()
data = transform(data)
load(data)
print(data)
