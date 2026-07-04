# WE.ED.IT v11.0
**KI-gestützter Musikvideo-Editor mit Vintage-Effekten**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![FFmpeg](https://img.shields.io/badge/ffmpeg-4.4+-red.svg)](https://ffmpeg.org/)

---

## 🎬 Übersicht
WE.ED.IT ist ein **automatisierter Musikvideo-Editor**, der aus einer Bibliothek von Videoclips und einem Audio-Track ein professionelles Musikvideo erstellt.
Das System nutzt **KI-Modelle** (CLIP, LLM, YAMNet) für:
- **Intelligente Clip-Auswahl** basierend auf Audio-Features (BPM, Energie, Struktur)
- **Vintage-Film-Effekte** (Scratch-Overlay, Farbversatz, Gate-Weave)
- **Lernende Algorithmen** (RL-Bandit für Director-Styles)
- **Skript-basierte Steuerung** (JSON-Szenenbeschreibungen)

---

## ✨ Features

| Feature | Beschreibung |
|---------|--------------|
| **AVD-Emotionsmodell** | Klassifiziert Clips/Songs nach Arousal, Valence, Dominance |
| **CLIP-Embeddings** | Semantische Ähnlichkeit zwischen Audio und Clips |
| **Motion-Vektoren** | Bewegungsfluss zwischen Clips für natürliche Übergänge |
| **Beat-Sync** | Automatische Synchronisation mit dem Rhythmus |
| **Drop-Erkennung** | Erkennung von Bass-Drops für spezielle Effekte |
| **SFX/Adlib-Erkennung** | Automatische Trigger für Sound-Effekte |
| **Vintage-Effekte** | Scratch-Overlay, Gate-Weave, chromatische Aberration |
| **5 Director-Styles** | Cunningham, Gondry, Jonze, Hype Williams, RL-AI |
| **RL-Bandit** | Lernt den besten Stil für jedes Genre |
| **Skript-Engine** | JSON-basierte Szenensteuerung |
| **Multi-Format** | YouTube (16:9) oder TikTok (9:16) |

---

## 🚀 Schnellstart
### 1. Vorraussetzungen
- **Python 3.10+**
- **FFmpeg 4.4+** ([Installationsanleitung](https://ffmpeg.org/download.html))
- **Git** (optional)

### 2. Installation
```bash
# Repository klonen
git clone https://github.com/monarco089-crypto/we.ed.it.la.bat.git
cd we.ed.it.la.bat

# Python virtualenv
python -m venv .venv
source .venv/bin/activate

# Abhängigkeiten (empfohlen: selektiv installieren)
pip install -r requirements.txt
```

Optional (GPU):
```bash
# Optional: GPU-Unterstützung (für CLIP, LLM)
# Installiere die passende torch-version für deine CUDA
pip install torch --extra-index-url https://download.pytorch.org/whl/cu118
```

### 3. Grundlegende Nutzung
```bash
# Einzeltrack rendern (stub)
python weedit/main.py --mp3 song.mp3 --clips /pfad/zu/clips --output /pfad/zu/output

# Mit Vintage-Effekten
python weedit/main.py --mp3 song.mp3 --clips /pfad/zu/clips --output /pfad/zu/output \
    --vintage --scratch-overlay scratch.mp4

# TikTok-Format (9:16)
python weedit/main.py --mp3 song.mp3 --clips /pfad/zu/clips --output /pfad/zu/output \
    --format tiktok

# Alle Optionen anzeigen
python weedit/main.py --help
```

---

## 📂 Projektstruktur

```
weedit/
├── config/          # Konfiguration
│   ├── __init__.py
│   ├── main_config.py   # Config, DirectorStyle
│   └── vintage_fx.py    # Vintage-Effekte
├── db/              # Datenbank
│   ├── __init__.py
│   ├── database.py      # WeeditDB (SQLite)
│   └── lexicon.py       # LearnedLexicon
├── audio/           # Audio-Analyse
│   ├── __init__.py
│   ├── analysis.py      # AudioAnalysis
│   ├── lyrics.py        # Lyrics
│   ├── motion.py        # Motion-Score
│   └── sfx_detection.py # SFX/Adlib/Drop-Erkennung
├── video/           # Video-Verarbeitung
│   ├── __init__.py
│   ├── vsfx.py          # VSFX (Effekte)
│   ├── renderer.py      # Renderer (FFmpeg)
│   └── avd.py           # AVD-Modell
├── models/          # KI-Modelle
│   ├── __init__.py
│   └── registry.py      # ModelRegistry
├── director/        # Clip-Auswahl
│   ├── __init__.py
│   ├── styles.py        # DirectorStyle
│   ├── selector.py      # Director
│   └── rl_bandit.py     # RL-Bandit
├── utils/           # Hilfsfunktionen
│   ├── __init__.py
│   ├── file_utils.py    # Datei-Operationen
│   ├── logging.py       # Logging
│   └── import_utils.py  # Sichere Imports
└── main.py          # Hauptskript
```

---

## 🛠️ Konfiguration (Auszug)

- --clips: Verzeichnis mit Videoclips
- --audio: Pfad zur Audiodatei
- --output: Ausgabepfad
- --db: Datenbankpfad (SQLite)
- --format: youtube / tiktok
- --quality: test / high
- --vintage: Vintage-Effekte aktivieren

---

## 🎨 Vintage-Film-Effekte
WE.ED.IT unterstützt folgende Vintage-Effekte via FFmpeg:

| Effekt | Beschreibung | FFmpeg-Befehl |
|--------|--------------|---------------|
| scratch_overlay | Kratzer/Staub mit Chroma-Key | colorkey=0x00FF00:0.15:0,overlay |
| chromatic_aberration | Farbkanal-Versatz (RGB-Split) | rgbashift=rh=-6:gh=6 |
| gate_weave | Zufälliges Projektor-Zittern | crop=...+6*(rand(0)-0.5):... |
| gate_weave_sine | Sinusförmiges Zittern | crop=...+6*sin(t*1.25):... |

---

## 🤖 KI-Modelle (Kurz)

- CLIP (ViT-B/32) — Bild-Text-Ähnlichkeit (pip install clip)
- Llama (LLM) — Metaphern-Generierung (llama-cpp-python)
- SentenceTransformer — Text-Embeddings
- YAMNet — SFX-Erkennung (tensorflow_hub)
- Aubio — Onset-Detection

---

## 📊 Director-Styles (Beispiele)
- cunningham — präziser Audio-Sync, mechanische Zuckungen
- gondry — analoge Effekte, handgemachte Illusionen
- jonze — organische Bewegung, One-Shot-Ästhetik
- hype_williams — neon, fisheye, hip-hop look
- rl_director — lernt dynamisch

---

## 📚 Beispiele
### Scratch-Overlay erzeugen
```bash
# 1. Scratch-Overlay-Clip (Greenscreen) (example)
ffmpeg -f lavfi -i noise=c0x008000\:d=10\:s=1920x1080 -c:v libx264 -crf 18 -pix_fmt yuv420p scratch_overlay.mp4

# 2. WE.ED.IT mit Scratch-Overlay ausführen
python weedit/main.py --mp3 song.mp3 --clips /pfad/zu/clips --output output.mp4 \
    --vintage --scratch-overlay scratch_overlay.mp4
```

---

## Lizenz
MIT (standard) — passe an wenn du eine andere Lizenz bevorzugst.

