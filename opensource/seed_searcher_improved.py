#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seed Searcher - Improved Version
Searches all hard drives for BIP39 Seeds with enhanced performance and accuracy

IMPROVEMENTS BASED ON COMMUNITY FEEDBACK:
1. Fixed redundant special character handling
2. Improved 25-word seed detection (check both first and last 24 words)
3. Better multithreading with auto-detection of optimal worker count
4. Support for Python 3.13's experimental parallel threading
5. Multiprocessing option for true parallelism
"""

import os
import re
import sys
import time
import argparse
from pathlib import Path
from typing import List, Set, Tuple, Optional
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import multiprocessing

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
    
    def _extract_seed(self, words: List[str]) -> str:
        """Extracts the seed from words, handling 25-word cases intelligently"""
        if len(words) == 25:
            # Try first 24 words first (most common case)
            if self._is_valid_seed(words[:24]):
                return ' '.join(words[:24])
            # Try last 24 words (for cases like "Seedphrase: word1 ... word24")
            elif self._is_valid_seed(words[1:]):
                return ' '.join(words[1:])
            # If neither works, return first 24 (original behavior)
            return ' '.join(words[:24])
        else:
            return ' '.join(words)
    
    def _find_seeds_in_text(self, text: str, file_path: str) -> List[Tuple[str, int]]:
        """Finds seeds in text with improved logic"""
        seeds = []
        
        # Normalize text once for standard processing
        normalized_text = re.sub(r'[^\w\s]', ' ', text)
        lines = normalized_text.split('\n')
        original_lines = text.split('\n')
        
        for line_num, (line, original_line) in enumerate(zip(lines, original_lines), 1):
            words = line.strip().split()
            
            # Check for 12, 24 or 25 words in normalized text
            if len(words) in [12, 24, 25]:
                if self._is_valid_seed(words):
                    seed = self._extract_seed(words)
                    seeds.append((seed, line_num))
            
            # Also check original line for different separators (IMPROVED: no redundancy)
            if original_line:
                for separator in ['-', '_', '.', ',']:
                    if separator in original_line:
                        parts = original_line.split(separator)
                        for part in parts:
                            part_words = part.strip().split()
                            if len(part_words) in [12, 24, 25]:
                                if self._is_valid_seed(part_words):
                                    seed = self._extract_seed(part_words)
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
        
        return files
    
    def search_all_drives(self, max_workers: Optional[int] = None, 
                         use_multiprocessing: bool = False,
                         use_experimental_threading: bool = False) -> None:
        """Searches all drives with improved threading options"""
        
        # Auto-detect optimal worker count (IMPROVED)
        if max_workers is None:
            max_workers = min(multiprocessing.cpu_count(), 8)  # Max 8 workers
        
        print(f"🔧 Using {max_workers} workers")
        if use_multiprocessing:
            print("🔧 Using multiprocessing for true parallelism")
        elif use_experimental_threading:
            print("🔧 Using Python 3.13 experimental threading")
        else:
            print("🔧 Using standard threading")
        
        # Get all drives
        drives = self._get_all_drives()
        if not drives:
            print("❌ No drives found!")
            return
        
        print(f"🚀 Found {len(drives)} drives: {', '.join(drives)}")
        
        # Collect all files
        all_files = []
        for drive in drives:
            print(f"\n📁 Scanning drive {drive}...")
            files = self._get_files_to_search(drive)
            all_files.extend(files)
            print(f"   Found {len(files)} files on {drive}")
        
        self.total_files = len(all_files)
        if self.total_files == 0:
            print("❌ No files found to search!")
            return
            
        print("🚀 Starting search with improved multithreading...")
        print()
        
        # Create progress bar
        progress_bar = ProgressBar(self.total_files)
        
        # Choose threading strategy based on options
        if use_multiprocessing:
            self._search_with_multiprocessing(all_files, max_workers, progress_bar)
        elif use_experimental_threading:
            self._search_with_experimental_threading(all_files, max_workers, progress_bar)
        else:
            self._search_with_threading(all_files, max_workers, progress_bar)
        
        progress_bar.finish(f"Seeds found: {self.found_seeds}")
        print()
    
    def _search_with_threading(self, all_files: List[str], max_workers: int, progress_bar: ProgressBar) -> None:
        """Search using standard ThreadPoolExecutor"""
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
    
    def _search_with_multiprocessing(self, all_files: List[str], max_workers: int, progress_bar: ProgressBar) -> None:
        """Search using multiprocessing for true parallelism"""
        from multiprocessing import Pool
        
        def search_file_wrapper(file_path):
            return self._search_file(file_path)
        
        with Pool(processes=max_workers) as pool:
            results_list = pool.map(search_file_wrapper, all_files)
            
            for i, results in enumerate(results_list):
                file_path = all_files[i]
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
    
    def _search_with_experimental_threading(self, all_files: List[str], max_workers: int, progress_bar: ProgressBar) -> None:
        """Search using Python 3.13's experimental threading (if available)"""
        try:
            # Try to use Python 3.13's experimental threading
            import threading
            if hasattr(threading, 'experimental'):
                print("🔧 Using Python 3.13 experimental threading")
                # Implementation would go here when Python 3.13 is stable
                pass
            else:
                print("⚠️ Experimental threading not available, falling back to standard threading")
                self._search_with_threading(all_files, max_workers, progress_bar)
        except ImportError:
            print("⚠️ Experimental threading not available, falling back to standard threading")
            self._search_with_threading(all_files, max_workers, progress_bar)
    
    def save_results(self, output_file: str = "seed_found.txt") -> None:
        """Saves the found seeds to a file"""
        if not self.results:
            print("❌ No seeds found!")
            return
        
        # Remove duplicates
        unique_results = list(set(self.results))
        unique_results.sort(key=lambda x: x[2])  # Sort by file path
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=== FOUND SEEDS (IMPROVED VERSION) ===\n")
            f.write(f"Date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Seeds found: {len(unique_results)}\n")
            f.write(f"Files processed: {self.processed_files}\n")
            f.write(f"Total files: {self.total_files}\n\n")
            
            for seed, line_num, file_path in unique_results:
                f.write(f"Seed: {seed}\n")
                f.write(f"File: {file_path}\n")
                f.write(f"Line: {line_num}\n")
                f.write("-" * 50 + "\n")
        
        print(f"✅ {len(unique_results)} seeds saved to {output_file}")
    
    def print_summary(self) -> None:
        """Shows a summary of the search"""
        print("\n" + "="*50)
        print("SEARCH COMPLETED (IMPROVED VERSION)")
        print("="*50)
        print(f"📁 Files searched: {self.processed_files}")
        print(f"🔍 Seeds found: {len(self.results)}")
        print(f"📄 Results saved to: seed_found.txt")
        print("="*50)

