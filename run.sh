#!/bin/bash

echo "Executando a pipelione de vendas..."
python pipeline_vendas.py

echo "Iniciando a aplicação Dash"
python app.py