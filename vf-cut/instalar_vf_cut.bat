@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

echo ============================================
echo  vf-cut v4.4.1 - instalador do motor
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo [1/5] uv nao encontrado. Instalando...
    powershell -NoProfile -ExecutionPolicy ByPass -Command "irm https://astral.sh/uv/install.ps1 | iex"
    if errorlevel 1 (
        echo ERRO: falha ao instalar o uv.
        pause
        exit /b 1
    )
    set "PATH=!USERPROFILE!\.local\bin;!PATH!"
    where uv >nul 2>nul
    if errorlevel 1 (
        echo ERRO: uv foi instalado, mas nao esta no PATH desta sessao.
        echo Feche e abra este instalador novamente.
        pause
        exit /b 1
    )
) else (
    echo [1/5] uv encontrado.
)

echo [2/5] Encerrando MCP antigo e sincronizando dependencias...
taskkill /F /IM vf-cut-mcp.exe >nul 2>nul
uv sync --extra align
if errorlevel 1 (
    echo ERRO: uv sync --extra align falhou.
    echo Verifique rede e espaco em disco.
    pause
    exit /b 1
)

where ffmpeg >nul 2>nul
if not errorlevel 1 (
    where ffprobe >nul 2>nul
    if not errorlevel 1 goto :ffmpeg_ready
)

echo [3/5] FFmpeg/ffprobe nao encontrados. Tentando instalar com winget...
where winget >nul 2>nul
if errorlevel 1 (
    echo ERRO: winget indisponivel.
    echo Instale manualmente com: winget install Gyan.FFmpeg
    pause
    exit /b 1
)
winget install Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements --silent
if errorlevel 1 (
    echo ERRO: winget nao conseguiu instalar o FFmpeg.
    echo Instale manualmente com: winget install Gyan.FFmpeg
    pause
    exit /b 1
)
set "PATH=!LOCALAPPDATA!\Microsoft\WinGet\Links;!PATH!"
where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo FFmpeg foi instalado, mas nao esta no PATH desta sessao.
    echo Feche e abra este instalador novamente.
    pause
    exit /b 1
)
where ffprobe >nul 2>nul
if errorlevel 1 (
    echo ffprobe nao encontrado apos instalar o FFmpeg.
    pause
    exit /b 1
)

:ffmpeg_ready
echo [3/5] FFmpeg e ffprobe encontrados.

echo [4/5] Validando o motor com vf-cut health...
uv run --extra align vf-cut health
if errorlevel 1 (
    echo ERRO: o health check do vf-cut falhou.
    pause
    exit /b 1
)

echo [5/5] Motor instalado.
echo.
echo Para preparar uma pasta de edicao, execute:
echo   preparar_pasta_vf_cut.bat "C:\Caminho\Da\Sua\Pasta"
echo.
pause
endlocal
exit /b 0
