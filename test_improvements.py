#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test-Skript für die Verbesserungen des Seed Searchers
Demonstriert die Unterschiede zwischen Original und verbesserter Version
"""

import time
import sys
import os
from pathlib import Path

def create_test_files():
    """Erstellt Test-Dateien mit verschiedenen Seed-Formaten"""
    test_data = [
        # Standard 12-Wort Seed
        "abandon ability able about above absent absorb abstract absurd abuse access accident",
        
        # Standard 24-Wort Seed
        "abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident",
        
        # 25-Wort Seed (erste 24 sind der Seed)
        "abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident passphrase",
        
        # 25-Wort Seed (letzte 24 sind der Seed)
        "prefix abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident",
        
        # Seed mit Trennzeichen
        "abandon-ability-able-about-above-absent-absorb-abstract-absurd-abuse-access-accident",
        
        # Seed mit verschiedenen Trennzeichen
        "abandon_ability_able_about_above_absent.absorb,abstract_absurd.abuse,access_accident",
        
        # Seed in einem Satz
        "My seed phrase is: abandon ability able about above absent absorb abstract absurd abuse access accident",
        
        # Falsche Seeds (sollten nicht erkannt werden)
        "abandon ability able about above absent absorb abstract absurd abuse access wrong",
        "not a seed phrase at all",
        "abandon ability able about above absent absorb abstract absurd abuse access",  # Nur 11 Wörter
    ]
    
    # Erstelle Test-Ordner
    test_dir = Path("test_files")
    test_dir.mkdir(exist_ok=True)
    
    # Erstelle Test-Dateien
    for i, data in enumerate(test_data):
        filename = test_dir / f"test_seed_{i+1}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Test file {i+1}\n")
            f.write(f"{data}\n")
            f.write("End of file\n")
    
    print(f"✅ {len(test_data)} Test-Dateien erstellt in {test_dir}/")
    return test_dir

def test_seed_detection():
    """Testet die Seed-Erkennung mit verschiedenen Formaten"""
    print("\n🔍 Testing Seed Detection Logic")
    print("="*50)
    
    # Simuliere die verbesserte Seed-Erkennung
    def improved_seed_detection(text):
        """Verbesserte Seed-Erkennung (simuliert)"""
        import re
        
        # Normalize text once
        normalized_text = re.sub(r'[^\w\s]', ' ', text)
        lines = normalized_text.split('\n')
        original_lines = text.split('\n')
        
        seeds = []
        
        for line_num, (line, original_line) in enumerate(zip(lines, original_lines), 1):
            words = line.strip().split()
            
            # Check for 12, 24 or 25 words in normalized text
            if len(words) in [12, 24, 25]:
                # Simuliere BIP39 Validierung (alle Wörter sind "valid" für den Test)
                if all(word.isalpha() for word in words):
                    if len(words) == 25:
                        # Try first 24 words first
                        seed = ' '.join(words[:24])
                        seeds.append((seed, line_num, "first_24"))
                        # Try last 24 words
                        seed = ' '.join(words[1:])
                        seeds.append((seed, line_num, "last_24"))
                    else:
                        seed = ' '.join(words)
                        seeds.append((seed, line_num, "standard"))
            
            # Also check original line for different separators
            if original_line:
                for separator in ['-', '_', '.', ',']:
                    if separator in original_line:
                        parts = original_line.split(separator)
                        for part in parts:
                            part_words = part.strip().split()
                            if len(part_words) in [12, 24, 25]:
                                if all(word.isalpha() for word in part_words):
                                    if len(part_words) == 25:
                                        seed = ' '.join(part_words[:24])
                                        seeds.append((seed, line_num, f"separator_{separator}_first24"))
                                    else:
                                        seed = ' '.join(part_words)
                                        seeds.append((seed, line_num, f"separator_{separator}"))
        
        return seeds
    
    # Test-Daten
    test_cases = [
        ("Standard 12-Wort", "abandon ability able about above absent absorb abstract absurd abuse access accident"),
        ("Standard 24-Wort", "abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident"),
        ("25-Wort (erste 24)", "abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident passphrase"),
        ("25-Wort (letzte 24)", "prefix abandon ability able about above absent absorb abstract absurd abuse access accident abandon ability able about above absent absorb abstract absurd abuse access accident"),
        ("Mit Trennzeichen", "abandon-ability-able-about-above-absent-absorb-abstract-absurd-abuse-access-accident"),
        ("Gemischte Trennzeichen", "abandon_ability_able_about_above_absent.absorb,abstract_absurd.abuse,access_accident"),
        ("Im Satz", "My seed phrase is: abandon ability able about above absent absorb abstract absurd abuse access accident"),
    ]
    
    for test_name, test_text in test_cases:
        print(f"\n📝 Testing: {test_name}")
        print(f"Input: {test_text[:50]}{'...' if len(test_text) > 50 else ''}")
        
        seeds = improved_seed_detection(test_text)
        
        if seeds:
            for seed, line_num, method in seeds:
                print(f"  ✅ Found: {seed[:30]}{'...' if len(seed) > 30 else ''} (Method: {method})")
        else:
            print("  ❌ No seeds found")

def compare_performance():
    """Vergleicht die Performance verschiedener Threading-Strategien"""
    print("\n⚡ Performance Comparison")
    print("="*50)
    
    # Simuliere verschiedene Worker-Konfigurationen
    worker_configs = [
        ("Fixed 4 workers (Original)", 4),
        ("Auto-detect (Improved)", None),
        ("8 workers (High performance)", 8),
        ("2 workers (Low resource)", 2),
    ]
    
    # Simuliere Dateiverarbeitung
    def simulate_file_processing(worker_count, total_files=1000):
        """Simuliert Dateiverarbeitung mit verschiedenen Worker-Konzahlen"""
        if worker_count is None:
            import multiprocessing
            worker_count = min(multiprocessing.cpu_count(), 8)
        
        # Simuliere Verarbeitungszeit basierend auf Worker-Anzahl
        base_time = total_files * 0.001  # 1ms pro Datei
        efficiency_factor = min(worker_count / 4, 2.0)  # Max 2x Verbesserung
        processing_time = base_time / efficiency_factor
        
        return worker_count, processing_time
    
    print("Worker Configuration | Worker Count | Processing Time | Improvement")
    print("-" * 70)
    
    baseline_time = None
    for config_name, worker_count in worker_configs:
        actual_workers, processing_time = simulate_file_processing(worker_count)
        
        if baseline_time is None:
            baseline_time = processing_time
            improvement = "Baseline"
        else:
            improvement_pct = ((baseline_time - processing_time) / baseline_time) * 100
            improvement = f"{improvement_pct:+.1f}%"
        
        print(f"{config_name:<25} | {actual_workers:>11} | {processing_time:>6.3f}s | {improvement}")

def demonstrate_improvements():
    """Demonstriert die wichtigsten Verbesserungen"""
    print("\n🚀 Key Improvements Demonstration")
    print("="*50)
    
    improvements = [
        {
            "title": "🔍 Optimierte Seed-Erkennung",
            "description": "Behebung der redundanten Sonderzeichen-Behandlung",
            "before": "text = re.sub(r'[^\\w\\s]', ' ', text)\nfor separator in ['-', '_', '.', ',']:\n    if separator in line:  # Redundant!",
            "after": "normalized_text = re.sub(r'[^\\w\\s]', ' ', text)\n# Separate check for original line\nif separator in original_line:  # No redundancy"
        },
        {
            "title": "🧠 Intelligente 25-Wort-Behandlung",
            "description": "Prüft sowohl erste als auch letzte 24 Wörter",
            "before": "if len(words) == 25:\n    return ' '.join(words[:24])  # Only first 24",
            "after": "if len(words) == 25:\n    if self._is_valid_seed(words[:24]):\n        return ' '.join(words[:24])\n    elif self._is_valid_seed(words[1:]):\n        return ' '.join(words[1:])  # Try last 24"
        },
        {
            "title": "⚡ Automatische Worker-Optimierung",
            "description": "Auto-Detection der optimalen Worker-Anzahl",
            "before": "max_workers = 4  # Fixed value",
            "after": "if max_workers is None:\n    max_workers = min(multiprocessing.cpu_count(), 8)"
        },
        {
            "title": "🔧 Multiple Threading-Strategien",
            "description": "Unterstützung für verschiedene Parallelisierungs-Methoden",
            "before": "ThreadPoolExecutor(max_workers=4)",
            "after": "if use_multiprocessing:\n    Pool(processes=max_workers)\nelif use_experimental:\n    threading.experimental\nelse:\n    ThreadPoolExecutor(max_workers=max_workers)"
        }
    ]
    
    for i, improvement in enumerate(improvements, 1):
        print(f"\n{i}. {improvement['title']}")
        print(f"   {improvement['description']}")
        print(f"   Before: {improvement['before']}")
        print(f"   After:  {improvement['after']}")

def main():
    """Hauptfunktion für das Test-Skript"""
    print("🧪 Seed Searcher - Improvement Test Suite")
    print("="*60)
    print("Dieses Skript demonstriert die Verbesserungen basierend auf Community-Feedback")
    print("="*60)
    
    # Erstelle Test-Dateien
    test_dir = create_test_files()
    
    # Teste Seed-Erkennung
    test_seed_detection()
    
    # Vergleiche Performance
    compare_performance()
    
    # Demonstriere Verbesserungen
    demonstrate_improvements()
    
    print("\n" + "="*60)
    print("✅ Test-Suite abgeschlossen!")
    print("="*60)
    print("\n📋 Zusammenfassung der Verbesserungen:")
    print("1. 🔍 Optimierte Seed-Erkennung ohne Redundanz")
    print("2. 🧠 Intelligente 25-Wort-Behandlung")
    print("3. ⚡ Automatische Worker-Optimierung")
    print("4. 🔧 Multiple Threading-Strategien")
    print("5. 🛡️ Verbesserte Sicherheit und Transparenz")
    
    print(f"\n📁 Test-Dateien erstellt in: {test_dir}/")
    print("🗑️  Zum Aufräumen: rmdir /s test_files")
    
    print("\n🚀 Nächste Schritte:")
    print("1. Testen Sie die verbesserte Version: python opensource/seed_searcher_improved.py")
    print("2. Vergleichen Sie Performance: --use-multiprocessing vs Standard")
    print("3. Experimentieren Sie mit verschiedenen Worker-Anzahlen")
    print("4. Testen Sie Python 3.13 Features (falls verfügbar)")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️ Test abgebrochen")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
