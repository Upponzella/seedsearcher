#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seed Searcher Installer - Installs the program to C:\SeedSearcher
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def main():
    """Main installer function"""
    print("🌱 Seed Searcher Installer")
    print("="*40)
    
    # Set installation directory
    install_dir = "C:\\SeedSearcher"
    install_path = Path(install_dir)
    
    try:
        # Create installation directory
        print(f"Creating installation directory: {install_path}")
        install_path.mkdir(parents=True, exist_ok=True)
        
        # Get the directory where this executable is located
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            base_path = Path(sys._MEIPASS)
        else:
            # Running as script
            base_path = Path(__file__).parent
        
        print(f"Looking for files in: {base_path}")
        
        # List of files to copy
        files_to_copy = [
            "seed_searcher_simple.exe",
            "seed_searcher.exe",
            "bip39.txt",
            "README.md"
        ]
        
        # Copy files
        for file_name in files_to_copy:
            src = base_path / file_name
            dst = install_path / file_name
            
            print(f"Copying {file_name}...")
            if src.exists():
                shutil.copy2(src, dst)
                print(f"✅ {file_name} copied successfully")
            else:
                print(f"❌ {file_name} not found at {src}")
        
        # Create batch files
        create_batch_files(install_path)
        
        # Create desktop shortcuts
        create_desktop_shortcuts(install_path)
        
        print("\n✅ Installation completed successfully!")
        print(f"📁 Program installed to: {install_path}")
        print("🖥️ Desktop shortcuts created!")
        print("\n🚀 You can now run the program from:")
        print("   - Desktop shortcuts")
        print("   - C:\\SeedSearcher folder")
        
        input("\nPress Enter to exit...")
        
    except Exception as e:
        print(f"❌ Installation failed: {e}")
        input("Press Enter to exit...")

def create_batch_files(install_path):
    """Create batch files for easy execution"""
    print("Creating batch files...")
    
    # Simple version batch
    simple_batch = """@echo off
chcp 65001 >nul
cd /d "C:\SeedSearcher"
echo.
echo ========================================
echo    SEED SEARCHER - Simple Version
echo ========================================
echo.
echo Starting search for BIP39 seeds...
echo.
seed_searcher_simple.exe
echo.
echo Press any key to exit...
pause >nul
"""
    
    # Multithreading version batch
    multi_batch = """@echo off
chcp 65001 >nul
cd /d "C:\SeedSearcher"
echo.
echo ========================================
echo    SEED SEARCHER - Multithreading Version
echo ========================================
echo.
echo Starting search for BIP39 seeds...
echo.
seed_searcher.exe
echo.
echo Press any key to exit...
pause >nul
"""
    
    # Write batch files
    with open(install_path / "start_simple_searcher.bat", "w", encoding="utf-8") as f:
        f.write(simple_batch)
    
    with open(install_path / "start_seed_searcher.bat", "w", encoding="utf-8") as f:
        f.write(multi_batch)
    
    print("✅ Batch files created")

def create_desktop_shortcuts(install_path):
    """Create desktop shortcuts"""
    print("Creating desktop shortcuts...")
    
    desktop_path = Path.home() / "Desktop"
    
    # Create shortcut for simple version
    simple_shortcut = f"""@echo off
cd /d "C:\SeedSearcher"
start_searcher_simple.exe
"""
    
    # Create shortcut for multithreading version
    multi_shortcut = f"""@echo off
cd /d "C:\SeedSearcher"
start_seed_searcher.exe
"""
    
    # Write shortcut files
    with open(desktop_path / "seed_searcher.bat", "w", encoding="utf-8") as f:
        f.write(simple_shortcut)
    
    with open(desktop_path / "seed_searcher_simple.bat", "w", encoding="utf-8") as f:
        f.write(multi_shortcut)
    
    print("✅ Desktop shortcuts created")

if __name__ == "__main__":
    main()
