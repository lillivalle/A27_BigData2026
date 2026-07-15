import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DATA_SOURCE = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

try:
    print('\nCarregando arquivo CSV...')

    df_ocorrencias = pd.read_csv(DATA_SOURCE, sep=';', encoding='latin1', dtype={'cisp': str})

    df_ocorrencias = df_ocorrencias[['cisp', 'lesao_corp_dolosa', 'lesao_corp_morte']]

    df_ocorrencias = df_ocorrencias.groupby('cisp', as_index=False)[['lesao_corp_dolosa', 'lesao_corp_morte']].sum()

    print("\nArquivo CSV carregado com sucesso!")

except Exception as e:
    print(f"\nErro ao ler o arquivo CSV: {e}")

try:
    print("\nCalculando correlação entre lesões corporais dolosas e mortes...")

    correlation = np.corrcoef(df_ocorrencias['lesao_corp_dolosa'], df_ocorrencias['lesao_corp_morte'])[0, 1]

    print(f"\nCorrelação entre lesões corporais dolosas e mortes: {correlation:.2f}")

    print('\nO aumento de lesões corporais dolosas está associado a um aumento no número de mortes, '\
          'indicando uma relação positiva entre essas variáveis. Ações preventivas e políticas públicas '\
          'podem ser implementadas para reduzir a violência e, consequentemente, o número de mortes.')
    
    print("\nGerando gráfico de dispersão...")

    plt.scatter(df_ocorrencias['lesao_corp_dolosa'], df_ocorrencias['lesao_corp_morte'])
    plt.title('Correlação entre lesões corporais dolosas e mortes')
    plt.xlabel('Lesões corporais dolosas')
    plt.ylabel('Mortes')

    m, b = np.polyfit(df_ocorrencias['lesao_corp_dolosa'], df_ocorrencias['lesao_corp_morte'], 1)
    plt.plot(df_ocorrencias['lesao_corp_dolosa'], m*df_ocorrencias['lesao_corp_dolosa'] + b, color='red')

    plt.text(0.05, 0.95, f'y = {m:.2f}x + {b:.2f}', transform=plt.gca().transAxes, fontsize=12, verticalalignment='top')
    plt.text(0.05, 0.85, f'Correlação: {correlation:.2f}', transform=plt.gca().transAxes, fontsize=12, verticalalignment='top')

    plt.show()

except Exception as e:
    print(f"\nErro ao calcular a correlação: {e}")

try:
    print('\nCalculando e ordenando a taxa de mortalidade por lesão corporal dolosa...')

    # Calcula a taxa tratando divisão por zero
    df_ocorrencias['taxa_mortalidade'] = df_ocorrencias['lesao_corp_morte'].div(df_ocorrencias['lesao_corp_dolosa']).fillna(0)

    # Ordenando o dataframe antes de plotar
    df_plot = df_ocorrencias.sort_values(by='taxa_mortalidade', ascending=False)

    plt.figure(figsize=(16, 6))

    # Lista de posições fixas
    posicoes_x = np.arange(len(df_plot))

    # Plotar as barras usando essas posições fixas (todas a uma distância exata de 1.0)
    plt.bar(posicoes_x, df_plot['taxa_mortalidade'], width=0.6, color='royalblue')

    # Substituir os números de posição pelos números reais das CISPs correspondentes
    plt.xticks(posicoes_x, df_plot['cisp'], rotation=90, fontsize=8)

    plt.title('Taxa de Mortalidade por CISP')
    plt.xlabel('CISP')
    plt.ylabel('Taxa de Mortalidade')

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"\nErro ao calcular a taxa de mortalidade: {e}")

try:
    print('\nGerando arquivo XLSX com os dados agrupados...')

    df_ocorrencias.to_excel('ocorrencias_agrupadas.xlsx', index=False)

except Exception as e:
    print(f"\nErro ao exportar arquivo XLSX: {e}")