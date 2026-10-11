"""Bruits de montage synthétisés en code, sans service payant.

Usage : python sfx.py souffle|pop|ronron|plink <sortie.wav> <durée_s>
souffle : bruit filtré dont la fréquence balaie de bas en haut puis retombe (passage de coupe).
pop     : petit claquement tonal bref (apparition d'un texte).
ronron  : ronronnement, bruit grave modulé à environ 26 Hz, fondus d'entrée et de sortie.
plink   : note claire et brève (pompon frappé).
"""
import sys, wave, numpy as np

SR = 48000

def enveloppe(n, attaque=0.35):
    t = np.linspace(0, 1, n)
    env = np.where(t < attaque, (t / attaque) ** 2, ((1 - t) / (1 - attaque)) ** 1.5)
    return env

def souffle(d):
    n = int(SR * d)
    rng = np.random.default_rng(7)
    bruit = rng.standard_normal(n)
    # passe-bande glissant : moyenne mobile dont la largeur suit un balayage 300 Hz -> 4 kHz -> 600 Hz
    t = np.linspace(0, 1, n)
    f = 300 + 3700 * np.sin(np.pi * t) ** 2
    sortie = np.zeros(n)
    etat_bas, etat_haut = 0.0, 0.0
    for i in range(n):
        a = np.exp(-2 * np.pi * f[i] / SR)
        etat_bas = (1 - a) * bruit[i] + a * etat_bas          # passe-bas à f
        b = np.exp(-2 * np.pi * (f[i] * 0.25) / SR)
        etat_haut = (1 - b) * etat_bas + b * etat_haut        # retire le grave sous f/4
        sortie[i] = etat_bas - etat_haut
    return sortie * enveloppe(n)

def pop(d):
    n = int(SR * d)
    t = np.arange(n) / SR
    freq = 900 * np.exp(-t * 18) + 300
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return np.sin(phase) * np.exp(-t * 35) * np.minimum(1, t * SR / 40)

def ronron(d):
    n = int(SR * d)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    bruit = rng.standard_normal(n)
    spectre = np.fft.rfft(bruit)
    spectre[np.fft.rfftfreq(n, 1 / SR) > 260] = 0     # ne garder que le grave
    grave = np.fft.irfft(spectre, n)
    # vibration à 26 Hz, respiration lente (inspire / expire)
    vibr = 0.55 + 0.45 * np.sin(2 * np.pi * 26 * t) ** 2
    souffle = 0.6 + 0.4 * np.abs(np.sin(np.pi * t / 1.4))
    fondu = np.minimum(1, np.minimum(t / 0.3, (d - t) / 0.3))
    return grave * vibr * souffle * np.clip(fondu, 0, 1)

def plink(d):
    n = int(SR * d)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 2640 * t) + 0.2 * np.sin(2 * np.pi * 1980 * t)
    env = np.exp(-t * 14) * np.minimum(1, t * SR / 30)
    fin = np.clip((d - t) / 0.03, 0, 1)
    return x * env * fin

def ecrire(chemin, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.8
    with wave.open(chemin, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    genre, chemin, d = sys.argv[1], sys.argv[2], float(sys.argv[3])
    ecrire(chemin, {"souffle": souffle, "pop": pop, "ronron": ronron, "plink": plink}[genre](d))
