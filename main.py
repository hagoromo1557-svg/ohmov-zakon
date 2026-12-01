"""
Aplikácia: Ohmov zákon  U = R · I

1. Pole vstupných hodnôt  – 50 náhodných hodnôt prúdu I (A)
2. Práca s poľom          – zoradenie, minimum, maximum, priemer
3. Výpočet                – napätie U = R · I pre každú hodnotu
4. Graf a GUI (Tkinter)   – modrá čiara = pôvodné hodnoty I, červená = vypočítané U
"""

import math
import random
import statistics
import tkinter as tk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


# Konštanty

POCET_HODNOT = 50
ODPOR_R = 10.0
PRUD_MIN = 0.1
PRUD_MAX = 10.0


# 1. Pole vstupných hodnôt

def generuj_prudy(pocet=POCET_HODNOT):
    """Vráti zoznam náhodných hodnôt prúdu I v ampéroch."""
    return [round(random.uniform(PRUD_MIN, PRUD_MAX), 2) for _ in range(pocet)]


# 2. Práca s poľom hodnôt

def zorad(hodnoty):
    """Zoradí hodnoty od najmenšej po najväčšiu (originál nemení)."""
    return sorted(hodnoty)


def statistika(hodnoty):
    """Vráti minimum, maximum a priemer zo zoznamu hodnôt."""
    return {
        "min": min(hodnoty),
        "max": max(hodnoty),
        "priemer": statistics.mean(hodnoty),
    }


# 3. Výpočet podľa vzorca  U = R · I

def vypocitaj_napatie(prud, odpor=ODPOR_R):
    """Ohmov zákon: napätie U (V) = odpor R (Ω) · prúd I (A)."""
    return odpor * prud


# 4. Graf – obe čiary v jednom grafe na spoločnej osi

