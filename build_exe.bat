@echo off
pip install -r requirements.txt
pyinstaller --onefile --windowed --name OhmovZakon main.py
echo.
echo Hotovo! Subor najdete v priecinku dist\OhmovZakon.exe
pause
