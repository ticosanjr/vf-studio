@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

echo ============================================
echo  vf-captions v1.0.0 - preparar pasta de edicao
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo ERRO: uv nao encontrado. Rode instalar_vf_captions.bat primeiro.
    pause
    exit /b 1
)

set "TARGET_DIR=%~1"
if not defined TARGET_DIR (
    set /p "TARGET_DIR=Digite o caminho completo da pasta de edicao: "
)
if not defined TARGET_DIR (
    echo ERRO: caminho da pasta de edicao vazio.
    pause
    exit /b 1
)
set "TARGET_DIR=%TARGET_DIR:"=%"
:strip_slash
if "%TARGET_DIR:~-1%"=="\" if not "%TARGET_DIR:~-2%"==":\" (
    set "TARGET_DIR=%TARGET_DIR:~0,-1%"
    goto :strip_slash
)

echo Registrando o MCP em "%TARGET_DIR%\opencode.json"...
uv run python -m vf_captions.setup_local "%TARGET_DIR%" --create
if errorlevel 1 (
    echo ERRO: o registro local falhou.
    pause
    exit /b 1
)

echo Concluido.
echo Abra o OpenCode dentro de "%TARGET_DIR%" e reinicie a sessao.
pause
endlocal
exit /b 0
