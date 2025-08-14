import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///relatorio_vendas.db')

#IMPORTAR CSV E CORREÇÃO
# df_vendas = pd.read_csv('vendas_diarias.csv', 
#                         sep=',', 
#                         header=0, 
#                         ##index_col='id_transacao', 
#                         dtype = {'id_transacao':int, 'produto':str, 'categoria':str, 'valor_venda':float},
#                         parse_dates=['data']
#                         )
# df_vendas['categoria'] = df_vendas['categoria'].fillna('Não Informado')
# df_vendas['mes_venda'] = df_vendas['data'].dt.month


#IMPORTA E CONCATENA INCREMENTAL.
# df_vendas = pd.read_csv('vendas_diarias.csv', 
#                         sep=',', 
#                         header=0, 
#                         ##index_col='id_transacao', 
#                         dtype = {'id_transacao':int, 'produto':str, 'categoria':str, 'valor_venda':float},
#                         parse_dates=['data']
#                         )
# df_vendas_inc = pd.read_csv('vendas_novas.csv',
#                             sep=',',
#                             header=0,
#                             dtype={'id_transacao':int, 'produto':str, 'categoria':str, 'valor_venda':float},
#                             parse_dates=['data'])
# df_vendas['categoria'] = df_vendas['categoria'].fillna('Não Informado')
# df_vendas['mes_venda'] = df_vendas['data'].dt.month
# df_vendas_inc = pd.read_csv('vendas_novas.csv',
#                             sep=',',
#                             header=0,
#                             dtype={'id_transacao':int, 'produto':str, 'categoria':str, 'valor_venda':float},
#                             parse_dates=['data'])
# df_combinado = pd.concat([df_vendas, df_vendas_inc], ignore_index=True)
# df_combinado['categoria'] = df_combinado['categoria'].fillna('Não Informado')
# df_combinado['mes_venda'] = df_combinado['data'].dt.month
# df_vendas_renomeado = df_combinado.reset_index().rename(columns={'id_transacao': 'Id Transação',
#                                                               'produto': 'Produtos',
#                                                               'categoria': 'Categorias',
#  
#relatorio_mensal = df_combinado.groupby(['mes_venda', 'categoria'])['valor_venda'].sum()

#relatorio_mensal_renomeado = relatorio_mensal.reset_index().rename(columns={'mes_venda': 'Mes', 
#                                                                            'categoria': 'Categoria',
#                                                                            'valor_venda': 'Valor Venda'})

# print("\nTabela de vendas")
# print(df_vendas_renomeado)
#print("\nRelatorio de vendas Mensais por categoria")
#print(relatorio_mensal_renomeado)

##relatorio_mensal_renomeado.to_csv('relatorio_vendas_mensal.csv', index=False)

#INCREMENTAL E CARREGANDO NO BANCO
df_existente = pd.read_sql('relatorio_mensal', con=engine)
df_novos_dados = pd.read_csv('vendas_atualizacao.csv',
                            sep=',',
                            header=0,
                            dtype={'id_transacao':int, 'produto':str, 'categoria':str, 'valor_venda':float},
                            parse_dates=['data'])
df_existente.rename(columns={'Mes': 'mes_venda', 'Categoria':'categoria', 'Valor Venda': 'valor_venda'}, inplace=True)



df_novos_dados['categoria'] = df_novos_dados['categoria'].fillna('Não Informado')
df_novos_dados['mes_venda'] = df_novos_dados['data'].dt.month
novos_dados_totais = df_novos_dados.groupby(['mes_venda', 'categoria']).agg(
    valor_venda_total=('valor_venda', 'sum'), 
    quantidade=('valor_venda','count')
    ).reset_index()

df_final = pd.concat([df_existente, novos_dados_totais], ignore_index=True)
relatorio_mensal_final = df_final.groupby(['mes_venda', 'categoria']).agg(
    valor_venda_total=('valor_venda', 'sum'), 
    quantidade=('valor_venda','count')
    ).reset_index()
relatorio_mensal_final_renomeado = relatorio_mensal_final.reset_index().rename(columns={'mes_venda': 'Mes', 
                                                                                        'categoria': 'Categoria',
                                                                                        'valor_venda_total': 'Valor Venda',
                                                                                        'quantidade': 'Quatidade de vendas'})


relatorio_mensal_final_renomeado.to_sql('relatorio_mensal', con=engine, if_exists='replace', index=False)

print("\nRelatório de vendas salvo com sucesso no banco de dados 'relatorio_vendas.db'!")
