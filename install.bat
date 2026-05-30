@echo off
chcp 65001 >nul 2>&1
setlocal EnableDelayedExpansion

echo ========================================
echo  JARVIS DESKTOP OFFLINE - Installer
echo ========================================
echo.

cd /d "%~dp0"

REM Verifica Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRORE] Python non trovato!
    echo.
    echo Scarica e installa Python da: https://www.python.org/downloads/
    echo Durante l'installazione, spunta "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [OK] Python trovato
echo.

REM Crea ambiente virtuale se non esiste
if not exist "venv" (
    echo [*] Creo ambiente virtuale...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRORE] Impossibile creare ambiente virtuale
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtuale creato
) else (
    echo [*] Ambiente virtuale gi\u00e0 esistente
)

echo.
echo [*] Attivo ambiente virtuale...
call venv\Scripts\activate.bat

echo [*] Aggiorno pip...
python -m pip install --upgrade pip --quiet

echo.
echo [*] Installo dipendenze...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERRORE] Installazione dipendenze fallita
    pause
    exit /b 1
)

echo.
echo ========================================
echo  DOWNLOAD MODELLO VOSK (STT OFFLINE)
echo ========================================
echo.
echo Jarvis usa Vosk per riconoscimento vocale OFFLINE.
echo Devo scaricare il modello italiano (~40MB).
echo.
set /p download="Scarico ora? (S/N): "

if /i "!download!"=="S" (
    if not exist "models" mkdir models
    cd models
    
    echo [*] Download modello italiano in corso...
    echo     Questo potrebbe richiedere qualche minuto...
    
    curl -L -o vosk-model-small-it-0.22.zip "https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip"
    
    if errorlevel 1 (
        echo [ERRORE] Download fallito
        cd ..
        pause
        exit /b 1
    )
    
    echo [*] Estraggo modello...
    tar -xf vosk-model-small-it-0.22.zip
    del vosk-model-small-it-0.22.zip
    
    cd ..
    echo [OK] Modello Vosk installato!
) else (
    echo.
    echo [!] Modello non scaricato.
    echo     Jarvis NON funzioner\u00e0 senza il modello Vosk.
    echo     Puoi scaricarlo manualmente da:
    echo     https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip
    echo     ed estrarlo nella cartella "models/"
)

echo.
echo ========================================
echo  INSTALLAZIONE COMPLETATA!
echo ========================================
echo.
echo Per avviare Jarvis: doppio click su "run.bat"
echo.
pause
