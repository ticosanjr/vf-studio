@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================
echo  vf-core v1.0.0 - preparar pasta de trabalho
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo ERRO: uv nao encontrado. Rode instalar_vf_core.bat primeiro.
    pause
    exit /b 1
)

set "TARGET_DIR=%~1"
if not defined TARGET_DIR (
    set /p "TARGET_DIR=Digite o caminho completo da pasta do vf-core: "
)
if not defined TARGET_DIR (
    echo ERRO: caminho da pasta vazio.
    pause
    exit /b 1
)
set "TARGET_DIR=%TARGET_DIR:"=%"
:strip_slash
if "%TARGET_DIR:~-1%"=="\" if not "%TARGET_DIR:~-2%"==":\" (
    set "TARGET_DIR=%TARGET_DIR:~0,-1%"
    goto :strip_slash
)

echo Preparando a pasta "%TARGET_DIR%"...
uv run --extra asr python -m vf_core.setup_local "%TARGET_DIR%" --create
if errorlevel 1 (
    echo ERRO: a preparacao da pasta do vf-core falhou.
    pause
    exit /b 1
)

echo Validando o workspace com vf-core health...
uv run --extra asr vf-core health --work-dir "%TARGET_DIR%\work"
if errorlevel 1 (
    echo ERRO: o health check do workspace falhou.
    pause
    exit /b 1
)

echo.
echo Concluido.
echo Estrutura criada:
echo   "%TARGET_DIR%\work"
echo   "%TARGET_DIR%\output"
echo   "%TARGET_DIR%\vf_core.json"
echo   "%TARGET_DIR%\VF_CORE_GUIDE.md"
echo.
echo Para conferir a sincronia de um video:
echo   vf-core check-transcript "video.mp4" --transcript "edited_transcript.json"
echo.
pause
endlocal
exit /b 0
