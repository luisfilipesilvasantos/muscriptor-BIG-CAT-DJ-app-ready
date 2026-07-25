@echo off
cd /d "%~dp0"
if not exist ".venv" (
    echo Erro: Ambiente virtual .venv não encontrado.
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat

echo ========== MuScriptor - Transcrever Audio ==========
echo.
set /p audio="Caminho do arquivo de áudio: "
if "%audio%"=="" (
    echo Arquivo nao foi fornecido.
    pause
    exit /b 1
)
if not exist "%audio%" (
    echo Erro: Arquivo não encontrado!
    pause
    exit /b 1
)

set /p model="Modelo (small/medium/large - padrao medium): "
if "%model%"=="" set model=medium

echo.
echo Preparando para transcrever...
uvx muscriptor transcribe "%audio%" -o "%~dpn audio .mid" --model %model%

pause
