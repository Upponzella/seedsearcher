#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Installer Creator for Seed Searcher - Creates a single installer .exe
"""

import os
import sys
import subprocess
import shutil
import zipfile
import tempfile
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
Seed Searcher Installer - Installs the program to a chosen directory
"""

import os
import sys
import shutil
import zipfile
import tempfile
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import subprocess

class SeedSearcherInstaller:
    def __init__(self):
        self.install_dir = ""
        self.root = tk.Tk()
        self.root.title("Seed Searcher Installer")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Center window
        self.root.eval('tk::PlaceWindow . center')
        
        # Set icon (if available)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the installer UI"""
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="🌱 Seed Searcher Installer", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Description
        desc_label = tk.Label(main_frame, text="This will install Seed Searcher to your computer.", 
                             font=("Arial", 10))
        desc_label.pack(pady=(0, 20))
        
        # Installation directory
        dir_frame = tk.Frame(main_frame)
        dir_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(dir_frame, text="Installation Directory:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        
        # Directory selection
        dir_select_frame = tk.Frame(dir_frame)
        dir_select_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.dir_var = tk.StringVar(value="C:\\\\SeedSearcher")
        dir_entry = tk.Entry(dir_select_frame, textvariable=self.dir_var, font=("Arial", 10))
        dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        browse_btn = tk.Button(dir_select_frame, text="Browse", command=self.browse_directory)
        browse_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Options frame
        options_frame = tk.Frame(main_frame)
        options_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Create desktop shortcut
        self.desktop_shortcut = tk.BooleanVar(value=True)
        desktop_cb = tk.Checkbutton(options_frame, text="Create desktop shortcut", 
                                   variable=self.desktop_shortcut, font=("Arial", 10))
        desktop_cb.pack(anchor=tk.W)
        
        # Create start menu entry
        self.start_menu = tk.BooleanVar(value=True)
        start_cb = tk.Checkbutton(options_frame, text="Create start menu entry", 
                                 variable=self.start_menu, font=("Arial", 10))
        start_cb.pack(anchor=tk.W)
        
        # Buttons frame
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Install button
        install_btn = tk.Button(btn_frame, text="Install", command=self.install, 
                               font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", 
                               height=2, width=15)
        install_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Cancel button
        cancel_btn = tk.Button(btn_frame, text="Cancel", command=self.cancel, 
                              font=("Arial", 12), height=2, width=15)
        cancel_btn.pack(side=tk.RIGHT)
        
        # Progress bar
        self.progress_var = tk.StringVar(value="Ready to install")
        progress_label = tk.Label(main_frame, textvariable=self.progress_var, 
                                 font=("Arial", 9), fg="gray")
        progress_label.pack(side=tk.BOTTOM, pady=(10, 0))
    
    def browse_directory(self):
        """Browse for installation directory"""
        directory = filedialog.askdirectory(title="Select Installation Directory")
        if directory:
            self.dir_var.set(directory)
    
    def install(self):
        """Install the program"""
        install_dir = self.dir_var.get().strip()
        
        if not install_dir:
            messagebox.showerror("Error", "Please select an installation directory.")
            return
        
        try:
            # Create installation directory
            install_path = Path(install_dir)
            install_path.mkdir(parents=True, exist_ok=True)
            
            self.progress_var.set("Extracting files...")
            self.root.update()
            
            # Extract embedded files
            self.extract_files(install_path)
            
            self.progress_var.set("Creating shortcuts...")
            self.root.update()
            
            # Create shortcuts
            if self.desktop_shortcut.get():
                self.create_desktop_shortcut(install_path)
            
            if self.start_menu.get():
                self.create_start_menu_entry(install_path)
            
            self.progress_var.set("Installation complete!")
            self.root.update()
            
            # Show success message
            result = messagebox.askyesno("Installation Complete", 
                                       f"Seed Searcher has been installed to:\\n{install_path}\\n\\n"
                                       f"Would you like to run it now?")
            
            if result:
                self.run_program(install_path)
            
            self.root.destroy()
            
        except Exception as e:
            messagebox.showerror("Installation Error", f"Failed to install: {str(e)}")
            self.progress_var.set("Installation failed")
    
    def extract_files(self, install_path):
        """Extract the embedded program files"""
        # Get the path to the embedded resources
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            base_path = sys._MEIPASS
        else:
            # Running as script
            base_path = os.path.dirname(os.path.abspath(__file__))
        
        # Copy program files
        program_files = [
            "seed_searcher_simple.exe",
            "seed_searcher.exe", 
            "bip39.txt",
            "README.md"
        ]
        
        for file in program_files:
            src = os.path.join(base_path, file)
            dst = os.path.join(install_path, file)
            if os.path.exists(src):
                shutil.copy2(src, dst)
        
        # Create batch files
        self.create_batch_files(install_path)
    
    def create_batch_files(self, install_path):
        """Create batch files for easy execution"""
        # Simple version batch
        simple_batch = "@echo off\\n"
        simple_batch += "chcp 65001 >nul\\n"
        simple_batch += f'cd /d "{install_path}"\\n'
        simple_batch += "echo.\\n"
        simple_batch += "echo ========================================\\n"
        simple_batch += "echo    SEED SEARCHER - Simple Version\\n"
        simple_batch += "echo ========================================\\n"
        simple_batch += "echo.\\n"
        simple_batch += "echo Starting search for BIP39 seeds...\\n"
        simple_batch += "echo.\\n"
        simple_batch += "seed_searcher_simple.exe\\n"
        simple_batch += "echo.\\n"
        simple_batch += "echo Press any key to exit...\\n"
        simple_batch += "pause >nul\\n"
        
        # Multithreading version batch
        multi_batch = "@echo off\\n"
        multi_batch += "chcp 65001 >nul\\n"
        multi_batch += f'cd /d "{install_path}"\\n'
        multi_batch += "echo.\\n"
        multi_batch += "echo ========================================\\n"
        multi_batch += "echo    SEED SEARCHER - Multithreading Version\\n"
        multi_batch += "echo ========================================\\n"
        multi_batch += "echo.\\n"
        multi_batch += "echo Starting search for BIP39 seeds...\\n"
        multi_batch += "echo.\\n"
        multi_batch += "seed_searcher.exe\\n"
        multi_batch += "echo.\\n"
        multi_batch += "echo Press any key to exit...\\n"
        multi_batch += "pause >nul\\n"
        
        with open(os.path.join(install_path, "start_simple_searcher.bat"), "w", encoding="utf-8") as f:
            f.write(simple_batch)
        
        with open(os.path.join(install_path, "start_seed_searcher.bat"), "w", encoding="utf-8") as f:
            f.write(multi_batch)
    
    def create_desktop_shortcut(self, install_path):
        """Create desktop shortcut"""
        try:
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            shortcut_path = os.path.join(desktop, "Seed Searcher.lnk")
            
            # Create shortcut using PowerShell
            ps_script = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "{os.path.join(install_path, "seed_searcher_simple.exe")}"
$Shortcut.WorkingDirectory = "{install_path}"
$Shortcut.Description = "Seed Searcher - BIP39 Seed Finder"
$Shortcut.Save()
'''
            
            subprocess.run(["powershell", "-Command", ps_script], capture_output=True)
            
        except Exception as e:
            print(f"Failed to create desktop shortcut: {e}")
    
    def create_start_menu_entry(self, install_path):
        """Create start menu entry"""
        try:
            start_menu = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "Microsoft", "Windows", "Start Menu", "Programs")
            seed_searcher_menu = os.path.join(start_menu, "Seed Searcher")
            os.makedirs(seed_searcher_menu, exist_ok=True)
            
            # Create shortcuts in start menu
            shortcuts = [
                ("Seed Searcher (Simple).lnk", "seed_searcher_simple.exe"),
                ("Seed Searcher (Multithreading).lnk", "seed_searcher.exe")
            ]
            
            for shortcut_name, exe_name in shortcuts:
                shortcut_path = os.path.join(seed_searcher_menu, shortcut_name)
                exe_path = os.path.join(install_path, exe_name)
                
                ps_script = f'''
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
$Shortcut.TargetPath = "{exe_path}"
$Shortcut.WorkingDirectory = "{install_path}"
$Shortcut.Description = "Seed Searcher - BIP39 Seed Finder"
$Shortcut.Save()
'''
                
                subprocess.run(["powershell", "-Command", ps_script], capture_output=True)
                
        except Exception as e:
            print(f"Failed to create start menu entry: {e}")
    
    def run_program(self, install_path):
        """Run the installed program"""
        try:
            exe_path = os.path.join(install_path, "seed_searcher_simple.exe")
            subprocess.Popen([exe_path], cwd=install_path)
        except Exception as e:
            print(f"Failed to run program: {e}")
    
    def cancel(self):
        """Cancel installation"""
        if messagebox.askyesno("Cancel Installation", "Are you sure you want to cancel the installation?"):
            self.root.destroy()
    
    def run(self):
        """Run the installer"""
        self.root.mainloop()

if __name__ == "__main__":
    installer = SeedSearcherInstaller()
    installer.run()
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
        
        # Build installer
        cmd_installer = [
            "pyinstaller",
            "--onefile",
            "--name", "SeedSearcher_Installer",
            "--distpath", "dist",
            "--workpath", "build", 
            "--specpath", "build",
            "--add-data", "temp_build;.",
            "installer_script.py"
        ]
        
        subprocess.check_call(cmd_installer)
        print("✅ Installer executable created")
        
        # Cleanup
        shutil.rmtree("temp_build", ignore_errors=True)
        shutil.rmtree("build", ignore_errors=True)
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to build installer: {e}")
        return False

def main():
    """Main function"""
    print("🌱 SEED SEARCHER - Installer Creator")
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
        print("   - SeedSearcher_Installer.exe")
        print("\n🚀 Ready to distribute!")
        print("="*50)
        print("\n💡 Usage:")
        print("   Double-click SeedSearcher_Installer.exe to install")
        print("   The installer will guide users through installation")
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