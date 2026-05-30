"""Azioni di sistema POTENZIATE + nuove funzionalità offline."""
import os
import re
import platform
import subprocess
import datetime
import json
from pathlib import Path
from typing import Optional, Tuple

import config


def execute(action: str) -> str:
    """Esegue azioni di sistema."""
    a = (action or "").strip().lower()
    win = platform.system() == "Windows"
    try:
        if a in ("volume_up", "alza_volume", "volumeup", "vol_up"):
            if win:
                _send_key("VK_VOLUME_UP", times=5)
            return "Volume su."
        if a in ("volume_down", "abbassa_volume", "volumedown", "vol_down"):
            if win:
                _send_key("VK_VOLUME_DOWN", times=5)
            return "Volume giu'."
        if a in ("mute", "muto", "silenzia"):
            if win:
                _send_key("VK_VOLUME_MUTE")
            return "Muto."
        if a in ("shutdown", "spegni", "power_off", "poweroff"):
            if win:
                subprocess.Popen("shutdown /s /t 30", shell=True)
            return "Spegnimento tra 30 secondi. Annulla con 'shutdown /a' se hai cambiato idea."
        if a in ("restart", "riavvia", "reboot"):
            if win:
                subprocess.Popen("shutdown /r /t 30", shell=True)
            return "Riavvio tra 30 secondi."
        if a in ("lock", "blocca", "lock_screen", "lockscreen", "blocca_schermo"):
            if win:
                subprocess.Popen("rundll32.exe user32.dll,LockWorkStation", shell=True)
            return "Pc bloccato."
        if a in ("close_window", "chiudi_finestra", "closewindow", "chiudi"):
            if win:
                _send_key("ALT_F4")
            return "Finestra chiusa."
    except Exception as e:
        return f"Azione di sistema fallita: {e}"
    return f"Azione non riconosciuta: {action}"


def _send_key(key: str, times: int = 1):
    """Invia tasti via ctypes su Windows."""
    if platform.system() != "Windows":
        return
    import ctypes
    VK = {
        "VK_VOLUME_UP": 0xAF,
        "VK_VOLUME_DOWN": 0xAE,
        "VK_VOLUME_MUTE": 0xAD,
    }
    if key == "ALT_F4":
        ctypes.windll.user32.keybd_event(0x12, 0, 0, 0)
        ctypes.windll.user32.keybd_event(0x73, 0, 0, 0)
        ctypes.windll.user32.keybd_event(0x73, 0, 2, 0)
        ctypes.windll.user32.keybd_event(0x12, 0, 2, 0)
        return
    code = VK.get(key)
    if code is None:
        return
    for _ in range(times):
        ctypes.windll.user32.keybd_event(code, 0, 0, 0)
        ctypes.windll.user32.keybd_event(code, 0, 2, 0)


# ========== INFORMAZIONI SISTEMA (NUOVO) ==========
def get_system_info(info_type: str = "all") -> str:
    """Restituisce informazioni sul sistema."""
    try:
        import psutil
        
        if info_type == "ram" or info_type == "all":
            mem = psutil.virtual_memory()
            ram_used = mem.used / (1024**3)
            ram_total = mem.total / (1024**3)
            ram_percent = mem.percent
            ram_info = f"RAM: {ram_used:.1f} GB usati di {ram_total:.1f} GB ({ram_percent}%)"
            if info_type == "ram":
                return ram_info
        
        if info_type == "cpu" or info_type == "all":
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_count = psutil.cpu_count()
            cpu_info = f"CPU: {cpu_percent}% (su {cpu_count} core)"
            if info_type == "cpu":
                return cpu_info
        
        if info_type == "disk" or info_type == "all":
            disk = psutil.disk_usage('/')
            disk_used = disk.used / (1024**3)
            disk_total = disk.total / (1024**3)
            disk_percent = disk.percent
            disk_info = f"Disco: {disk_used:.1f} GB usati di {disk_total:.1f} GB ({disk_percent}%)"
            if info_type == "disk":
                return disk_info
        
        if info_type == "battery":
            battery = psutil.sensors_battery()
            if battery:
                plugged = "in carica" if battery.power_plugged else "a batteria"
                return f"Batteria: {battery.percent}% ({plugged})"
            else:
                return "Nessuna batteria rilevata (PC desktop)."
        
        if info_type == "all":
            parts = [ram_info, cpu_info, disk_info]
            battery = psutil.sensors_battery()
            if battery:
                plugged = "in carica" if battery.power_plugged else "a batteria"
                parts.append(f"Batteria: {battery.percent}% ({plugged})")
            return ". ".join(parts) + "."
        
    except Exception as e:
        return f"Impossibile ottenere info di sistema: {e}"
    
    return "Tipo di informazione non riconosciuto."


