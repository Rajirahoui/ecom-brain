"""Pose les avis retenus (avis-retenus.json) dans la section « Tildane · Avis » de la fiche ardoise (17/11, demande de Raji).
Lit le modèle de fiche EN LIGNE (pour garder les retouches faites dans l'éditeur), remplace seulement la section « avis »,
puis envoie la section et le modèle sur le thème « base lekverk ».
    python -I -X utf8 poser_avis.py [--essai]      --essai : écrit les fichiers sans rien envoyer"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
LEKVERK = ICI.parent
sys.path.insert(0, str(LEKVERK))
import theme_io as t  # noqa: E402

THEME = '201778626904'
MODELE = 'templates/product.ardoise-lumineuse.json'
NOTE_SOURCE = ("Avis d'acheteurs de cette même ardoise chez notre fabricant, traduits en français. "
               "Ci-dessous, une sélection d'avis 5 étoiles ; la note et la répartition portent sur tous les avis.")


def main(essai):
    d = json.loads((ICI / 'avis-retenus.json').read_text(encoding='utf-8'))
    brut = t.lire(THEME, [MODELE])[MODELE]
    entete, corps = brut[:brut.find('{')], brut[brut.find('{'):]
    m = json.loads(corps)
    av = m['sections']['avis']
    ancien = av['settings']
    e = d['resume']['etoiles']
    av['settings'] = {
        'kicker': ancien.get('kicker') or 'Leurs retours au quotidien',
        'titre': ancien.get('titre') or "Avis sur l'ardoise",
        'bouton': 'Écrire un avis', 'lien': '#',
        'n5': e['5'], 'n4': e['4'], 'n3': e['3'], 'n2': e['2'], 'n1': e['1'],
        'note_source': NOTE_SOURCE, 'plus': "Voir plus d'avis",
    }
    av['blocks'] = {}
    av['block_order'] = []
    for i, a in enumerate(d['avis'], 1):
        k = f'avis_{i:02d}'
        av['blocks'][k] = {'type': 'avis', 'settings': {'etoiles': 5, 'titre': a['titre'], 'texte': a['texte'],
                                                       'auteur': a['auteur'], 'pays': ''}}  # Raji 17-11 : pas de pays
        av['block_order'].append(k)
    sortie = ICI / 'a-envoyer'
    (sortie / 'templates').mkdir(parents=True, exist_ok=True)
    (sortie / 'sections').mkdir(parents=True, exist_ok=True)
    (sortie / MODELE).write_text(entete + json.dumps(m, ensure_ascii=False, indent=2), encoding='utf-8')
    (sortie / 'sections/tdn-avis.liquid').write_text((LEKVERK / 'theme/sections/tdn-avis.liquid').read_text(encoding='utf-8'),
                                                     encoding='utf-8')
    print(f"{len(d['avis'])} avis, résumé {e}")
    if essai:
        return
    # la section d'abord (le modèle référence ses nouveaux réglages et blocs), puis le modèle
    t.pousser(THEME, str(sortie), ['sections/tdn-avis.liquid'])
    t.pousser(THEME, str(sortie), [MODELE])
    print('envoyé sur', THEME)


if __name__ == '__main__':
    main('--essai' in sys.argv)
