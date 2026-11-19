"""Créa 3 femme (19/11 nuit) : accroches gardées par Raji (h1, h2 ; h3 écartée). La 1re phrase est dite face caméra : le plan
S01 (images 0-120) est refait par Grok avec la phrase de l'accroche, avec les clés de la femme A (b003_femme_grok.py,
`_travail/ziad-femme/v2/cles/` 0 et 120). Le montage avec la voix (voix de femme, caler_levres.py) se fera avec les voix.
  python b003_accroches_femme.py grok 1 2
Sorties : _travail/accroches/femme-grok-h{k}/S01-plan.mp4"""
import json, re, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import b003_femme_grok  # noqa: F401  (clés v2 femme A, prompts de la femme, registre v4femme)
import b003

A = ICI / '_travail' / 'accroches'
CFG = json.loads((ICI.parent / '_outils' / 'accroches.json').read_text(encoding='utf-8'))['B003']
b003.PLAFOND = 210.0   # créa 3 : 162 cr + 2 x 18 (Raji, 19/11 : « jusqu'à 500 crédits »)


def grok(k):
    b003.REPLIQUES['S01'] = re.sub(r'\[[^\]]+\]\s*', '', CFG['accroches'][k - 1]).strip()
    b003.CLIPS = A / f'femme-grok-h{k}'; b003.CLIPS.mkdir(parents=True, exist_ok=True)
    return f'h{k} « {b003.REPLIQUES["S01"]} » : ' + b003.tirer('S01')


if __name__ == '__main__':
    if _argv[:1] == ['grok']:
        for k in [int(x) for x in _argv[1:]]: print(grok(k), flush=True)
        print('dépense créa 3 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    else: print(__doc__)
