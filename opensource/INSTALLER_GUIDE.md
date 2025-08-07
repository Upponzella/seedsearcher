# 🚀 Seed Searcher Installer Guide

This guide explains how to create and use the Seed Searcher installer.

## 🔨 Creating the Installer

### Quick Method:
1. Make sure you have Python installed
2. Double-click `create_installer.bat`
3. Wait for the build to complete
4. Find the installer in the `dist` folder

### Manual Method:
```bash
python installer_creator.py
```

## 📦 What Gets Created

The installer creator builds:

### 📁 `dist/` Folder Contents:
- `SeedSearcher_Installer.exe` - Single installer file (~50-60 MB)

## 🎯 Using the Installer

### For End Users:
1. **Double-click** `SeedSearcher_Installer.exe`
2. **Choose installation directory** (default: `C:\SeedSearcher`)
3. **Select options** (desktop shortcut, start menu)
4. **Click Install**
5. **Program is ready to use!**

## 🖥️ Installer Features

### ✅ Professional GUI:
- Modern installer interface
- Directory selection with browse button
- Progress indication
- Error handling

### ✅ Installation Options:
- **Desktop Shortcut**: Creates shortcut on desktop
- **Start Menu Entry**: Adds to Windows start menu
- **Custom Directory**: Choose installation location

### ✅ Automatic Setup:
- Extracts all program files
- Creates batch files for easy execution
- Sets up working directory
- Configures shortcuts

## 📁 Installation Structure

After installation, the program creates:

```
C:\SeedSearcher\ (or chosen directory)
├── seed_searcher_simple.exe
├── seed_searcher.exe
├── bip39.txt
├── README.md
├── start_simple_searcher.bat
└── start_seed_searcher.bat
```

## 🎯 How to Run After Installation

### Option 1: Desktop Shortcut
- Double-click the "Seed Searcher" shortcut on desktop

### Option 2: Start Menu
- Start Menu → Programs → Seed Searcher → Seed Searcher (Simple)

### Option 3: Direct Execution
- Navigate to installation directory
- Double-click `seed_searcher_simple.exe`

### Option 4: Command Line
```bash
cd C:\SeedSearcher
seed_searcher_simple.exe
```

## 🔧 Installer Benefits

✅ **Single file distribution** (one .exe file)
✅ **Professional installation experience**
✅ **Automatic shortcut creation**
✅ **Start menu integration**
✅ **No Python required for end users**
✅ **Easy uninstall** (just delete the folder)

## 🛡️ Security Notes

- **Antivirus warnings**: Normal for PyInstaller executables
- **Windows SmartScreen**: May show warning on first run
- **Solution**: Add to exceptions or run as administrator

## 📦 Distribution

### For Distribution:
1. **Share only** `SeedSearcher_Installer.exe`
2. **Users run the installer**
3. **Program is automatically set up**

### Example Distribution:
```
SeedSearcher_v1.0_Installer.exe
```

## 🎉 User Experience

### Installation Process:
1. **Welcome Screen** → Choose installation directory
2. **Options** → Select shortcuts and start menu
3. **Install** → Automatic file extraction and setup
4. **Complete** → Option to run program immediately

### After Installation:
- **Desktop shortcut** ready to use
- **Start menu entry** available
- **Program files** in chosen directory
- **Batch files** for easy execution

## 🔍 Troubleshooting

### Common Issues:

1. **"Access Denied"**
   - Run installer as administrator
   - Choose different installation directory

2. **"Antivirus blocked"**
   - Add to antivirus exceptions
   - Temporarily disable real-time protection

3. **"Shortcuts not created"**
   - Check if PowerShell is available
   - Manually create shortcuts if needed

4. **"Program won't start"**
   - Check if all files were extracted
   - Try running as administrator

## 📞 Support

If installer fails:
1. Check Python installation
2. Ensure all source files exist
3. Try running as administrator
4. Check antivirus interference

---
**Note**: The installer creates a complete, ready-to-use installation with all necessary files and shortcuts! 