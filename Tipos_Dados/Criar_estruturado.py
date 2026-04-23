#Dados Estruturados
#Criar Dados Estruturados

#python -m pip install pandas
#python -m pip install openpyxl

import pandas as pd

#Estrutura de dicionário
dados_planilha = {
    "Nome": ["Ana", "Carlos", "Jéssica", "Rodrigo", "Pedro"],
    "Idade" : [12, 35, 15, 33, 42],
    "Cidade" : ["Amapá", "Santo André", "Tancamandapio", "Acapulco", "São Bernardo"]
    }


df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)

#Criar Arquivo em Excel - Dados estruturados
with pd.ExcelWriter("Dados_Estruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False)