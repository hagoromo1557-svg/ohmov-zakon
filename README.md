# Ohmov zákon – U = R · I

Python aplikácia (Tkinter + Matplotlib).

- 50 náhodných hodnôt prúdu I (0,1 – 10 A)
- operácie nad poľom: zoradenie, minimum, maximum, priemer
- výpočet napätia U = R · I (R = 10 Ω)
- graf: modrá čiara = pôvodné hodnoty I, červená čiara = vypočítané U
- vlastný výpočet U pre ľubovoľné zadané číslo

## Spustenie
```
pip install -r requirements.txt
python main.py
```

## Vytvorenie .exe
Spustiť `build_exe.bat` (alebo `pyinstaller --onefile --windowed --name OhmovZakon main.py`).
Výsledok: `dist/OhmovZakon.exe`
