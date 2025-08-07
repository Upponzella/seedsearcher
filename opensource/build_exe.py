#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build Script for Seed Searcher - Creates executable .exe files
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        print("✅ PyInstaller is installed")
        return True
    except ImportError:
        print("❌ PyInstaller not found!")
        print("Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install PyInstaller")
            return False

def build_exe(script_name: str, exe_name: str, icon: str = None):
    """Build an executable from a Python script"""
    print(f"\n🔨 Building {exe_name}.exe from {script_name}...")
    
    cmd = [
        "pyinstaller",
        "--onefile",  # Single executable
        "--noconsole",  # No console window (optional)
        "--name", exe_name,
        "--distpath", "dist",
        "--workpath", "build",
        "--specpath", "build"
    ]
    
    if icon:
        cmd.extend(["--icon", icon])
    
    cmd.append(script_name)
    
    try:
        subprocess.check_call(cmd)
        print(f"✅ {exe_name}.exe created successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to build {exe_name}.exe: {e}")
        return False

def create_batch_files():
    """Create batch files for the executables"""
    
    # Simple version batch file
    simple_batch = """@echo off
chcp 65001 >nul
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
    
    # Multithreading version batch file
    multi_batch = """@echo off
chcp 65001 >nul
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
    
    with open("dist/start_simple_searcher.bat", "w", encoding="utf-8") as f:
        f.write(simple_batch)
    
    with open("dist/start_seed_searcher.bat", "w", encoding="utf-8") as f:
        f.write(multi_batch)
    
    print("✅ Batch files created!")

def copy_files():
    """Copy necessary files to dist folder"""
    files_to_copy = ["bip39.txt", "README.md"]
    
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, "dist/")
            print(f"✅ Copied {file} to dist/")
        else:
            print(f"⚠️ {file} not found, skipping...")

def main():
    """Main build function"""
    print("🌱 SEED SEARCHER - Build Script")
    print("="*50)
    
    # Check if PyInstaller is available
    if not check_pyinstaller():
        print("❌ Cannot continue without PyInstaller")
        return
    
    # Create dist folder
    os.makedirs("dist", exist_ok=True)
    
    # Build executables
    success = True
    
    # Build simple version
    if os.path.exists("seed_searcher_simple.py"):
        success &= build_exe("seed_searcher_simple.py", "seed_searcher_simple")
    else:
        print("❌ seed_searcher_simple.py not found!")
        success = False
    
    # Build multithreading version
    if os.path.exists("seed_searcher.py"):
        success &= build_exe("seed_searcher.py", "seed_searcher")
    else:
        print("❌ seed_searcher.py not found!")
        success = False
    
    if success:
        # Copy necessary files
        copy_files()
        
        # Create batch files
        create_batch_files()
        
        print("\n" + "="*50)
        print("BUILD COMPLETED SUCCESSFULLY!")
        print("="*50)
        print("📁 Executables created in 'dist' folder:")
        print("   - seed_searcher_simple.exe (Simple version)")
        print("   - seed_searcher.exe (Multithreading version)")
        print("   - start_simple_searcher.bat")
        print("   - start_seed_searcher.bat")
        print("   - bip39.txt")
        print("   - README.md")
        print("\n🚀 Ready to distribute!")
        print("="*50)
    else:
        print("\n❌ Build failed! Check the errors above.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️ Build aborted by user")
    except Exception as e:
        print(f"❌ Build error: {e}")
        sys.exit(1) 