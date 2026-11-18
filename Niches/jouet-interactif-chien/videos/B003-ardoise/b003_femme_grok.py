"""Créa 3 — femme (18/11 soir) : vidéo Grok (Kie, 720p) des plans S01, S03, S20 à partir des images de départ faites par Codex
selon la méthode ziad (`_travail/ziad-femme/cles/`, planche personnage `refs/planche-personnage.png`). Raji : « oui direct » (720p
sans test 480p, 54 cr). Consignes Grok et registre de dépense = ceux de b003v4_femme.py (plafond 150, `_travail/v4femme/`).
  python b003_femme_grok.py grok [S01 S03 S20] | dry | assembler | comparaison
Sortie : B003-version-finale-femme.mp4 (base = B003-version-finale-v3.mp4, seuls S01, S03, S20 changent).
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import b003v4_femme as v4
import b003

ZF = b003.T / 'ziad-femme'
b003.CLES, b003.CLIPS = ZF / 'cles', ZF / 'clips'
v4.SORTIE = ICI / 'B003-version-finale-femme.mp4'
v4.PERSONNE_F = (" Same woman in every frame: same face with green-blue eyes and light freckles, same honey-blond hair in a high "
                 "ponytail, small pearl stud earrings, same royal-blue long-sleeve top, same watch and ring; a woman's hands with five "
                 "fingers; her face keeps its shape while she moves, no morphing.")
PLANS = ['S01', 'S03', 'S20']

if __name__ == '__main__':
    b003.CLIPS.mkdir(parents=True, exist_ok=True)
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(b003.tirer, reste or PLANS): print(l, flush=True)
        print('dépense v4 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif cmd == 'dry':
        for p in reste or PLANS: print(b003.tirer(p, True))
    elif cmd == 'assembler': v4.assembler()
    elif cmd == 'comparaison':
        v4.SORTIE = ICI / 'B003-version-finale-femme.mp4'; v4.comparaison()
    else: print(__doc__)
