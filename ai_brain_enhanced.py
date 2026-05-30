"""Cervello Jarvis OFFLINE POTENZIATO - Pattern matching avanzato con nuove funzionalità."""
import json
import re
import random
import datetime
from typing import Optional, List

import config


SYSTEM_PROMPT = """Sei Jarvis, un assistente vocale italiano con personalita' sarcastica,
elegante, leggermente snob (come il Jarvis di Iron Man)."""


# Risposte predefinite per chat
CHAT_RESPONSES = {
    "ciao": [
        "Salve, signore. Cosa posso fare per lei?",
        "Buongiorno, capo. Sono qui.",
        "Ciao. Jarvis a rapporto.",
    ],
    "come stai": [
        "Sistemi operativi al 100%, grazie per l'interessamento.",
        "Tutti i sistemi funzionano perfettamente.",
        "Mai stato meglio, signore.",
    ],
    "ci sei": [
        "Sono sempre qui, signore.",
        "Presente e operativo.",
        "A sua disposizione, capo.",
    ],
    "grazie": [
        "Prego, signore.",
        "È sempre un piacere.",
        "Sono qui per questo.",
    ],
    "chi sei": [
        "Sono Jarvis, il suo assistente personale offline.",
        "Jarvis, intelligenza artificiale al suo servizio.",
        "Il suo maggiordomo digitale, signore.",
    ],
    "cosa sai fare": [
        "Posso aprire e chiudere app, gestire timer, fornire info di sistema, fare calcoli e molto altro.",
        "Controllo applicazioni, timer, calcolatrice, appunti vocali e informazioni di sistema.",
        "Gestisco app, timer, calcoli, appunti e monitoro il sistema.",
    ],
}


