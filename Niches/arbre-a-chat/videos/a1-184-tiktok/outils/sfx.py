"""Bruits de montage synthétisés en code, sans service payant.

Usage : python sfx.py souffle|pop <sortie.wav> <durée_s>
souffle : bruit filtré dont la fréquence balaie de bas en haut puis retombe (passage de coupe).
pop     : petit claquement tonal bref (apparition d'un texte).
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

def ecrire(chemin, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.8
    with wave.open(chemin, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    genre, chemin, d = sys.argv[1], sys.argv[2], float(sys.argv[3])
    ecrire(chemin, {"souffle": souffle, "pop": pop}[genre](d))
