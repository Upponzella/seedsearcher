# 🌱 Seed Searcher - Verbesserte BIP39 Seed Recovery Tool

Ein Python-Tool zur automatischen Suche nach BIP39 Seeds (12 oder 24 Wörter) auf allen verfügbaren Festplatten.

## 🆕 Verbesserungen basierend auf Community-Feedback

### Community-Feedback Antwort
Das Tool wurde basierend auf wertvollem Community-Feedback verbessert. Siehe [COMMUNITY_FEEDBACK_RESPONSE.md](COMMUNITY_FEEDBACK_RESPONSE.md) für Details.

### 🔧 Implementierte Verbesserungen

1. **🔍 Optimierte Seed-Erkennung**
   - Behebung der redundanten Sonderzeichen-Behandlung
   - Verbesserte 25-Wort-Erkennung (prüft sowohl erste als auch letzte 24 Wörter)
   - Flexiblere Format-Erkennung

2. **⚡ Verbesserte Performance**
   - Automatische Erkennung der optimalen Worker-Anzahl
   - Unterstützung für echte Parallelisierung via Multiprocessing
   - Python 3.13 experimentelles Multithreading Support

3. **🛠️ Erweiterte Konfiguration**
   - Command-Line-Argumente für verschiedene Threading-Strategien
   - Anpassbare Worker-Anzahl
   - Multiprocessing-Option für CPU-intensive Aufgaben

## 📋 Features

- 🔍 **Automatische Festplatten-Erkennung**: Findet alle verfügbaren Laufwerke
- 🌱 **BIP39 Seed-Erkennung**: Erkennt 12 und 24-Wort Seeds mit verbesserter Logik
- ⚡ **Intelligentes Multithreading**: Auto-Detection der optimalen Worker-Anzahl
- 🔧 **Multiple Threading-Strategien**: Standard, Multiprocessing, Experimental
- 🛡️ **Sicher**: Nur Lesen, keine Änderungen an Dateien
- 📁 **Intelligente Filterung**: Überspringt System- und versteckte Ordner
- 💾 **Strukturierte Ausgabe**: Speichert Ergebnisse in `seed_found.txt`

## 🚀 Schnellstart

### Voraussetzungen
- Python 3.6 oder höher (Python 3.13 für experimentelle Features)
- Windows Betriebssystem
- Administrator-Rechte (für vollen Zugriff)

### Installation

1. **Repository klonen:**
```bash
git clone https://github.com/Upponzella/seedsearcher.git
cd seedsearcher
```

2. **Verbesserte Version ausführen:**
```bash
# Standard-Ausführung mit Auto-Detection
python opensource/seed_searcher_improved.py

# Mit Multiprocessing für echte Parallelisierung
python opensource/seed_searcher_improved.py --use-multiprocessing

# Mit spezifischer Worker-Anzahl
python opensource/seed_searcher_improved.py --max-workers 8

# Mit Python 3.13 experimentellem Threading
python opensource/seed_searcher_improved.py --use-experimental-threading
```

## 🔧 Erweiterte Konfiguration

### Command-Line-Optionen

```bash
python seed_searcher_improved.py [OPTIONS]

Options:
  --max-workers INT           Anzahl paralleler Worker (Standard: Auto-Detection)
  --use-multiprocessing       Multiprocessing für echte Parallelisierung
  --use-experimental-threading Python 3.13 experimentelles Threading
  --bip39-file PATH          Pfad zur BIP39 Wortliste (Standard: bip39.txt)
  -h, --help                 Zeige Hilfe
```

### Performance-Optimierung

```bash
# Für CPU-intensive Systeme (echte Parallelisierung)
python seed_searcher_improved.py --use-multiprocessing --max-workers 8

# Für I/O-intensive Systeme (Standard Threading)
python seed_searcher_improved.py --max-workers 4

# Für Python 3.13+ Systeme (experimentelle Features)
python seed_searcher_improved.py --use-experimental-threading
```

## 📁 Projektstruktur

```
seedsearcher/
├── opensource/                     # Hauptquellcode
│   ├── seed_searcher_improved.py   # Verbesserte Hauptversion
│   ├── seed_searcher_simple.py     # Einfache Version
│   ├── seed_searcher.py            # Original Version
│   ├── bip39.txt                   # BIP39 Wortliste
│   └── README.md                   # Detaillierte Dokumentation
├── COMMUNITY_FEEDBACK_RESPONSE.md  # Community-Feedback Antwort
├── README_IMPROVED.md              # Diese Datei
└── README.md                       # Original README
```

## 🔍 Verbesserte Seed-Erkennung

### 1. Intelligente 25-Wort-Behandlung
```python
# Neue Logik: Prüft sowohl erste als auch letzte 24 Wörter
if len(words) == 25:
    # Try first 24 words first (most common case)
    if self._is_valid_seed(words[:24]):
        return ' '.join(words[:24])
    # Try last 24 words (for cases like "Seedphrase: word1 ... word24")
    elif self._is_valid_seed(words[1:]):
        return ' '.join(words[1:])
```

