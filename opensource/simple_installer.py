#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Installer for Seed Searcher - Installs to C:\seedsearcher and creates desktop shortcuts
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path
import ctypes

def is_admin():
    """Check if running as administrator"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def create_desktop_shortcut(target_path, shortcut_name, working_dir):
    """Create a desktop shortcut using Windows Script Host"""
    desktop = Path.home() / "Desktop"
    shortcut_path = desktop / f"{shortcut_name}.lnk"
    
    # Create VBS script to create shortcut
    vbs_script = f'''
Set WshShell = CreateObject("WScript.Shell")
Set oShellLink = WshShell.CreateShortcut("{shortcut_path}")
oShellLink.TargetPath = "{target_path}"
oShellLink.WindowStyle = 1
oShellLink.IconLocation = "{target_path}"
oShellLink.Description = "Seed Searcher - BIP39 Seed Finder"
oShellLink.WorkingDirectory = "{working_dir}"
oShellLink.Save
'''
    
    # Write and execute VBS script
    vbs_file = Path.home() / "temp_shortcut.vbs"
    with open(vbs_file, 'w') as f:
        f.write(vbs_script)
    
    subprocess.run(['cscript', str(vbs_file), '//Nologo'], capture_output=True)
    vbs_file.unlink()  # Delete temp VBS file
    
    return shortcut_path.exists()

def main():
    print("="*60)
    print("   SEED SEARCHER INSTALLER")
    print("="*60)
    print()
    
    # Check admin rights
    if not is_admin():
        print("⚠️  Administrator rights recommended for installation to C:\\")
        print("   Continue anyway? (y/n): ", end="")
        if input().lower() != 'y':
            print("Installation cancelled.")
            input("\nPress Enter to exit...")
            return
    
    # Define paths
    install_dir = Path("C:\\seedsearcher")
    
    # Get the directory where this installer is located
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        base_path = Path(sys._MEIPASS)
    else:
        # Running as script - use temp_build folder
        base_path = Path(__file__).parent / "temp_build"
    
    print(f"📁 Installing to: {install_dir}")
    print()
    
    try:
        # Create installation directory
        print("Creating installation directory...")
        install_dir.mkdir(parents=True, exist_ok=True)
        
        # Files to copy
        files = [
            "seed_searcher_simple.exe",
            "seed_searcher.exe",
            "bip39.txt",
            "README.md"
        ]
        
        # Copy files
        print("Copying files...")
        for file in files:
            src = base_path / file
            dst = install_dir / file
            if src.exists():
                print(f"  ✅ Copying {file}...")
                shutil.copy2(src, dst)
            else:
                print(f"  ⚠️  {file} not found, skipping...")
        
        # Create desktop shortcuts
        print("\nCreating desktop shortcuts...")
        
        # Shortcut for simple version
        if create_desktop_shortcut(
            str(install_dir / "seed_searcher_simple.exe"),
            "Seed Searcher Simple",
            str(install_dir)
        ):
            print("  ✅ Created 'Seed Searcher Simple' shortcut")
        else:
            print("  ⚠️  Failed to create simple version shortcut")
        
        # Shortcut for multithreading version
        if create_desktop_shortcut(
            str(install_dir / "seed_searcher.exe"),
            "Seed Searcher",
            str(install_dir)
        ):
            print("  ✅ Created 'Seed Searcher' shortcut")
        else:
            print("  ⚠️  Failed to create multithreading version shortcut")
        
        print("\n" + "="*60)
        print("✅ INSTALLATION COMPLETE!")
        print("="*60)
        print()
        print("📁 Installed to: C:\\seedsearcher")
        print("🖥️  Desktop shortcuts created:")
        print("   • Seed Searcher Simple (recommended)")
        print("   • Seed Searcher (multithreading)")
        print()
        print("You can now use the desktop shortcuts to run the program!")
        
    except Exception as e:
        print(f"\n❌ Installation failed: {e}")
        print("\nTry running as administrator or install to a different location.")
    
    print()
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()