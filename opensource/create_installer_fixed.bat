@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    SEED SEARCHER - Create Installer
echo ========================================
echo.
echo Creating installer executable (fixed version)...
echo.
python installer_creator_fixed.py
echo.
echo Press any key to exit...
pause >nul 