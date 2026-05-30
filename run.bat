@echo off
chcp 65001 >nul 2>&1
setlocal

cd /d "%~dp0"

REM Verifica se venv esiste
if not exist "venv\Scripts\activate.bat" (
    echo [!] Ambiente virtuale non trovato.
    echo     Esegui prima "install.bat" per installare Jarvis.
    echo.
    pause
    exit /b 1
)

REM Attiva venv
call venv\Scripts\activate.bat

REM Verifica modello Vosk
if not exist "models\vosk-model-small-it-0.22" (
    echo.
    echo [ATTENZIONE] Modello Vosk non trovato!
    echo.
    echo Jarvis ha bisogno del modello per il riconoscimento vocale offline.
    echo Scaricalo da: https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip
    echo ed estrailo nella cartella "models/"
    echo.
    echo Oppure riesegui "install.bat" e accetta il download.
    echo.
    pause
    exit /b 1
)

REM Avvia Jarvis
echo ========================================
echo  JARVIS DESKTOP OFFLINE
echo ========================================
echo.
python jarvis_offline.py

if errorlevel 1 (
    echo.
    echo [ERRORE] Jarvis si \u00e8 arrestato con errori.
    pause
)
