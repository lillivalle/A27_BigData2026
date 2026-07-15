#import pandas as pd
import polars as pl
from datetime import datetime
import os

ENDERECO_DADOS = './../Dados/Bolsa_Familia/'

try:
    start = datetime.now()
    print('Carregando dados...')

    lista_arquivos = []
    df_bolsa_familia = None

    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)
    print(lista_dir_arquivos)

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)

    # print(lista_arquivos)
    
    for nome in lista_arquivos:
        print(f'Processando o arquivo {nome}')

        # Pandas:  0:04:43.539317 
        #df = pd.read_csv(ENDERECO_DADOS + nome, sep=';', encoding='iso-8859-1')

        #Polars: 0:00:41.218492
        df = pl.read_csv(ENDERECO_DADOS + nome, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df]) # muda pd ou pl

        del df # liberar espaço

        print(f'Arquivo {nome} processado com sucesso!')
        print(df_bolsa_familia.head(7))
        

    print(df_bolsa_familia.columns)
    print(df_bolsa_familia.shape)

    # Converter a série valor parcela
    df_bolsa_familia = df_bolsa_familia.with_columns( pl.col('VALOR PARCELA').str.replace(',','.').cast(pl.Float64) 
    #troca a vírgula pelo ponto '.str.replace(',','.')
    )

    print('Iniciando a gravação do arquivo parquet...')
    df_bolsa_familia.write_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')

    #Arquivo parquet tem um alto grau de compactação e transforma num arquivo menor e mais rápido de ler
    
    print('\nGravação do arquivo parquet concluída com sucesso!')
    print(df_bolsa_familia.head())
    print(df_bolsa_familia.shape)

    end = datetime.now()
    print(f'Runtime: {end - start}') # tempo de execução

    # polars: 0:00:35.981429

except Exception as e:
    print(f'Erro ao obter dados: {e}')