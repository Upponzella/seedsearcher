# 🔨 Build Instructions - Create .exe Files

This guide explains how to create standalone .exe files from the Python scripts.

## 🚀 Quick Build

### Option 1: Automatic Build (Recommended)
1. Make sure you have Python installed
2. Double-click `build_exe.bat`
3. Wait for the build to complete
4. Find the executables in the `dist` folder

### Option 2: Manual Build
```bash
python build_exe_simple.py
```

## 📋 Requirements

- **Python 3.6 or higher**
- **Internet connection** (for PyInstaller installation)
- **Windows operating system**

## 🔧 What Gets Built

The build process creates:

### 📁 `dist/` Folder Contents:
- `seed_searcher_simple.exe` - Simple version (recommended)
- `seed_searcher.exe` - Multithreading version
- `bip39.txt` - BIP39 word list
- `README.md` - Documentation

## 🎯 Usage After Build

### For End Users:
1. **Copy the entire `dist` folder** to any computer
2. **Double-click** `seed_searcher_simple.exe` to run
3. **No Python installation required!**

### Command Line Usage:
```bash
# Simple version
seed_searcher_simple.exe

# Multithreading version
seed_searcher.exe
```

## ⚙️ Build Options

### Simple Build (Default):
```bash
python build_exe_simple.py
```
- Creates single .exe files
- Includes console output
- Smaller file size

### Advanced Build:
```bash
python build_exe.py
```
- Creates .exe files with batch launchers
- More options and customization

## 🔍 Troubleshooting

### Common Issues:

1. **"PyInstaller not found"**
   - The script will automatically install it
   - Or manually: `pip install pyinstaller`

2. **"Python not found"**
   - Install Python from python.org
   - Add Python to PATH during installation

3. **Build fails**
   - Check if all source files exist
   - Ensure `bip39.txt` is present
   - Try running as administrator

4. **Large file size**
   - Normal for PyInstaller (includes Python runtime)
   - Simple version: ~15-20 MB
   - Multithreading version: ~20-25 MB

## 📦 Distribution

### For Distribution:
1. **Zip the entire `dist` folder**
2. **Share the zip file**
3. **Users extract and run**

### Example Distribution Structure:
```
seed_searcher_v1.0.zip
├── seed_searcher_simple.exe
├── seed_searcher.exe
├── bip39.txt
└── README.md
```

## 🛡️ Security Notes

- **Antivirus warnings**: Normal for PyInstaller executables
- **Windows SmartScreen**: May show warning on first run
- **Solution**: Add to exceptions or run as administrator

## 🎉 Benefits of .exe Files

✅ **No Python installation required**
✅ **Works on any Windows computer**
✅ **Easy to distribute**
✅ **Professional appearance**
✅ **Single file deployment**

## 📞 Support

If build fails:
1. Check Python installation
2. Ensure all source files exist
3. Try running as administrator
4. Check antivirus interference

---
**Note**: The .exe files are self-contained and include everything needed to run! 