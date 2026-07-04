# WE.ED.IT v11.0 – Copilot-Anweisungen

## 📌 Projektkontext
- **Zweck**: Automatisierte Musikvideo-Erstellung mit KI und Vintage-Effekten
- **Sprache**: Python 3.10+
- **Hauptdatei**: `weedit/main.py`
- **Abhängigkeiten**: Siehe `requirements.txt`

## 🏗️ Architektur
- **Modular**: Jedes Feature ist in einem eigenen Modul (`weedit/audio/`, `weedit/video/`, etc.)
- **Datenbank**: SQLite (`WeeditDB`) für Clip-Metadaten und RL-State
- **KI-Modelle**: CLIP, LLM (Llama), SentenceTransformer, YAMNet
- **Rendering**: FFmpeg für Video-Verarbeitung

## 🎨 Wichtige Klassen & Funktionen

(Die vollständigen Anweisungen und Beispiele befinden sich in the repository docs and code.)

## ⚠️ Hinweise
FFmpeg-Version: Mindestens 4.4
GPU-Beschleunigung: optional
Scratch-Overlay: Muss Greenscreen (0x00FF00) als Hintergrund haben

