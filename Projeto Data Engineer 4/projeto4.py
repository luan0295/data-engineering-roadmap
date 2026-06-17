import pandas as pd
from sqlalchemy import create_engine

# EXTRACT
clientes = pd.read_csv("projeto4.csv", sep=";")

# LOAD (PostgreSQL)
engine = create_engine(
    "postgresql://postgres:jodelle1@localhost:5432/projetopandas"
)

clientes.to_sql(
    "clientes_importados",
    engine,
    if_exists="append",
    index=False
)

print("ETL finalizado com sucesso!")