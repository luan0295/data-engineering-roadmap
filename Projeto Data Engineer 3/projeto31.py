import pandas as pd
tabela = pd.read_csv ("Resultado.csv")
ordem = tabela.sort_values(by="valor", ascending=False)
print(ordem)