# ========== DATA E ORA (NUOVO) ==========
def get_datetime() -> str:
    """Restituisce data e ora correnti."""
    now = datetime.datetime.now()
    giorni = ["luned\u00ec", "marted\u00ec", "mercoled\u00ec", "gioved\u00ec", "venerd\u00ec", "sabato", "domenica"]
    mesi = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno",
            "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
    
    giorno_settimana = giorni[now.weekday()]
    mese = mesi[now.month - 1]
    
    ora = now.strftime("%H:%M")
    data = f"{giorno_settimana} {now.day} {mese} {now.year}"
    
    return f"Sono le {ora}. Oggi \u00e8 {data}."


# ========== CALCOLATRICE (NUOVO) ==========
def calculate(expression: str) -> str:
    """Calcola un'espressione matematica."""
    # Sostituzioni per linguaggio naturale italiano
    expr = expression.lower()
    expr = expr.replace("pi\u00f9", "+")
    expr = expr.replace("meno", "-")
    expr = expr.replace("per", "*")
    expr = expr.replace("diviso", "/")
    expr = expr.replace("x", "*")
    expr = expr.replace("virgola", ".")
    expr = expr.replace("elevato", "**")
    expr = expr.replace("alla", "**")
    
    # Rimuovi spazi e caratteri non matematici
    expr = re.sub(r'[^0-9+\-*/().\s]', '', expr)
    expr = expr.strip()
    
    if not expr:
        return "Non ho capito l'espressione da calcolare."
    
    try:
        # Valuta espressione (safe)
        result = eval(expr, {"__builtins__": {}}, {})
        return f"{expression} = {result}"
    except Exception as e:
        return f"Impossibile calcolare '{expression}': errore di sintassi."


# ========== TIMER (NUOVO) ==========
_timers = {}


def set_timer(seconds: int, text: str) -> str:
    """Imposta un timer."""
    import threading
    import time
    import uuid
    
    timer_id = str(uuid.uuid4())[:8]
    
    def timer_callback():
        time.sleep(seconds)
        # Importa qui per evitare circular import
        from voice_offline import speak
        speak(f"Timer scaduto! {text}")
        if timer_id in _timers:
            del _timers[timer_id]
    
    thread = threading.Thread(target=timer_callback, daemon=True)
    thread.start()
    _timers[timer_id] = {"seconds": seconds, "text": text, "thread": thread}
    
    if seconds < 60:
        return f"Timer di {seconds} secondi impostato."
    elif seconds < 3600:
        mins = seconds // 60
        return f"Timer di {mins} minuti impostato."
    else:
        hours = seconds // 3600
        return f"Timer di {hours} ore impostato."


# ========== NOTE VOCALI (NUOVO) ==========
def save_note(note: str) -> str:
    """Salva una nota vocale."""
    notes_file = config.NOTES_DIR / "notes.json"
    
    try:
        if notes_file.exists():
            with open(notes_file, 'r', encoding='utf-8') as f:
                notes = json.load(f)
        else:
            notes = []
        
        timestamp = datetime.datetime.now().isoformat()
        notes.append({"text": note, "timestamp": timestamp})
        
        with open(notes_file, 'w', encoding='utf-8') as f:
            json.dump(notes, f, ensure_ascii=False, indent=2)
        
        return f"Nota salvata: {note}"
    except Exception as e:
        return f"Impossibile salvare la nota: {e}"


def read_notes() -> str:
    """Legge tutte le note salvate."""
    notes_file = config.NOTES_DIR / "notes.json"
    
    try:
        if not notes_file.exists():
            return "Non hai note salvate."
        
        with open(notes_file, 'r', encoding='utf-8') as f:
            notes = json.load(f)
        
        if not notes:
            return "Non hai note salvate."
        
        if len(notes) == 1:
            return f"Hai 1 nota: {notes[0]['text']}"
        
        # Leggi ultime 5 note
        recent = notes[-5:]
        text = f"Hai {len(notes)} note. Ultime {len(recent)}: "
        text += ". ".join([n['text'] for n in recent])
        return text
        
    except Exception as e:
        return f"Impossibile leggere le note: {e}"
