@echo off
REM Script para iniciar Muscriptor usando o ambiente virtual uv
cd /d "%~dp0"
if not exist ".venv" (
    echo Erro: Ambiente virtual .venv não encontrado.
    echo Execute 'uv sync' primeiro para criar o ambiente.
    pause
    exit /b 1
)
echo Iniciando Muscriptor...
call .venv\Scripts\activate.bat
set HF_HUB_TOKEN=%HUGGINGFACE_TOKEN%
python -m muscriptor %*
pause
