# 🤖 JARVIS DESKTOP OFFLINE

**Assistente vocale italiano COMPLETAMENTE OFFLINE** con riconoscimento vocale Vosk, controllo app e sistema, timer, calcolatrice e molto altro.

## ⚡ Caratteristiche

### 🎯 100% Offline
- ✅ **Nessuna connessione internet richiesta**
- ✅ **Risposte istantanee** (nessun blocco o attesa)
- ✅ **Privacy totale** (tutto rimane sul tuo PC)
- ✅ **Funziona ovunque** (anche senza rete)

### 🚀 Funzionalità

#### 📱 Controllo Applicazioni
- **Apri app**: `Jarvis apri Spotify / Chrome / Discord / ...`
- **Chiudi app** (NUOVO): `Jarvis chiudi Chrome / Spotify / ...`
- Riconoscimento intelligente con fuzzy matching

#### ⏰ Timer e Allarmi (NUOVO)
- `Jarvis timer 5 minuti`
- `Jarvis timer 30 secondi`
- `Jarvis sveglia tra 1 ora`

#### 🧮 Calcolatrice Vocale (NUOVO)
- `Jarvis calcola 25 per 4`
- `Jarvis quanto fa 100 diviso 8`
- Supporta +, -, *, /, parentesi, potenze

#### 💻 Informazioni Sistema (NUOVO)
- `Jarvis quanta RAM ho?`
- `Jarvis quanto spazio disco?`
- `Jarvis quanto usa la CPU?`
- `Jarvis livello batteria?`

#### 📝 Appunti Vocali (NUOVO)
- `Jarvis annota comprare il latte`
- `Jarvis prendi nota chiamare Mario domani`
- `Jarvis leggi le mie note`

#### 🕐 Data e Ora (NUOVO)
- `Jarvis che ore sono?`
- `Jarvis che giorno è oggi?`

#### 🔧 Controllo Sistema
- Volume: `Jarvis alza/abbassa volume`, `Jarvis muto`
- Finestre: `Jarvis chiudi finestra`
- PC: `Jarvis spegni/riavvia/blocca il PC`

#### 🔍 Ricerca Web
- `Jarvis cerca come fare la carbonara`
- Apre Google con la ricerca

#### 💬 Conversazione
- Risponde a domande generiche
- Personalità sarcastica stile Iron Man
- Wake word attivabile/disattivabile a voce

---

## 📦 Installazione (2 minuti)

### Requisiti
- **Windows 10/11**
- **Python 3.8+** → [Scarica qui](https://www.python.org/downloads/)
  - Durante l'installazione: **spunta "Add Python to PATH"**
- **Microfono funzionante**

### Procedura

1. **Estrai questa cartella** dove preferisci (es. `C:\Jarvis`)

2. **Doppio click su `install.bat`**
   - Crea ambiente virtuale Python
   - Installa tutte le dipendenze
   - Scarica modello Vosk per STT offline (~40MB)

3. **Aspetta il completamento** (1-2 minuti)

4. **Fatto!** Avvia con `run.bat`

---

## 🎮 Utilizzo

### Avvio
Doppio click su **`run.bat`**

### Comandi Vocali

Jarvis ti ascolta sempre (o con wake word "Jarvis" se abilitata):

```
# Controllo App
Jarvis apri Spotify
Jarvis chiudi Chrome

# Timer
Jarvis timer 10 minuti

# Calcoli
Jarvis calcola 15 per 3

# Sistema
Jarvis quanta RAM ho?
Jarvis che ore sono?

# Note
Jarvis annota studiare per esame
Jarvis leggi le mie note

# Volume
Jarvis alza il volume
Jarvis muto

# Ricerca
Jarvis cerca ricetta tiramisù

# Wake Word
Jarvis disattiva wake word  → ascolto continuo
Jarvis attiva wake word     → richiede "Jarvis" prima di ogni comando

# Uscita
Jarvis stop
```

---

## ⚙️ Configurazione

Modifica il file **`.env`** per personalizzare:

```env
# Wake word on/off
WAKE_WORD_ENABLED=true
WAKE_WORD=jarvis

# Voce (velocità e volume)
TTS_RATE=190
TTS_VOLUME=0.9
```

---

## 🆚 Differenze con Versione Originale

| Caratteristica | Originale | Offline Potenziato |
|----------------|-----------|--------------------|
| **STT** | Google (richiede internet) | Vosk (100% offline) |
| **Blocchi/Lag** | Sì (chiamate API) | No (tutto locale) |
| **Chiudi app** | ❌ | ✅ |
| **Timer** | ❌ | ✅ |
| **Calcolatrice** | ❌ | ✅ |
| **Info sistema** | ❌ | ✅ |
| **Note vocali** | ❌ | ✅ |
| **Privacy** | Dati inviati a Google | 100% locale |
| **Velocità** | Dipende da internet | Istantaneo |

---

## 🔧 Risoluzione Problemi

### Microfono non rilevato
- Verifica nelle impostazioni audio di Windows
- Imposta il microfono come dispositivo predefinito

### "Modello Vosk non trovato"
- Riesegui `install.bat` e accetta il download
- Oppure scarica manualmente:
  1. [Modello italiano](https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip)
  2. Estrai nella cartella `models/`

### Voce robotica o veloce
- Modifica `TTS_RATE` in `.env` (valori: 100-250)

### "Python non trovato"
- Reinstalla Python e **spunta "Add Python to PATH"**

---

## 📂 Struttura Progetto

```
jarvis_offline/
├── jarvis_offline.py           # Main loop
├── ai_brain_enhanced.py        # Classificazione intent potenziata
├── voice_offline.py            # STT Vosk + TTS pyttsx3
├── app_finder_enhanced.py      # Trova/apri/chiudi app
├── system_actions_enhanced.py  # Azioni sistema + nuove funzioni
├── config.py                   # Configurazione
├── requirements.txt            # Dipendenze Python
├── .env                        # Configurazione utente
├── install.bat                 # Installer automatico
├── run.bat                     # Avvio rapido
├── models/                     # Modelli Vosk (scaricati automaticamente)
└── notes/                      # Note vocali salvate
```

---

## 🎯 Performance

- **Tempo risposta**: <100ms (vs 1-3s con API)
- **RAM utilizzata**: ~150MB
- **CPU idle**: <5%
- **Dimensione totale**: ~100MB (con modello Vosk)

---

## 🚀 Prossimi Sviluppi

- [ ] Supporto comandi personalizzati
- [ ] Automazioni ("quando apro Chrome, apri anche Spotify")
- [ ] Traduzione offline base
- [ ] Promemoria ricorrenti
- [ ] Controllo finestre avanzato

---

## 📜 Licenza

Open Source - Modificabile e distribuibile liberamente

---

## 🙏 Crediti

- **Vosk** per STT offline
- **pyttsx3** per TTS
- **RapidFuzz** per fuzzy matching
- **psutil** per info sistema

---

**Versione**: 2.0 Offline Potenziato  
**Autore Originale**: angelxquotess  
**Fork Ottimizzato**: Jarvis Offline Enhanced
