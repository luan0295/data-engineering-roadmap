import pandas as pd
clientes = pd.read_csv("clientes.csv", sep=";")
pedidos = pd.read_csv ("pedidos.csv", sep=";")
"""print(clientes)
print(pedidos)"""
resultado = clientes.merge(
pedidos,
on="id_cliente",
how="inner")
print(resultado)
"""resultado.to_csv(
"Resultado.csv", index=False)"""