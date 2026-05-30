#!/usr/bin/env python3
"""Script helper per scaricare il modello Vosk italiano."""
import os
import sys
import urllib.request
import zipfile
from pathlib import Path

VOSK_MODEL_URL = "https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip"
MODELS_DIR = Path(__file__).parent / "models"
MODEL_NAME = "vosk-model-small-it-0.22"


def download_progress(block_num, block_size, total_size):
    """Mostra progresso download."""
    downloaded = block_num * block_size
    percent = min(100, (downloaded * 100) // total_size)
    bar_length = 50
    filled = int(bar_length * percent / 100)
    bar = '█' * filled + '░' * (bar_length - filled)
    print(f'\r[{bar}] {percent}% ({downloaded / 1024 / 1024:.1f}MB / {total_size / 1024 / 1024:.1f}MB)', end='')


def main():
    print("=" * 60)
    print(" JARVIS - Download Modello Vosk Italiano")
    print("=" * 60)
    print()
    
    # Verifica se già installato
    model_path = MODELS_DIR / MODEL_NAME
    if model_path.exists():
        print(f"✓ Modello già installato in: {model_path}")
        print()
        return
    
    # Crea cartella models
    MODELS_DIR.mkdir(exist_ok=True)
    
    # Download
    zip_path = MODELS_DIR / f"{MODEL_NAME}.zip"
    
    print(f"📥 Download modello da: {VOSK_MODEL_URL}")
    print(f"   Dimensione: ~40MB")
    print()
    
    try:
        urllib.request.urlretrieve(VOSK_MODEL_URL, zip_path, download_progress)
        print("\n✓ Download completato")
    except Exception as e:
        print(f"\n✗ Errore download: {e}")
        return 1
    
    # Estrazione
    print(f"\n📦 Estrazione in corso...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(MODELS_DIR)
        print("✓ Estrazione completata")
    except Exception as e:
        print(f"✗ Errore estrazione: {e}")
        return 1
    
    # Pulizia
    try:
        zip_path.unlink()
        print("✓ File ZIP rimosso")
    except Exception:
        pass
    
    print()
    print("=" * 60)
    print("✓ INSTALLAZIONE COMPLETATA!")
    print("=" * 60)
    print()
    print(f"Modello installato in: {model_path}")
    print()
    print("Ora puoi avviare Jarvis con: run.bat")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
