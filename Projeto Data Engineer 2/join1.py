import pandas as pd

clientes = pd.read_csv("clientes.csv", sep=";")
produtos = pd.read_csv("produtos.csv", sep=";")
pedidos = pd.read_csv("pedidos.csv", sep=";")
pedidos_clientes = pedidos.merge(
    clientes,
    on="id_cliente",
    how="inner"
)
df_final = pedidos_clientes.merge(
    produtos,
    on="id_produto",
    how="inner"
)
df_final["valor_total"] = (
    df_final["preco"] *
    df_final["quantidade"]
)
df_final = df_final[
    ["nome", "produto", "quantidade", "valor_total"]
]
print(df_final)