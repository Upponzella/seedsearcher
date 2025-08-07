#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seed Searcher - Searches all hard drives for BIP39 Seeds
Finds 12 or 24 word seeds and saves the locations
"""

import os
import re
import sys
import time
from pathlib import Path
from typing import List, Set, Tuple
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

class ProgressBar:
    """Visual progress display"""
    def __init__(self, total: int, width: int = 50):
        self.total = total
        self.width = width
        self.current = 0
        self.start_time = time.time()
        self.lock = threading.Lock()
        self.last_update = 0
    
    def update(self, current: int, status: str = ""):
        """Updates the progress display (only every 0.5 seconds)"""
        with self.lock:
            self.current = current
            current_time = time.time()
            
            # Update only every 0.5 seconds to avoid flickering
            if current_time - self.last_update < 0.5 and current < self.total:
                return
            
            self.last_update = current_time
            percentage = (current / self.total) * 100 if self.total > 0 else 0
            filled = int(self.width * current // self.total)
            bar = "█" * filled + "░" * (self.width - filled)
            
            # Calculate remaining time
            elapsed = time.time() - self.start_time
            if current > 0:
                eta = (elapsed / current) * (self.total - current)
                eta_str = f"ETA: {eta:.0f}s"
            else:
                eta_str = "ETA: --"
            
            # Clear previous line and show new status
            print(f"\r[{bar}] {percentage:5.1f}% | {current}/{self.total} | {eta_str} | {status}", end="", flush=True)
    
    def finish(self, status: str = "Completed"):
        """Finishes the progress display"""
        with self.lock:
            elapsed = time.time() - self.start_time
            print(f"\r{'█' * self.width} 100.0% | {self.total}/{self.total} | Duration: {elapsed:.0f}s | {status}")

class SeedSearcher:
    def __init__(self, bip39_file: str = "bip39.txt"):
        """Initializes the Seed Searcher with the BIP39 word list"""
        self.bip39_words = self._load_bip39_words(bip39_file)
        self.results = []
        self.lock = threading.Lock()
        self.processed_files = 0
        self.total_files = 0
        self.current_drive = ""
        self.current_file = ""
        self.found_seeds = 0
        self.last_progress_update = 0
        
    def _load_bip39_words(self, bip39_file: str) -> Set[str]:
        """Loads the BIP39 word list"""
        try:
            with open(bip39_file, 'r', encoding='utf-8') as f:
                words = {line.strip().lower() for line in f if line.strip()}
            print(f"✅ {len(words)} BIP39 words loaded")
            return words
        except FileNotFoundError:
            print(f"❌ Error: {bip39_file} not found!")
            sys.exit(1)
    
    def _is_valid_seed(self, words: List[str]) -> bool:
        """Checks if a word list is a valid BIP39 seed"""
        # BIP39 seeds have 12, 24 or 25 words (25 = 24 seed + 1 passphrase)
        if len(words) not in [12, 24, 25]:
            return False
        
        # For 25 words: Check only the first 24 as seed
        seed_words = words[:24] if len(words) == 25 else words
        
        # All seed words must be in the BIP39 list
        return all(word.lower() in self.bip39_words for word in seed_words)
    
    def _find_seeds_in_text(self, text: str, file_path: str) -> List[Tuple[str, int]]:
        """Finds seeds in text"""
        seeds = []
        
        # Remove special characters and normalize text
        text = re.sub(r'[^\w\s]', ' ', text)
        lines = text.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            words = line.strip().split()
            
            # Check for 12, 24 or 25 words
            if len(words) in [12, 24, 25]:
                if self._is_valid_seed(words):
                    # For 25 words: Show only the first 24 as seed
                    if len(words) == 25:
                        seed = ' '.join(words[:24])
                        seeds.append((seed, line_num))
                    else:
                        seed = ' '.join(words)
                        seeds.append((seed, line_num))
            
            # Also check for seeds with other separators
            for separator in ['-', '_', '.', ',']:
                if separator in line:
                    parts = line.split(separator)
                    for part in parts:
                        words = part.strip().split()
                        if len(words) in [12, 24, 25]:
                            if self._is_valid_seed(words):
                                # For 25 words: Show only the first 24 as seed
                                if len(words) == 25:
                                    seed = ' '.join(words[:24])
                                    seeds.append((seed, line_num))
                                else:
                                    seed = ' '.join(words)
                                    seeds.append((seed, line_num))
        
        return seeds
    
    def _search_file(self, file_path: str) -> List[Tuple[str, int, str]]:
        """Searches a single file for seeds"""
        try:
            # Skip files that are too large (> 10MB)
            if os.path.getsize(file_path) > 10 * 1024 * 1024:
                return []
            
            # Skip binary files
            text_extensions = {'.md', '.log', '.cfg', '.ini', '.json', '.xml', 
                             '.html', '.htm', '.css', '.js', '.py', '.java',
                             '.cpp', '.c', '.h', '.php', '.rb', '.go', '.rs', '.swift'}
            
            if Path(file_path).suffix.lower() not in text_extensions:
                return []
            
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            seeds = self._find_seeds_in_text(content, file_path)
            return [(seed, line_num, file_path) for seed, line_num in seeds]
            
        except Exception as e:
            # Ignore file access errors
            return []
    
    def _get_all_drives(self) -> List[str]:
        """Gets all available hard drives"""
        drives = []
        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            drive = f"{letter}:\\"
            if os.path.exists(drive):
                drives.append(drive)
        return drives
    
    def _get_files_to_search(self, root_path: str) -> List[str]:
        """Collects all files to search"""
        files = []
        file_count = 0
        try:
            for root, dirs, filenames in os.walk(root_path):
                # Skip system and hidden folders
                dirs[:] = [d for d in dirs if not d.startswith('.') and 
                          d not in ['$Recycle.Bin', 'System Volume Information', 
                                   'Windows', 'Program Files', 'Program Files (x86)']]
                
                for filename in filenames:
                    file_path = os.path.join(root, filename)
                    files.append(file_path)
                    file_count += 1
                    
                    # Show progress when collecting every 100 files
                    if file_count % 100 == 0:
                        print(f"\r   📁 Collecting files... {file_count} found", end="", flush=True)
                    
        except PermissionError:
            # Ignore folders without access rights
            pass
        except Exception:
            pass
        
        print(f"\r   ✅ {len(files)} files found")
        return files
    
    def search_all_drives(self, max_workers: int = 4) -> None:
        """Searches all hard drives for seeds"""
        drives = self._get_all_drives()
        print(f"🔍 Searching {len(drives)} hard drives: {', '.join(drives)}")
        print()
        
        all_files = []
        for i, drive in enumerate(drives, 1):
            print(f"📁 [{i}/{len(drives)}] Collecting files from {drive}...")
            files = self._get_files_to_search(drive)
            all_files.extend(files)
        
        self.total_files = len(all_files)
        print(f"\n📊 Total {self.total_files} files to search")
        
        if self.total_files == 0:
            print("❌ No files found!")
            return
            
        print("🚀 Starting search with multithreading...")
        print()
        
        # Create progress bar
        progress_bar = ProgressBar(self.total_files)
        
        # Search files with threading
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_file = {executor.submit(self._search_file, file_path): file_path 
                            for file_path in all_files}
            
            for future in as_completed(future_to_file):
                file_path = future_to_file[future]
                try:
                    results = future.result()
                    with self.lock:
                        self.results.extend(results)
                        self.processed_files += 1
                        self.found_seeds += len(results)
                        
                        # Update progress display
                        status = f"Seeds: {self.found_seeds}"
                        if results:
                            status += f" | New find in: {os.path.basename(file_path)}"
                            print(f"\n🎯 Seed found in: {os.path.basename(file_path)}")
                        
                        progress_bar.update(self.processed_files, status)
                        
                except Exception as e:
                    with self.lock:
                        self.processed_files += 1
                        progress_bar.update(self.processed_files, f"Error: {os.path.basename(file_path)}")
        
        progress_bar.finish(f"Seeds found: {self.found_seeds}")
        print()
    
    def save_results(self, output_file: str = "seed_found.txt") -> None:
        """Saves the found seeds to a file"""
        if not self.results:
            print("❌ No seeds found!")
            return
        
        # Remove duplicates
        unique_results = list(set(self.results))
        unique_results.sort(key=lambda x: x[2])  # Sort by file path
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=== FOUND SEEDS ===\n")
            f.write(f"Date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Seeds found: {len(unique_results)}\n\n")
            
            for seed, line_num, file_path in unique_results:
                f.write(f"Seed: {seed}\n")
                f.write(f"File: {file_path}\n")
                f.write(f"Line: {line_num}\n")
                f.write("-" * 50 + "\n")
        
        print(f"✅ {len(unique_results)} seeds saved to {output_file}")
    
    def print_summary(self) -> None:
        """Shows a summary of the search"""
        print("\n" + "="*50)
        print("SEARCH COMPLETED")
        print("="*50)
        print(f"📁 Files searched: {self.processed_files}")
        print(f"🔍 Seeds found: {len(self.results)}")
        print(f"📄 Results saved to: seed_found.txt")
        print("="*50)

def main():
    """Main function"""
    print("🌱 SEED SEARCHER - BIP39 Seed Finder")
    print("="*50)
    
    # Create Seed Searcher
    searcher = SeedSearcher()
    
    # Start search
    start_time = time.time()
    searcher.search_all_drives()
    
    # Save results
    searcher.save_results()
    
    # Show summary
    end_time = time.time()
    duration = end_time - start_time
    print(f"⏱️ Search completed in {duration:.1f} seconds")
    searcher.print_summary()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️ Search aborted by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1) 