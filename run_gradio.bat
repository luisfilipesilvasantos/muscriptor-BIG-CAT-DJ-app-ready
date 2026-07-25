@echo off
cd /d "%~dp0"
if not exist ".venv" (
    echo Erro: Ambiente virtual .venv não encontrado.
    echo Execute 'uv sync' primeiro para criar o ambiente.
    pause
    exit /b 1
)
echo Iniciando Gradio app...
call .venv\Scripts\activate.bat
python app_gradio_cuda.py
pause
