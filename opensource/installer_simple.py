#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Installer Creator for Seed Searcher - Creates a single installer .exe
"""

import os
import sys
import subprocess
import shutil
import base64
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

def create_installer_script():
    """Create the installer script that will be compiled"""
    installer_script = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seed Searcher Installer - Installs the program to C:\\SeedSearcher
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
    install_dir = "C:\\\\SeedSearcher"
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
        
        print("\\n✅ Installation completed successfully!")
        print(f"📁 Program installed to: {install_path}")
        print("🖥️ Desktop shortcuts created!")
        print("\\n🚀 You can now run the program from:")
        print("   - Desktop shortcuts")
        print("   - C:\\\\SeedSearcher folder")
        
        input("\\nPress Enter to exit...")
        
    except Exception as e:
        print(f"❌ Installation failed: {e}")
        input("Press Enter to exit...")

def create_batch_files(install_path):
    """Create batch files for easy execution"""
    print("Creating batch files...")
    
    # Simple version batch
    simple_batch = """@echo off
chcp 65001 >nul
cd /d "C:\\SeedSearcher"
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
cd /d "C:\\SeedSearcher"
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
cd /d "C:\\SeedSearcher"
start_searcher_simple.exe
"""
    
    # Create shortcut for multithreading version
    multi_shortcut = f"""@echo off
cd /d "C:\\SeedSearcher"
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
'''
    
    with open("installer_script.py", "w", encoding="utf-8") as f:
        f.write(installer_script)
    
    print("✅ Installer script created")

def build_installer():
    """Build the installer executable"""
    print("\n🔨 Building installer executable...")
    
    # First, build the main executables
    print("Building main executables...")
    
    # Build simple version
    cmd_simple = [
        "pyinstaller",
        "--onefile",
        "--name", "seed_searcher_simple",
        "--distpath", "temp_build",
        "--workpath", "build",
        "--specpath", "build",
        "seed_searcher_simple.py"
    ]
    
    # Build multithreading version
    cmd_multi = [
        "pyinstaller",
        "--onefile", 
        "--name", "seed_searcher",
        "--distpath", "temp_build",
        "--workpath", "build",
        "--specpath", "build",
        "seed_searcher.py"
    ]
    
    try:
        # Create temp directory
        os.makedirs("temp_build", exist_ok=True)
        
        # Build executables
        subprocess.check_call(cmd_simple)
        subprocess.check_call(cmd_multi)
        
        # Copy necessary files
        shutil.copy2("bip39.txt", "temp_build/")
        shutil.copy2("README.md", "temp_build/")
        
        print("✅ Main executables built")
        
        # Build installer with embedded files
        cmd_installer = [
            "pyinstaller",
            "--onefile",
            "--name", "SeedSearcher_Setup",
            "--distpath", "dist",
            "--workpath", "build", 
            "--specpath", "build",
            "--add-data", "temp_build;.",
            "installer_script.py"
        ]
        
        subprocess.check_call(cmd_installer)
        print("✅ Installer executable created")
        
        # Copy to desktop
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        installer_src = os.path.join("dist", "SeedSearcher_Setup.exe")
        installer_dst = os.path.join(desktop_path, "SeedSearcher_Setup.exe")
        
        if os.path.exists(installer_src):
            shutil.copy2(installer_src, installer_dst)
            print(f"✅ Installer copied to desktop: {installer_dst}")
        
        # Cleanup
        shutil.rmtree("temp_build", ignore_errors=True)
        shutil.rmtree("build", ignore_errors=True)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to build installer: {e}")
        return False

def main():
    """Main function"""
    print("🌱 SEED SEARCHER - Simple Installer Creator")
    print("="*50)
    
    # Check if PyInstaller is available
    if not check_pyinstaller():
        print("❌ Cannot continue without PyInstaller")
        return
    
    # Create installer script
    create_installer_script()
    
    # Build installer
    if build_installer():
        print("\n" + "="*50)
        print("INSTALLER CREATED SUCCESSFULLY!")
        print("="*50)
        print("📁 Installer created in 'dist' folder:")
        print("   - SeedSearcher_Setup.exe")
        print("📁 Installer copied to desktop!")
        print("\n🚀 Ready to distribute!")
        print("="*50)
        print("\n💡 Usage:")
        print("   Double-click SeedSearcher_Setup.exe on desktop to install")
        print("   The installer will install to C:\\SeedSearcher")
        print("   Desktop shortcuts will be created automatically")
        print("="*50)
    else:
        print("\n❌ Installer creation failed!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️ Installer creation aborted by user")
    except Exception as e:
        print(f"❌ Installer creation error: {e}")
        sys.exit(1) 