@echo off
echo Installing Python dependencies...
pip install pyqt5 -q

echo Building EXE with PyInstaller...
pyinstaller --onefile --windowed --icon=assets/icon.ico --name=DeadReviveX.exe main.py

echo Build complete!
if exist dist\DeadReviveX.exe (
    echo [+] EXE generated: dist\DeadReviveX.exe
) else (
    echo [!] Build failed!
    exit /b 1
)
