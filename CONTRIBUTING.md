# 🤝 Beitragen zu Seed Searcher

Vielen Dank für Ihr Interesse, zu diesem Projekt beizutragen! 

## 📋 Wie Sie beitragen können

### 🐛 Fehler melden

1. Überprüfen Sie, ob das Problem bereits in den [Issues](https://github.com/IHR_USERNAME/seedsearcher/issues) gemeldet wurde
2. Erstellen Sie ein neues Issue mit:
   - Klare Beschreibung des Problems
   - Schritte zur Reproduktion
   - Erwartetes vs. tatsächliches Verhalten
   - Systeminformationen (Windows-Version, Python-Version)

### 💡 Feature-Anfragen

1. Beschreiben Sie das gewünschte Feature
2. Erklären Sie, warum es nützlich wäre
3. Schlagen Sie eine mögliche Implementierung vor

### 🔧 Code-Beiträge

#### Voraussetzungen

- Python 3.6+
- Git
- Grundkenntnisse in Python

#### Entwicklungsumgebung einrichten

1. **Repository forken:**
```bash
git clone https://github.com/IHR_USERNAME/seedsearcher.git
cd seedsearcher
```

2. **Branch erstellen:**
```bash
git checkout -b feature/ihre-feature-beschreibung
```

3. **Änderungen vornehmen:**
   - Folgen Sie den Coding-Standards
   - Testen Sie Ihre Änderungen
   - Aktualisieren Sie die Dokumentation

4. **Commits erstellen:**
```bash
git add .
git commit -m "feat: beschreibung der änderung"
```

5. **Pull Request erstellen:**
   - Beschreiben Sie Ihre Änderungen
   - Verlinken Sie relevante Issues
   - Fügen Sie Screenshots hinzu (falls relevant)

## 📝 Coding-Standards

### Python-Code

- **PEP 8** befolgen
- **Type Hints** verwenden
- **Docstrings** für alle Funktionen
- **Kommentare** für komplexe Logik

### Commit-Nachrichten

Verwenden Sie das [Conventional Commits](https://www.conventionalcommits.org/) Format:

```
feat: neue funktion hinzufügen
fix: bug in seed-erkennung beheben
docs: readme aktualisieren
style: code-formatierung verbessern
refactor: funktion umstrukturieren
test: tests hinzufügen
```

### Pull Request Checklist

- [ ] Code folgt den Coding-Standards
- [ ] Tests wurden hinzugefügt/aktualisiert
- [ ] Dokumentation wurde aktualisiert
- [ ] Commit-Nachrichten sind klar und beschreibend
- [ ] Keine sensiblen Daten im Code

## 🛡️ Sicherheitsrichtlinien

### Wichtige Regeln

1. **Keine Seeds im Code**: Niemals echte Seeds oder private Schlüssel committen
2. **Sicherheitsprüfungen**: Alle Änderungen müssen sicherheitsrelevant geprüft werden
3. **Datenverschlüsselung**: Sensible Daten müssen verschlüsselt werden
4. **Zugriffskontrolle**: Nur notwendige Berechtigungen verwenden

### Sicherheits-Checkliste

- [ ] Keine hardcodierten Secrets
- [ ] Keine Debug-Ausgaben von Seeds
- [ ] Sichere Datei-Operationen
- [ ] Proper Error Handling
- [ ] Keine Netzwerk-Kommunikation ohne Notwendigkeit

## 📚 Dokumentation

### Code-Dokumentation

- **Docstrings** für alle Klassen und Funktionen
- **Inline-Kommentare** für komplexe Algorithmen
- **README-Updates** bei neuen Features

### Benutzer-Dokumentation

- **Installationsanweisungen** aktualisieren
- **Beispiele** hinzufügen
- **Troubleshooting** erweitern

## 🧪 Tests

### Test-Richtlinien

- **Unit Tests** für alle neuen Funktionen
- **Integration Tests** für End-to-End-Szenarien
- **Performance Tests** für große Dateien
- **Security Tests** für Seed-Handling

### Test-Ausführung

```bash
# Unit Tests
python -m pytest tests/

# Code Coverage
python -m pytest --cov=opensource tests/

# Performance Tests
python tests/test_performance.py
```

## 🚀 Release-Prozess

### Versionierung

Verwenden Sie [Semantic Versioning](https://semver.org/):

- **MAJOR**: Breaking Changes
- **MINOR**: Neue Features (rückwärtskompatibel)
- **PATCH**: Bug Fixes

### Release-Checkliste

- [ ] Alle Tests bestehen
- [ ] Dokumentation aktualisiert
- [ ] Changelog erstellt
- [ ] Version-Tag erstellt
- [ ] Release Notes geschrieben

## 📞 Support

### Hilfe bekommen

- **Issues**: Für Bugs und Feature-Requests
- **Discussions**: Für Fragen und Diskussionen
- **Wiki**: Für detaillierte Dokumentation

### Community-Richtlinien

- **Respektvoll** sein
- **Konstruktiv** bleiben
- **Hilfsbereit** sein
- **Geduldig** sein

## 🙏 Danksagung

Vielen Dank an alle Beiträger, die dieses Projekt unterstützen!

---

**Hinweis**: Bitte beachten Sie, dass dieses Tool für legitime Recovery-Zwecke gedacht ist. Missbrauch wird nicht toleriert.
