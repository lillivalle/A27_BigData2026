#import pandas, numpy, matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

# Obter os dados do arquivo
#lesao_corp_dolosa
#lesao_corp_morte
#munic
#regiao

try:
    print('Obtendo os dados...')

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

# Delimitando as variáveis
    df_lesoes = df_ocorrencias[['cisp','lesao_corp_dolosa','lesao_corp_morte']]

# Agrupar por cisp
    df_lesoes = df_lesoes.groupby('cisp', as_index=False)[['lesao_corp_dolosa', 'lesao_corp_morte']].sum()

    print(df_lesoes)
    print('\nDados obtidos com sucesso!')

except Exception as e:
    print(f'Erro ao obter dados... {e}')