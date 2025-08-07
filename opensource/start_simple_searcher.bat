@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    SEED SEARCHER - Simple Version
echo ========================================
echo.
echo Starting search for BIP39 seeds...
echo.
python seed_searcher_simple.py
echo.
echo Press any key to exit...
pause >nul 