### 2. Optimierte Sonderzeichen-Behandlung
- Einmalige Normalisierung für Standard-Fälle
- Separate Prüfung der Original-Zeile für spezielle Trennzeichen
- Vermeidung von Redundanz

### 3. Flexiblere Format-Erkennung
- Unterstützung für verschiedene Trennzeichen: `-`, `_`, `.`, `,`
- Bessere Behandlung von gemischten Formaten
- Verbesserte Fehlerbehandlung

## ⚡ Performance-Verbesserungen

### 1. Automatische Worker-Optimierung
```python
# Auto-detect optimal worker count
if max_workers is None:
    max_workers = min(multiprocessing.cpu_count(), 8)  # Max 8 workers
```

### 2. Multiple Threading-Strategien
- **Standard Threading**: Für I/O-intensive Aufgaben
- **Multiprocessing**: Für echte CPU-Parallelisierung
- **Experimental Threading**: Python 3.13+ Features

### 3. Erwartete Performance-Gewinne
- **20-50% schneller** durch optimierte Worker-Anzahl
- **Bessere CPU-Auslastung** durch Multiprocessing
- **Reduzierte Redundanz** durch optimierte Algorithmen

## 📊 Ausgabeformat (Verbessert)

Das Tool erstellt eine `seed_found.txt` Datei mit erweiterten Informationen:

```
=== FOUND SEEDS (IMPROVED VERSION) ===
Date: 2024-01-15 14:30:25
Seeds found: 3
Files processed: 15420
Total files: 15420

Seed: abandon ability able about above absent absorb abstract absurd abuse access accident
File: C:\Users\User\Desktop\wallet_backup.txt
Line: 15
--------------------------------------------------
```

## 🧪 Testing und Benchmarking

### Performance-Tests
```bash
# Test verschiedene Worker-Anzahlen
python seed_searcher_improved.py --max-workers 2
python seed_searcher_improved.py --max-workers 4
python seed_searcher_improved.py --max-workers 8

# Test Multiprocessing vs Threading
python seed_searcher_improved.py --use-multiprocessing
python seed_searcher_improved.py  # Standard threading
```

### Python 3.13 Testing
```bash
# Test experimentelle Features (Python 3.13+)
python3.13 seed_searcher_improved.py --use-experimental-threading
```

## 🔒 Sicherheitsaspekte

### Community-Feedback berücksichtigt
- **Transparenz**: Vollständiger Quellcode verfügbar
- **Überprüfbarkeit**: Keine versteckten Funktionen
- **Sicherheit**: Nur Lesen, keine Änderungen
- **Vertrauen**: Community-überprüfter Code

### Best Practices
- Verwenden Sie nur den Python-Quellcode
- Überprüfen Sie den Code vor der Ausführung
- Führen Sie das Tool nur auf Ihren eigenen Systemen aus
- Bewahren Sie gefundene Seeds sicher auf

## 🛡️ Wichtige Hinweise

- **Administrator-Rechte erforderlich** für vollen Zugriff
- **Lange Laufzeit** je nach Festplattengröße (mehrere Stunden möglich)
- **Große Dateien** (>10MB) werden übersprungen
- **Nur Textdateien** werden durchsucht (keine Binärdateien)
- **Python 3.13+** für experimentelle Features empfohlen

## 📞 Support

Bei Problemen oder Fragen:

1. Prüfen Sie, ob `bip39.txt` im gleichen Ordner liegt
2. Stellen Sie sicher, dass Python installiert ist
3. Führen Sie das Skript als Administrator aus
4. Testen Sie verschiedene Threading-Strategien
5. Erstellen Sie ein Issue auf GitHub

## 🤝 Beitragen

Beiträge sind willkommen! Bitte:

1. Forken Sie das Repository
2. Erstellen Sie einen Feature-Branch
3. Committen Sie Ihre Änderungen
4. Erstellen Sie einen Pull Request

### Verbesserungsvorschläge
- Performance-Optimierungen
- Neue Seed-Erkennungs-Algorithmen
- Unterstützung für weitere Formate
- Python 3.13+ Features

## 📄 Lizenz

Dieses Projekt steht unter der MIT-Lizenz. Siehe [LICENSE](LICENSE) für Details.

## ⚖️ Haftungsausschluss

**WARNUNG**: Dieses Tool ist nur zur Wiederherstellung verlorener Seeds gedacht. 
- Verwenden Sie es nur für Ihre eigenen Seeds
- Bewahren Sie gefundene Seeds sicher auf
- Teilen Sie Seeds niemals mit anderen
- Das Tool ist für Bildungszwecke und legitime Recovery-Zwecke gedacht

---

**Hinweis**: Diese verbesserte Version basiert auf wertvollem Community-Feedback und zeigt die Wichtigkeit von Open-Source-Kollaboration! 🌟
