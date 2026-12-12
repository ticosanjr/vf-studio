@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

echo ============================================
echo  vf-studio v2.12.1 - baixar assets opcionais
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo ERRO: uv nao encontrado. Execute instalar_vf_studio.bat antes.
    pause
    exit /b 1
)

uv run --project vf-core python tools\fetch_assets.py %*
if errorlevel 1 (
    echo ERRO: falha ao executar fetch_assets.py.
    if "%~1"=="" pause
    exit /b 1
)
if "%~1"=="" pause
