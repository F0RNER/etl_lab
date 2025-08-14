import dash
from dash import dcc 
from dash import html
import pandas as pd
from sqlalchemy import create_engine

#conecta o banco
engine = create_engine('sqlite:///relatorio_vendas.db')
df = pd.read_sql_table('relatorio_mensal', con=engine)

#INICIANDO O DASH.
app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1(children='Relatorio de Vendas Mensais'),

    html.Div(children='''
            Dashboard para visualização de dados da pipeline.
            '''),

            dcc.Graph(
                id='vendas-por-categoria',
                figure={
                    'data':[
                        {'x': df['Categoria'], 'y': df['Valor Venda'], 'type': 'bar', 'name': 'Valor de Vendas'},
                    ],
                    'layout': {
                        'title': 'Valor de Vendas por Categoria',
                    }
                }
            )
])

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8050)