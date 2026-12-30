import sqlite3
import pandas as pd

def extrair():
    return pd.read_csv("vendas.csv")

def transformar(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["quantidade", "preco"])
    df["total"] = df["quantidade"] * df["preco"]
    return df

def carregar(df):
    conexao = sqlite3.connect("vendas.db")
    df.to_sql("vendas", conexao, if_exists="replace", index=False)
    conexao.close()

dados = extrair()
dados = transformar(dados)
carregar(dados)
print(dados)