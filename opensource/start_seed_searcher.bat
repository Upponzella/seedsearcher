@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    SEED SEARCHER - BIP39 Seed Finder
echo ========================================
echo.
echo Starting search for BIP39 seeds...
echo.
python seed_searcher.py
echo.
echo Press any key to exit...
pause >nul 