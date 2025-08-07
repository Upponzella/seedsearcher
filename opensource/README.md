# 🌱 Seed Searcher - BIP39 Seed Finder

A Python script to search all hard drives for BIP39 seeds (12 or 24 words).

## 📋 Features

- Automatically searches all available hard drives
- Finds 12 and 24 word BIP39 seeds
- Supports various separators (spaces, hyphens, etc.)
- Multithreading for fast search
- Skips system and hidden folders
- Saves results in `seed_found.txt`

## 🚀 Installation & Usage

### Requirements
- Python 3.6 or higher
- Windows operating system

### Quick Start
1. Make sure `bip39.txt` is in the same folder
2. Double-click on `start_simple_searcher.bat`
3. The script starts automatically and searches all hard drives

### Manual Execution
```bash
python seed_searcher_simple.py
```

## 📁 Output

The script creates a file `seed_found.txt` with the following format:

```
=== FOUND SEEDS ===
Date: 2024-01-15 14:30:25
Seeds found: 3

Seed: abandon ability able about above absent absorb abstract absurd abuse access accident
File: C:\Users\User\Desktop\wallet_backup.txt
Line: 15
--------------------------------------------------
```

## ⚙️ Configuration

### Adjustable Parameters in `seed_searcher_simple.py`:

- `max_workers`: Number of parallel threads (default: 4)
- `text_extensions`: File types to search
- `max_file_size`: Maximum file size in MB (default: 10MB)

### Excluded Folders:
- `$Recycle.Bin`
- `System Volume Information`
- `Windows`
- `Program Files`
- `Program Files (x86)`

## 🔍 How it works

1. **Load word list**: Loads all 2048 BIP39 words from `bip39.txt`
2. **Detect hard drives**: Automatically finds all available drives
3. **Collect files**: Searches all folders for text files
4. **Recognize seeds**: Checks for 12 or 24 words from the BIP39 list
5. **Save results**: Saves locations in structured format

## ⚠️ Important Notes

- The script needs administrator rights for full access
- The search can take several hours depending on hard drive size
- Large files (>10MB) are skipped
- Only text files are searched (no binary files)

## 🛡️ Security

- The script only reads files, no changes are made
- Found seeds are only saved locally
- No network connection required

## 📞 Support

If you have problems or questions:
1. Check if `bip39.txt` is in the same folder
2. Make sure Python is installed
3. Run the script as administrator

---
**Note**: This tool is for recovering lost seeds. Keep found seeds safe! 