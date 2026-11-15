"""Refait une clé par Codex jusqu'à ce que son cadrage soit bon (15/11 nuit).
Critère : produit (zone fixe du plan) calé sur la source ET décor calé sur la clé modèle (FOND_REF) :
échelle à +-2 %, décalage <= 10 px. Chaque essai est gardé (cle-XXXX-candidatN.png) ; à la fin la meilleure devient la clé.
  python cles_jusqua_bon.py 463 522 551 [--essais 3]
"""
import shutil, subprocess, sys, os
from pathlib import Path
from PIL import Image
import b002, recaler, codex_cles

ZONE_DECOR = {'P12': (300, 0, 720, 560)}


def score(k):
    pid = b002.plan_de(k)[0]
    (s1, x1, y1), _ = recaler.mesurer(k)
    s2, x2, y2 = 1.0, 0, 0
    ref = getattr(b002, 'FOND_REF', {}).get(pid)
    if ref and ref != k and pid in ZONE_DECOR:
        (s2, x2, y2), _ = recaler.estimer(Image.open(b002.CLES / f'cle-{ref:04d}.png'), Image.open(b002.CLES / f'cle-{k:04d}.png'), ZONE_DECOR[pid], fenetre=40)
    pire = max(abs(s1 - 1) * 100, abs(s2 - 1) * 100, abs(x1) / 5, abs(y1) / 5, abs(x2) / 5, abs(y2) / 5)
    return pire, (s1, x1, y1), (s2, x2, y2)


def main(ids, essais):
    for k in ids:
        meilleurs = []
        for n in range(1, essais + 1):
            r = codex_cles.faire(k)
            sc = score(k)
            cand = b002.CLES / f'cle-{k:04d}-candidat{n}.png'
            shutil.copy2(b002.CLES / f'cle-{k:04d}.png', cand)
            meilleurs.append((sc[0], cand))
            print(f'{k} essai {n} : {r} | produit {sc[1]} | décor {sc[2]} | écart {sc[0]:.1f}', flush=True)
            if sc[0] <= 2: break
        best = min(meilleurs)[1]
        p = b002.CLES / f'cle-{k:04d}.png'
        if best.read_bytes() != p.read_bytes():
            codex_cles.archiver(p); shutil.copy2(best, p)
        print(f'{k} : gardée {best.name} (écart {min(meilleurs)[0]:.1f})', flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]; essais = 3
    if '--essais' in a:
        j = a.index('--essais'); essais = int(a[j + 1]); del a[j:j + 2]
    main([int(x) for x in a], essais)
