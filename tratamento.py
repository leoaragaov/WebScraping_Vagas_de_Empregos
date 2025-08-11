import pandas as pd

# Lê o CSV gerado
df = pd.read_csv('vagas_emails.csv')

# Define lista de palavras-chave
palavras_chave = ['administrativo', 'adm', 'financeiro']

# Cria uma máscara que verifica se o título contém **qualquer** dessas palavras (case-insensitive)
filtro = df['Vaga'].str.lower().apply(
    lambda texto: any(palavra in texto for palavra in palavras_chave)
)

df_filtrado = df[filtro]

# Salva o resultado em CSV
df_filtrado.to_csv('vagas_filtradas.csv', index=False, encoding='utf-8')

print(f"Foram encontradas {len(df_filtrado)} vagas que contêm qualquer uma das palavras-chave {palavras_chave}.")
print("Arquivo salvo como 'vagas_filtradas.csv'")