def vykresli_graf(fig, prudy, napatia, zoradene):
    fig.clear()
    ax = fig.add_subplot(111)
    poradie = range(1, len(prudy) + 1)

    ax.plot(poradie, prudy, color="blue", marker="o", markersize=3,
            linewidth=1.5, label="Prúd I (A) – pôvodné hodnoty")
    ax.plot(poradie, napatia, color="red", marker="s", markersize=3,
            linewidth=1.5, label=f"Napätie U (V) = {ODPOR_R:g} Ω · I – vypočítané")

    ax.set_title("Ohmov zákon: pôvodné a vypočítané hodnoty")
    ax.set_xlabel("Poradie hodnoty" + (" (zoradené vzostupne)" if zoradene else ""))
    ax.set_ylabel("Hodnota (A alebo V)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()


# GUI

RIADKY_STATISTIKY = [
    ("Prúd I – minimum", "min_i"),
    ("Prúd I – maximum", "max_i"),
    ("Prúd I – priemer", "avg_i"),
    ("Napätie U – minimum", "min_u"),
    ("Napätie U – maximum", "max_u"),
    ("Napätie U – priemer", "avg_u"),
]


class Aplikacia:
    def __init__(self, okno):
        self.okno = okno
        okno.title("Ohmov zákon – U = R · I")
        okno.geometry("1150x650")
        okno.resizable(False, False)       # okno sa nemení -> nič neskáče

        self.prudy = generuj_prudy()
        self.zoradit = tk.BooleanVar(value=True)
        self.statistika_text = {kluc: tk.StringVar(value="–")
                                for _, kluc in RIADKY_STATISTIKY}
        self.vysledok = tk.StringVar(
            value="Zadajte prúd a stlačte „Vypočítať“.")

        self._vytvor_graf()
        self._vytvor_panel()
        self.obnov()


    def _vytvor_graf(self):
        lavy = tk.Frame(self.okno)
        lavy.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)

        self.fig = Figure(figsize=(7.4, 5.8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=lavy)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)


    def _vytvor_panel(self):
        panel = tk.Frame(self.okno, width=340)
        panel.pack(side="right", fill="y", padx=10, pady=10)
        panel.pack_propagate(False)

        tk.Label(panel, text="Ohmov zákon:  U = R · I",
                 font=("Arial", 14, "bold")).pack(anchor="w")
        tk.Label(panel, text=f"R = {ODPOR_R:g} Ω,  {POCET_HODNOT} náhodných hodnôt prúdu",
                 font=("Arial", 9)).pack(anchor="w", pady=(0, 8))

        tk.Button(panel, text="Generovať nové hodnoty",
                  command=self.nove_hodnoty).pack(fill="x", pady=2)
        tk.Checkbutton(panel, text="Zoradiť od najmenšej po najväčšiu",
                       variable=self.zoradit,
                       command=self.obnov).pack(anchor="w", pady=2)

        ramik = tk.LabelFrame(panel, text="Minimum, maximum, priemer", padx=8, pady=6)
        ramik.pack(fill="x", pady=8)
        for r, (popis, kluc) in enumerate(RIADKY_STATISTIKY):
            tk.Label(ramik, text=popis, width=20, anchor="w").grid(row=r, column=0, sticky="w")
            tk.Label(ramik, textvariable=self.statistika_text[kluc], width=12,
                     anchor="e", font=("Courier New", 10, "bold"),
                     fg="blue" if kluc.endswith("_i") else "red").grid(row=r, column=1)

        vypocet = tk.LabelFrame(panel, text="Vlastný výpočet", padx=8, pady=6)
        vypocet.pack(fill="x", pady=8)

        tk.Label(vypocet, text="Prúd I [A]:", width=10, anchor="w").grid(row=0, column=0)
        self.vstup = tk.Entry(vypocet, width=12)
        self.vstup.grid(row=0, column=1, padx=4)
        self.vstup.bind("<Return>", self.vypocitaj)
        tk.Button(vypocet, text="Vypočítať U",
                  command=self.vypocitaj).grid(row=0, column=2)

        self.lbl_vysledok = tk.Label(vypocet, textvariable=self.vysledok,
                                     width=36, height=3, anchor="nw",
                                     justify="left", wraplength=290,
                                     font=("Arial", 10))
        self.lbl_vysledok.grid(row=1, column=0, columnspan=3, sticky="w", pady=(8, 0))


    def nove_hodnoty(self):
        self.prudy = generuj_prudy()
        self.obnov()

    def obnov(self):
        zoradene = self.zoradit.get()
        prudy = zorad(self.prudy) if zoradene else self.prudy
        napatia = [vypocitaj_napatie(i) for i in prudy]

        s_i, s_u = statistika(prudy), statistika(napatia)
        hodnoty = {
            "min_i": f"{s_i['min']:.2f} A", "max_i": f"{s_i['max']:.2f} A",
            "avg_i": f"{s_i['priemer']:.2f} A",
            "min_u": f"{s_u['min']:.2f} V", "max_u": f"{s_u['max']:.2f} V",
            "avg_u": f"{s_u['priemer']:.2f} V",
        }
        for kluc, text in hodnoty.items():
            self.statistika_text[kluc].set(text)

        vykresli_graf(self.fig, prudy, napatia, zoradene)
        self.canvas.draw()

    def vypocitaj(self, _udalost=None):
        text = self.vstup.get().strip().replace(",", ".")
        try:
            prud = float(text)
            if not math.isfinite(prud):
                raise ValueError
        except ValueError:
            self.vysledok.set("Chyba: zadajte platné číslo (napr. 2.5).")
            self.lbl_vysledok.config(fg="red")
            return

        napatie = vypocitaj_napatie(prud)
        self.vysledok.set(f"U = R · I = {ODPOR_R:g} Ω · {prud:g} A\n"
                          f"U = {napatie:.2f} V")
        self.lbl_vysledok.config(fg="black")


def main():
    okno = tk.Tk()
    Aplikacia(okno)
    okno.mainloop()


if __name__ == "__main__":
    main()
