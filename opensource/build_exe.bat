@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    SEED SEARCHER - Build Executables
echo ========================================
echo.
echo Building .exe files from Python scripts...
echo.
python build_exe_simple.py
echo.
echo Press any key to exit...
pause >nul 