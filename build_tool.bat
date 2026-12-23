@echo off
echo Installing Dependencies...
pip install pyqt5 mtkclient pysqlite3

echo Building EXE...
pyinstaller --onefile --windowed --icon=assets/icon.ico --name=DeadReviveX.exe main.py

echo Build Complete! File: dist/DeadReviveX.exe
pause