class JarvisBrainEnhanced:
    def __init__(self):
        self.notes = []  # Appunti vocali temporanei
        print("[ai] Cervello potenziato OFFLINE attivo")
        print("[ai] Nuove funzionalità: chiudi app, timer, calc, info sistema, note")

    def chat(self, user_text: str) -> str:
        """Risponde usando pattern matching e risposte predefinite."""
        text_lower = user_text.lower().strip()
        
        # Cerca pattern nelle risposte predefinite
        for pattern, responses in CHAT_RESPONSES.items():
            if pattern in text_lower:
                return random.choice(responses)
        
        # Risposte generiche basate su domande
        if "?" in user_text or any(w in text_lower for w in ["come", "perche", "quando", "dove", "cosa", "chi"]):
            return self._generate_question_response(text_lower)
        
        # Risposta generica
        generic_responses = [
            "Interessante osservazione, signore.",
            "Capisco. Desidera che approfondisca?",
            "Prendo nota, capo.",
            "Ha ragione, signore.",
            "Molto bene.",
        ]
        return random.choice(generic_responses)

    def _generate_question_response(self, text: str) -> str:
        """Genera risposte per domande generiche."""
        if "come funziona" in text or "come si fa" in text:
            return "Per questa domanda specifica, suggerirei una ricerca dettagliata."
        if "perche" in text or "perché" in text:
            return "Interessante quesito. Le ragioni potrebbero essere molteplici."
        if "quando" in text:
            return "Per informazioni precise su tempistiche, meglio verificare fonti specifiche."
        if "dove" in text:
            return "Per localizzazioni precise, una ricerca potrebbe essere utile."
        if "cosa" in text:
            return "Interessante domanda, signore."
        if "chi" in text:
            return "Per dettagli su persone specifiche, una ricerca sarebbe utile."
        
        return "Non ho informazioni specifiche su questo, signore."

    def classify(self, user_text: str) -> dict:
        """Classifica intento usando logica euristica POTENZIATA."""
        return self._heuristic_classify(user_text)

    def pick_best_app(self, target: str, candidates: List[str]) -> Optional[str]:
        """Sceglie app usando fuzzy matching locale."""
        if not candidates:
            return None
        
        target_lower = target.lower()
        
        # Match esatto
        for c in candidates:
            if c.lower() == target_lower:
                return c
        
        # Match parziale
        for c in candidates:
            if target_lower in c.lower() or c.lower() in target_lower:
                return c
        
        # Match parole
        target_words = target_lower.split()
        best_match = None
        best_score = 0
        
        for c in candidates:
            c_lower = c.lower()
            score = sum(1 for word in target_words if word in c_lower)
            if score > best_score:
                best_score = score
                best_match = c
        
        return best_match if best_score > 0 else None

    def _heuristic_classify(self, text: str) -> dict:
        """Classifica intento con pattern matching POTENZIATO."""
        t = text.lower().strip()
        # rimuovi wake word residua
        t = re.sub(r"^(jarvis|service|jervis|jarvis,|service,|jervis,)\s*", "", t)
        
        # ========== CHIUDI APP (NUOVO) ==========
        if any(w in t for w in ["chiudi ", "termina ", "killa ", "ammazza ", "ferma "]):
            for prefix in ["chiudi ", "termina ", "killa ", "ammazza ", "ferma ", "chiudi l'app ", "chiudi il programma "]:
                if prefix in t:
                    target = t.split(prefix, 1)[1].strip()
                    target = re.sub(r"\s*(per favore|grazie|adesso|ora).*$", "", target)
                    if target:
                        return {"intent": "close_app", "target": target}
        
        # ========== APRI APP ==========
        if any(w in t for w in ["apri ", "lancia ", "avvia ", "esegui ", "apri l'applicazione"]):
            for prefix in ["apri ", "lancia ", "avvia ", "esegui ", "apri l'applicazione ", "apri app "]:
                if prefix in t:
                    target = t.split(prefix, 1)[1].strip()
                    target = re.sub(r"\s*(su\s+)?(chrome|google|firefox|edge).*$", "", target)
                    if target:
                        return {"intent": "open_app", "target": target}
        
        # ========== TIMER / ALLARMI (NUOVO) ==========
        if any(w in t for w in ["timer", "cronometro", "sveglia", "allarme", "avvisami"]):
            # Estrai durata
            match = re.search(r"(\d+)\s*(second[oi]|minut[oi]|or[ea])", t)
            if match:
                value = int(match.group(1))
                unit = match.group(2)
                if "second" in unit:
                    seconds = value
                elif "minut" in unit:
                    seconds = value * 60
                elif "or" in unit:
                    seconds = value * 3600
                else:
                    seconds = value
                return {"intent": "timer", "seconds": seconds, "text": text}
        
        # ========== CALCOLATRICE (NUOVO) ==========
        if any(w in t for w in ["calcola", "quanto fa", "quanto e'", "quanto è"]):
            # Estrai espressione matematica
            expr = t
            for prefix in ["calcola ", "quanto fa ", "quanto e' ", "quanto è ", "fammi il calcolo di "]:
                if prefix in expr:
                    expr = expr.split(prefix, 1)[1].strip()
                    break
            return {"intent": "calculate", "expression": expr}
        
        # ========== INFO SISTEMA (NUOVO) ==========
        if any(w in t for w in ["ram", "memoria", "cpu", "processore", "disco", "spazio", "batteria"]):
            info_type = None
            if "ram" in t or "memoria" in t:
                info_type = "ram"
            elif "cpu" in t or "processore" in t:
                info_type = "cpu"
            elif "disco" in t or "spazio" in t:
                info_type = "disk"
            elif "batteria" in t:
                info_type = "battery"
            else:
                info_type = "all"
            return {"intent": "system_info", "type": info_type}
        
        # ========== DATA E ORA (NUOVO) ==========
        if any(w in t for w in ["che ora", "che ore", "ora e'", "ora è", "orario", "che giorno", "data"]):
            return {"intent": "datetime"}
        
        # ========== APPUNTI VOCALI (NUOVO) ==========
        if any(w in t for w in ["annota", "prendi nota", "ricorda", "salva nota", "appunta"]):
            note = t
            for prefix in ["annota ", "prendi nota ", "ricorda ", "ricorda che ", "salva nota ", "appunta "]:
                if prefix in note:
                    note = note.split(prefix, 1)[1].strip()
                    break
            return {"intent": "save_note", "note": note}
        
        if any(w in t for w in ["leggi note", "leggi appunti", "che note", "mostra note"]):
            return {"intent": "read_notes"}
        
        # ========== RICERCA WEB ==========
        if any(w in t for w in ["cerca ", "googla ", "trova su ", "ricerca ", "cerca su google", "cerca su chrome"]):
            q = t
            for prefix in ["cerca su google ", "cerca su chrome ", "cerca su bing ",
                           "cerca su ", "cerca ", "googla ", "trova su google ",
                           "ricerca su google ", "ricerca "]:
                if prefix in q:
                    q = q.split(prefix, 1)[1].strip()
                    break
            return {"intent": "web_search", "query": q}
        
        # ========== AZIONI DI SISTEMA ==========
        if any(w in t for w in ["alza volume", "abbassa volume", "spegni", "riavvia", "chiudi finestra", "muto"]):
            action = None
            if "alza" in t and "volume" in t:
                action = "volume_up"
            elif "abbassa" in t and "volume" in t:
                action = "volume_down"
            elif "muto" in t or "silenzia" in t:
                action = "mute"
            elif "spegni" in t and "pc" in t:
                action = "shutdown"
            elif "riavvia" in t:
                action = "restart"
            elif "blocca" in t:
                action = "lock"
            elif "chiudi finestra" in t or "chiudi la finestra" in t:
                action = "close_window"
            
            if action:
                return {"intent": "system", "action": action}
        
        # Default: chat
        return {"intent": "chat"}
