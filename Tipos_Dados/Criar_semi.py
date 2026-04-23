#Dados Semi Estruturados
#JSON

#python -m pip install pandas
#python -m pip install openpyxl

import pandas as pd

#Estrutura de dicionário
dados_json = {
    "Nome": ["Ana", "Carlos", "Jéssica", "Rodrigo", "Pedro"],
    "Idade" : [12, 35, 15, 33, 42],
    "Cidade" : ["Amapá", "Santo André", "Tancamandapio", "Acapulco", "São Bernardo"]
    }

df_json = pd.DataFrame(dados_json)

df_json.to_json("Dados_Semi.json", orient="records", lines=False)
