"""Remplace la plaque d'une prise « allemande » générée par une plaque de prise française propre prise sur une autre image. Mac et PC.

Écrit sur le PC le 21-11 (copies des groupes 5 et 6). Quand une prise porte trop de marques (point entre les trous, encoches sur
les côtés, clip en bas), le nettoyage pixel par pixel (`prise_nettoyage.py`) casse l'arc du creux. On greffe alors la plaque entière.

Usage : python -I prise_greffe.py <donneur.png> sx0,sy0,sx1,sy1 <cible.png> tx0,ty0,tx1,ty1 <sortie.png> [--teinte]
  sx/tx : boîte de la plaque blanche, bornes exclues, chez le donneur et chez la cible (repérer à l'œil sur un agrandissement
          quadrillé : la détection automatique échoue quand la plaque est posée sur un fond clair).
  --teinte : ramène la plaque greffée à la teinte de la plaque d'origine (75e centile par canal), pour une scène chaude ou sombre.
Donneur de référence : `../tabouret-bois-assise-selle-reglable-v2/copies/tabouret-bois-assise-selle-reglable--bois-et-metal-01.png`,
plaque 109,384,167,446 (prise française à double cadre, broche en haut, déjà nettoyée).
Écrit aussi <sortie.png>.zoom.png (la plaque et ses abords, agrandis 4 fois) pour le contrôle.
"""
import sys

import numpy as np
from PIL import Image


def boite(s: str) -> tuple:
    return tuple(int(v) for v in s.split(','))


def main(argv: list[str]) -> None:
    donneur, sb, cible, tb, sortie = argv[0], boite(argv[1]), argv[2], boite(argv[3]), argv[4]
    S = Image.open(donneur).convert('RGB')
    T = Image.open(cible).convert('RGB')
    g = np.asarray(S.crop(sb).resize((tb[2] - tb[0], tb[3] - tb[1]), Image.LANCZOS)).astype(float)
    if '--teinte' in argv:
        o = np.asarray(T.crop(tb)).astype(float)
        g = g * (np.percentile(o.reshape(-1, 3), 75, axis=0) / np.percentile(g.reshape(-1, 3), 75, axis=0))
    T.paste(Image.fromarray(np.clip(g, 0, 255).astype('uint8')), tb[:2])
    T.save(sortie)
    m = 15
    z = T.crop((tb[0] - m, tb[1] - m, tb[2] + m, tb[3] + m))
    z.resize((z.width * 4, z.height * 4)).save(sortie + '.zoom.png')


if __name__ == '__main__':
    main(sys.argv[1:])
