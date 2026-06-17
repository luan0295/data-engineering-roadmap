"""import pandas as pd
dados = {
"nome": ["ana","Bruno","Carlos"],
"idade": [25,30,22]
}
df = pd.DataFrame(dados)
df["idade_futura"] = df["idade"] + 10"""

"""import pandas as pd

dados = {
    "nome": ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"],
    "cidade": ["SP", "RJ", "SP", "PR", "SP"],
    "salario": [3000, 4500, 2000, 6000, 4000]
}

df = pd.DataFrame(dados)
print(
df.groupby("cidade")["salario"].agg(
["mean","max","min"])
)"""



"""order by ->"""
"""print(
df.sort_values(
by="salario",
ascending=True
)
)"""
"""menor salario (para maior, usar MAX, para avg usar mean -> 
print(df["salario"].min())"""
"""print(lean())"""
"""GROUP BY ->""" """print(df.groupby("cidade")["salario"].mean())"""
"""Contagem por cidades ->
print(df.groupby("cidade")["nome"].count())"""
import pandas as pd
clientes = pd.DataFrame({
"id_cliente": [1,2,3],
"Nome": ["Ana", "Bruno", "Carlos"]})

pedidos = pd.DataFrame ({
"id_cliente": [1,1,3],
"valor": [100, 200, 300]
})
resultado = clientes.merge(
pedidos,
on="id_cliente",
how="left")
print(resultado)