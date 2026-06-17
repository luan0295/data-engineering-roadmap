import pandas as pd
from sqlalchemy import create_engine

# EXTRACT
df = pd.read_csv("clientes.csv", sep=";")

# TRANSFORM
df = df[df["idade"] > 25]
df["salario_anual"] = df["salario"] * 12

# LOAD (PostgreSQL)
engine = create_engine(
    "postgresql://postgres:jodelle1@localhost:5432/data_engineering"
)

df.to_sql(
    "clientes_etl",
    engine,
    if_exists="append",
    index=False
)

print("ETL finalizado com sucesso!")