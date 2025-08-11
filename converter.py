import pandas as pd
import openpyxl

# Ler o CSV gerado
df = pd.read_csv('vagas_filtradas.csv')

# Salvar em Excel
df.to_excel('vagas_adm.xlsx', index=False)

print("Arquivo Excel criado com sucesso: vagas_adm.xlsx")

