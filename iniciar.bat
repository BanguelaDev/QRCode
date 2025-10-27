@echo off
echo ========================================
echo   Sistema de Presenca QR Code
echo ========================================
echo.

echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    echo Por favor, instale o Python 3.8 ou superior
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python encontrado!
echo.

echo Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias!
    echo Tente executar: pip install --upgrade pip
    pause
    exit /b 1
)

echo.
echo Dependencias instaladas com sucesso!
echo.

echo Iniciando o servidor...
echo.
echo ========================================
echo   Sistema rodando em: http://localhost:8000
echo   Pressione Ctrl+C para parar o servidor
echo ========================================
echo.

python main.py

pause
