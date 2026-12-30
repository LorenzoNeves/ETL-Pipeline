import sqlite3
import pandas as pd

def extract():
    return pd.read_csv("sales.csv")

def transform(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["quantity", "price"])
    df["total"] = df["quantity"] * df["price"]
    return df

def load(df):
    connection = sqlite3.connect("sales.db")
    df.to_sql("sales", connection, if_exists="replace", index=False)
    connection.close()

data = extract()
data = transform(data)
load(data)
print(data)
