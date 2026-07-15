# https://www.ispdados.rj.gov.br/estatistica.html
# Relação entre as ocorrências de lesão corporal dolosa e as lesões corporais seguidas de morte, por delegacias (CISPs).  

#Observar se há indícios de que o aumento nas lesões dolosas está associado ao aumento dos casos fatais, pode ajudar em ações preventivas nas regiões mais críticas. 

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

# Calculando Correlação entre roubos e recuperações de veículos

try:
    print('\nCalculando Correlação entre lesão corporal dolosa e lesão corporal seguida de morte...')

    #Calcular a correlação
    correlacao = np.corrcoef(df_lesoes['lesao_corp_dolosa'], df_lesoes['lesao_corp_morte'])[0,1]

    print(f'Correlação entre lesão corporal dolosa e lesão corporal seguida de morte: {correlacao}')

    #import matplotlib.pyplot as plt
    #Criar um gráfico de dispersão

    plt.scatter(df_lesoes['lesao_corp_dolosa'], df_lesoes['lesao_corp_morte'])
    plt.title('Correlação entre lesão corporal dolosa e lesão corporal seguida de morte')
    plt.xlabel('Lesão corporal dolosa')
    plt.ylabel('Lesão corporal seguida de morte')
    plt.show()

except Exception as e:
    print(f'Erro ao obter correlação... {e}')

    print('Como observado no resultado do gráfico, percebemos uma correlação positiva (0.815) que demonstra um aumento nas lesões corporais dolosas enquanto as lesões corporais seguidas de morte também aumentam, o que indica que o aumento nas lesões corporais dolosas está associado ao aumento dos casos fatais, o que pode ajudar em ações preventivas nas regiões mais críticas.')

# Preparando Histograma entre lesão corporal dolosa e lesão corporal seguida de morte com a as delegacias (cisp)

# Histograma entre lesão corporal seguida de morte com a cisp
try:
    print('\nPreparando Histograma entre lesão corporal seguida de morte com a cisp...')

    # Criar Histograma
    plt.hist(df_lesoes['lesao_corp_morte'], bins=20, alpha=0.5, label='Lesão corporal seguida de morte')
    plt.title('Histograma entre lesão corporal seguida de morte com a cisp')
    plt.xlabel('Número de ocorrências')
    plt.ylabel('Frequência')
    plt.legend(loc='upper right')
    plt.show()

except Exception as e:
    print(f'Erro ao obter correlação... {e}')


