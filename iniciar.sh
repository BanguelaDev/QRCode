#!/bin/bash

echo "========================================"
echo "   Sistema de Presença QR Code"
echo "========================================"
echo

echo "Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERRO: Python3 não encontrado!"
    echo "Por favor, instale o Python 3.8 ou superior"
    exit 1
fi

echo "Python encontrado!"
echo

echo "Instalando dependências..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERRO: Falha ao instalar dependências!"
    echo "Tente executar: pip3 install --upgrade pip"
    exit 1
fi

echo
echo "Dependências instaladas com sucesso!"
echo

echo "Iniciando o servidor..."
echo
echo "========================================"
echo "   Sistema rodando em: http://localhost:8000"
echo "   Pressione Ctrl+C para parar o servidor"
echo "========================================"
echo

python3 main.py
