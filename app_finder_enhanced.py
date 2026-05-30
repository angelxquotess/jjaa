"""App finder Windows: scansiona Start Menu, registro, %PATH%, %APPDATA%, store apps.
VERSIONE OTTIMIZZATA con cache permanente.
"""
import os
import re
import glob
import platform
import json
from pathlib import Path
from typing import List, Tuple, Optional

from rapidfuzz import process, fuzz

import config

# Apps "comuni" mappate direttamente a comandi/URL/protocolli
WELL_KNOWN = {
    "chrome": ["start chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
               r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"],
    "firefox": ["start firefox", r"C:\Program Files\Mozilla Firefox\firefox.exe"],
    "edge": ["start msedge"],
    "spotify": ["start spotify:", r"%APPDATA%\Spotify\Spotify.exe",
                r"%LOCALAPPDATA%\Microsoft\WindowsApps\Spotify.exe"],
    "chatgpt": ["start https://chat.openai.com"],
    "whatsapp": ["start whatsapp:", r"%LOCALAPPDATA%\WhatsApp\WhatsApp.exe"],
    "telegram": [r"%APPDATA%\Telegram Desktop\Telegram.exe",
                 r"%LOCALAPPDATA%\Telegram Desktop\Telegram.exe"],
    "discord": [r"%LOCALAPPDATA%\Discord\Update.exe --processStart Discord.exe"],
    "steam": [r"C:\Program Files (x86)\Steam\steam.exe"],
    "instagram": ["start https://www.instagram.com"],
    "youtube": ["start https://www.youtube.com"],
    "minecraft": [r"%LOCALAPPDATA%\Packages\Microsoft.4297127D64EC6_8wekyb3d8bbwe\MinecraftLauncher.exe"],
    "minecraft launcher": [r"%LOCALAPPDATA%\Packages\Microsoft.4297127D64EC6_8wekyb3d8bbwe\MinecraftLauncher.exe"],
    "esplora file": ["explorer"],
    "explorer": ["explorer"],
    "calcolatrice": ["calc"],
    "calculator": ["calc"],
    "blocco note": ["notepad"],
    "notepad": ["notepad"],
    "paint": ["mspaint"],
    "vs code": ["code"],
    "visual studio code": ["code"],
    "task manager": ["taskmgr"],
    "gestione attivita": ["taskmgr"],
    "cmd": ["start cmd"],
    "terminale": ["start wt"],
    "powershell": ["start powershell"],
    "impostazioni": ["start ms-settings:"],
    "settings": ["start ms-settings:"],
}


def _expand(p: str) -> str:
    return os.path.expandvars(os.path.expanduser(p))


def _scan_start_menu() -> List[Tuple[str, str]]:
    """Trova tutti i .lnk nei Start Menu (utente + globale)."""
    if platform.system() != "Windows":
        return []
    paths = [
        _expand(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs"),
        _expand(r"%ProgramData%\Microsoft\Windows\Start Menu\Programs"),
    ]
    found = []
    for base in paths:
        if not os.path.isdir(base):
            continue
        for lnk in glob.iglob(os.path.join(base, "**", "*.lnk"), recursive=True):
            name = Path(lnk).stem
            if re.search(r"(uninstall|disinstalla|readme|leggimi|help|guida)", name, re.I):
                continue
            found.append((name, lnk))
    # dedup
    seen = set()
    out = []
    for name, path in found:
        if name.lower() in seen:
            continue
        seen.add(name.lower())
        out.append((name, path))
    return out


def _scan_uwp_apps() -> List[Tuple[str, str]]:
    """Scansiona le UWP/Store apps via PowerShell Get-StartApps."""
    if platform.system() != "Windows":
        return []
    try:
        import subprocess
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-StartApps | ConvertTo-Json -Compress"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode != 0:
            return []
        data = json.loads(result.stdout)
        if isinstance(data, dict):
            data = [data]
        out = []
        for item in data:
            name = item.get("Name", "").strip()
            appid = item.get("AppID", "").strip()
            if name and appid:
                out.append((name, f"explorer shell:AppsFolder\\{appid}"))
        return out
    except Exception:
        return []


def _well_known_candidates(target: str) -> List[Tuple[str, str]]:
    """Mappa diretta per app comuni."""
    out = []
    key = target.lower().strip()
    if key in WELL_KNOWN:
        for cmd in WELL_KNOWN[key]:
            cmd_expanded = _expand(cmd) if "%" in cmd else cmd
            if cmd_expanded.lower().startswith(("start ", "explorer", "calc", "notepad",
                                                "mspaint", "code", "taskmgr", "powershell")):
                out.append((key, cmd_expanded))
            elif os.path.exists(cmd_expanded):
                out.append((key, cmd_expanded))
        if not out:
            for cmd in WELL_KNOWN[key]:
                if cmd.startswith("start "):
                    out.append((key, cmd))
                    break
    return out


_cache_apps: List[Tuple[str, str]] = []
_cache_file = config.ROOT / "apps_cache.json"


def get_all_apps() -> List[Tuple[str, str]]:
    """Restituisce e cacha la lista completa di tutte le app (con cache persistente)."""
    global _cache_apps
    
    # Usa cache in memoria
    if _cache_apps:
        return _cache_apps
    
    # Prova cache su file
    if _cache_file.exists():
        try:
            with open(_cache_file, 'r', encoding='utf-8') as f:
                _cache_apps = json.load(f)
            if _cache_apps:
                print(f"[app_finder] {len(_cache_apps)} app caricate da cache")
                return _cache_apps
        except Exception:
            pass
    
    # Scansiona sistema
    print("[app_finder] scansione app in corso...")
    apps = []
    apps.extend(_scan_start_menu())
    apps.extend(_scan_uwp_apps())
    
    # Aggiungi well-known
    for k in WELL_KNOWN:
        if not any(k.lower() == n.lower() for n, _ in apps):
            apps.append((k.title(), WELL_KNOWN[k][0]))
    
    _cache_apps = apps
    
    # Salva cache
    try:
        with open(_cache_file, 'w', encoding='utf-8') as f:
            json.dump(apps, f, ensure_ascii=False)
    except Exception:
        pass
    
    print(f"[app_finder] {len(apps)} app trovate")
    return apps


def find_app(target: str, brain=None) -> Tuple[Optional[str], Optional[str]]:
    """Trova la migliore app per `target`. Ritorna (display_name, launch_command) oppure (None,None)."""
    target = (target or "").strip()
    if not target:
        return None, None

    # 1) well-known diretto
    wk = _well_known_candidates(target)
    if wk:
        return wk[0]

    # 1b) well-known via fuzzy
    wk_keys = list(WELL_KNOWN.keys())
    wk_best = process.extractOne(target.lower(), wk_keys, scorer=fuzz.token_set_ratio)
    if wk_best and wk_best[1] >= 75:
        wk2 = _well_known_candidates(wk_best[0])
        if wk2:
            return wk2[0]
    wk_best2 = process.extractOne(target.lower(), wk_keys, scorer=fuzz.WRatio)
    if wk_best2 and wk_best2[1] >= 70:
        wk2 = _well_known_candidates(wk_best2[0])
        if wk2:
            return wk2[0]

    # 2) fuzzy match su tutte le app
    apps = get_all_apps()
    if not apps:
        return None, None
    names = [n for n, _ in apps]
    best = process.extractOne(target, names, scorer=fuzz.token_set_ratio)
    if best and best[1] >= 78:
        name = best[0]
        cmd = next(c for n, c in apps if n == name)
        return name, cmd

    best2 = process.extractOne(target, names, scorer=fuzz.WRatio)
    if best2 and best2[1] >= 72:
        name = best2[0]
        cmd = next(c for n, c in apps if n == name)
        return name, cmd

    # 3) LLM fallback
    if brain is not None:
        candidates = [n for n, _ in process.extract(target, names, scorer=fuzz.WRatio, limit=30)]
        chosen = brain.pick_best_app(target, candidates)
        if chosen:
            cmd = next(c for n, c in apps if n == chosen)
            return chosen, cmd

    # 4) ultima spiaggia
    return target, f"start {target}"


def launch(launch_command: str) -> bool:
    """Esegue il comando di lancio. Ritorna True se ok."""
    import subprocess
    try:
        if platform.system() == "Windows":
            subprocess.Popen(launch_command, shell=True)
        else:
            print(f"[launch-mock] {launch_command}")
        return True
    except Exception as e:
        print(f"[launch] errore: {e}")
        return False


# ========== CHIUSURA APP (NUOVO) ==========
def find_running_process(target: str) -> Optional[str]:
    """Trova processo in esecuzione che corrisponde al target."""
    if platform.system() != "Windows":
        return None
    
    import subprocess
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "Get-Process | Select-Object Name,ProcessName | ConvertTo-Json -Compress"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode != 0:
            return None
        
        data = json.loads(result.stdout)
        if isinstance(data, dict):
            data = [data]
        
        processes = [item.get("Name", "").lower() for item in data if "Name" in item]
        
        target_lower = target.lower()
        
        # Match esatto
        for p in processes:
            if p == target_lower or p == target_lower + ".exe":
                return p
        
        # Match parziale con fuzzy
        best = process.extractOne(target_lower, processes, scorer=fuzz.token_set_ratio)
        if best and best[1] >= 70:
            return best[0]
        
        return None
    except Exception as e:
        print(f"[find_process] errore: {e}")
        return None


def close_app(target: str) -> Tuple[bool, str]:
    """Chiude un'applicazione. Ritorna (success, message)."""
    if platform.system() != "Windows":
        return False, "Funzione disponibile solo su Windows."
    
    # Mappa app comuni a processi
    process_map = {
        "chrome": "chrome",
        "firefox": "firefox",
        "edge": "msedge",
        "spotify": "spotify",
        "discord": "discord",
        "telegram": "telegram",
        "notepad": "notepad",
        "calculator": "calculator",
        "calcolatrice": "calculator",
    }
    
    target_lower = target.lower().strip()
    process_name = process_map.get(target_lower, target_lower)
    
    # Trova processo
    found = find_running_process(process_name)
    if not found:
        return False, f"{target} non sembra essere in esecuzione."
    
    # Termina processo
    import subprocess
    try:
        result = subprocess.run(
            ["taskkill", "/F", "/IM", f"{found}.exe"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0:
            return True, f"{target} chiuso con successo."
        else:
            return False, f"Impossibile chiudere {target}."
    except Exception as e:
        return False, f"Errore nella chiusura: {e}"
