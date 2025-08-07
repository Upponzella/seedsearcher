# 🌱 Seed Searcher - BIP39 Seed Recovery Tool

Ein Python-Tool zur automatischen Suche nach BIP39 Seeds (12 oder 24 Wörter) auf allen verfügbaren Festplatten.

## 📋 Features

- 🔍 **Automatische Festplatten-Erkennung**: Findet alle verfügbaren Laufwerke
- 🌱 **BIP39 Seed-Erkennung**: Erkennt 12 und 24-Wort Seeds
- ⚡ **Multithreading**: Schnelle Suche durch parallele Verarbeitung
- 🛡️ **Sicher**: Nur Lesen, keine Änderungen an Dateien
- 📁 **Intelligente Filterung**: Überspringt System- und versteckte Ordner
- 💾 **Strukturierte Ausgabe**: Speichert Ergebnisse in `seed_found.txt`

## 🚀 Schnellstart

### Voraussetzungen
- Python 3.6 oder höher
- Windows Betriebssystem
- Administrator-Rechte (für vollen Zugriff)

### Installation

1. **Repository klonen:**
```bash
git clone https://github.com/IHR_USERNAME/seedsearcher.git
cd seedsearcher
```

2. **Einfache Ausführung:**
```bash
# Doppelklick auf start_simple_searcher.bat
# ODER manuell:
python opensource/seed_searcher_simple.py
```

## 📁 Projektstruktur

```
seedsearcher/
├── opensource/                 # Hauptquellcode
│   ├── seed_searcher_simple.py # Hauptskript
│   ├── bip39.txt              # BIP39 Wortliste
│   ├── start_simple_searcher.bat # Start-Skript
│   └── README.md              # Detaillierte Dokumentation
├── temp_build/                # Build-Ausgaben
└── README.md                  # Diese Datei
```

## 🔧 Konfiguration

### Anpassbare Parameter in `seed_searcher_simple.py`:

```python
max_workers = 4              # Anzahl paralleler Threads
max_file_size = 10 * 1024 * 1024  # Maximale Dateigröße (10MB)
text_extensions = {'.txt', '.md', '.log', '.cfg', '.ini', '.json', '.xml'}
```

### Ausgeschlossene Ordner:
- `$Recycle.Bin`
- `System Volume Information`
- `Windows`
- `Program Files`
- `Program Files (x86)`

## 📊 Ausgabeformat

Das Tool erstellt eine `seed_found.txt` Datei:

```
=== FOUND SEEDS ===
Date: 2024-01-15 14:30:25
Seeds found: 3

Seed: abandon ability able about above absent absorb abstract absurd abuse access accident
File: C:\Users\User\Desktop\wallet_backup.txt
Line: 15
--------------------------------------------------
```

## 🔍 Wie es funktioniert

1. **Wortliste laden**: Lädt alle 2048 BIP39 Wörter aus `bip39.txt`
2. **Festplatten erkennen**: Findet automatisch alle verfügbaren Laufwerke
3. **Dateien sammeln**: Durchsucht alle Ordner nach Textdateien
4. **Seeds erkennen**: Prüft auf 12 oder 24 Wörter aus der BIP39-Liste
5. **Ergebnisse speichern**: Speichert Fundorte in strukturiertem Format

## ⚠️ Wichtige Hinweise

- **Administrator-Rechte erforderlich** für vollen Zugriff
- **Lange Laufzeit** je nach Festplattengröße (mehrere Stunden möglich)
- **Große Dateien** (>10MB) werden übersprungen
- **Nur Textdateien** werden durchsucht (keine Binärdateien)

## 🛡️ Sicherheit

- Das Tool **liest nur** Dateien, keine Änderungen werden vorgenommen
- Gefundene Seeds werden **nur lokal** gespeichert
- **Keine Netzwerkverbindung** erforderlich
- **Keine Datenübertragung** an externe Server

## 📞 Support

Bei Problemen oder Fragen:

1. Prüfen Sie, ob `bip39.txt` im gleichen Ordner liegt
2. Stellen Sie sicher, dass Python installiert ist
3. Führen Sie das Skript als Administrator aus
4. Erstellen Sie ein Issue auf GitHub

## 🤝 Beitragen

Beiträge sind willkommen! Bitte:

1. Forken Sie das Repository
2. Erstellen Sie einen Feature-Branch
3. Committen Sie Ihre Änderungen
4. Erstellen Sie einen Pull Request

## 📄 Lizenz

Dieses Projekt steht unter der MIT-Lizenz. Siehe [LICENSE](LICENSE) für Details.

## ⚖️ Haftungsausschluss

**WARNUNG**: Dieses Tool ist nur zur Wiederherstellung verlorener Seeds gedacht. 
- Verwenden Sie es nur für Ihre eigenen Seeds
- Bewahren Sie gefundene Seeds sicher auf
- Teilen Sie Seeds niemals mit anderen
- Das Tool ist für Bildungszwecke und legitime Recovery-Zwecke gedacht

---

**Hinweis**: Dieses Tool ist für die Wiederherstellung verlorener Seeds. Bewahren Sie gefundene Seeds sicher auf!
