# Projeto de Busca e Filtragem de Vagas - AdvanceRh

Este projeto automatiza a busca de vagas de emprego no site AdvanceRh, realiza o filtro das vagas com base em palavras-chave definidas, e gera uma planilha Excel com o nome e e-mail das vagas filtradas.

## Funcionalidades

1. **Busca de vagas:**  
   - Coleta as vagas disponíveis no site AdvanceRh.  
   - Salva os dados coletados em um arquivo CSV.

2. **Filtro de vagas:**  
   - Filtra as vagas do arquivo CSV com base em palavras-chave definidas pelo usuário.  
   - Gera um arquivo CSV com as vagas filtradas.

3. **Geração de planilha Excel:**  
   - A partir do CSV filtrado, gera uma planilha Excel contendo o nome das vagas e os e-mails para contato.

## Como usar

1. Execute o script de busca para coletar as vagas e gerar o arquivo `vagas.csv`.  
2. Execute o script de filtro para filtrar as vagas e gerar o arquivo `vagas_filtradas.csv`.  
3. Execute o script para gerar a planilha Excel a partir do arquivo `vagas_filtradas.csv`.

## Requisitos

- Python 3.x  
- Bibliotecas Python: PlayWright, pandas, requests, openpyxl, entre outras que o projeto utilizar.

## Configuração

- Defina suas palavras-chave no script de filtro, para ajustar o critério de busca.  
- Ajuste os caminhos dos arquivos se necessário.

## Estrutura dos arquivos

- `buscar_vagas.py` — Script que busca as vagas no site AdvanceRh e gera o CSV.  
- `filtrar_vagas.py` — Script que filtra as vagas com base nas palavras-chave.  
- `gerar_planilha.py` — Script que gera a planilha Excel a partir das vagas filtradas.

## Contato

Para dúvidas ou sugestões, entre em contato comigo.

---

*Este projeto é um exemplo de automação para facilitar a busca por vagas e organização dos dados para contato.*  