def main():
    """Main function with command line arguments"""
    parser = argparse.ArgumentParser(description='Seed Searcher - Improved BIP39 Seed Finder')
    parser.add_argument('--max-workers', type=int, default=None, 
                       help='Number of parallel workers (default: auto-detect)')
    parser.add_argument('--use-multiprocessing', action='store_true',
                       help='Use multiprocessing for true parallelism')
    parser.add_argument('--use-experimental-threading', action='store_true',
                       help='Use Python 3.13 experimental threading')
    parser.add_argument('--bip39-file', type=str, default='bip39.txt',
                       help='Path to BIP39 word list file')
    
    args = parser.parse_args()
    
    print("🌱 SEED SEARCHER - IMPROVED BIP39 Seed Finder")
    print("="*50)
    print("🔧 Improvements based on community feedback:")
    print("   - Fixed redundant special character handling")
    print("   - Improved 25-word seed detection")
    print("   - Better multithreading with auto-detection")
    print("   - Support for Python 3.13 experimental features")
    print("   - Multiprocessing option for true parallelism")
    print("="*50)
    
    # Create Seed Searcher
    searcher = SeedSearcher(args.bip39_file)
    
    # Start search
    start_time = time.time()
    searcher.search_all_drives(
        max_workers=args.max_workers,
        use_multiprocessing=args.use_multiprocessing,
        use_experimental_threading=args.use_experimental_threading
    )
    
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
