"""Pose le panier latéral Tildane (Raji 17/11) sur le thème « base lekverk » :
fichiers tdnp-* + appel dans layout/theme.liquid, retrait du script « panier Horizon » de la fiche, et 14 j -> 30 j sur la fiche.
Sauvegarde de chaque fichier modifié dans panier/sauvegarde/ avant envoi.
    python -I -X utf8 panier/poser_panier.py      (depuis lekverk/)"""
import re
import shutil
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
LEK = ICI.parent
sys.path.insert(0, str(LEK))
import theme_io as t  # noqa: E402

T = '201778626904'
E = ICI / 'a-envoyer'
SAUV = ICI / 'sauvegarde'
if E.exists():
    shutil.rmtree(E)
for d in ('sections', 'snippets', 'assets', 'layout', 'templates'):
    (E / d).mkdir(parents=True)

NOUVEAUX = ['sections/tdnp-panier.liquid', 'snippets/tdnp-panier-article.liquid', 'snippets/tdnp-panier-icone.liquid',
            'snippets/tdnp-panier-reassurance.liquid', 'assets/tdnp-panier.css', 'assets/tdnp-panier.js', 'assets/tdnp-bandeau.webp']
for n in NOUVEAUX:
    shutil.copy(ICI / n, E / n)

MODIFS = ['layout/theme.liquid', 'sections/tdn-produit.liquid', 'snippets/tdn-reassurance.liquid',
          'templates/product.ardoise-lumineuse.json']
live = t.lire(T, MODIFS)
for n, c in live.items():
    (SAUV / n).parent.mkdir(parents=True, exist_ok=True)
    (SAUV / n).write_text(c, encoding='utf-8')

# 1. mise en page : style dans <head>, panier + script avant </body>
lay = live['layout/theme.liquid']
if 'tdnp-panier' not in lay:
    assert lay.count('</head>') == 1 and lay.count('</body>') == 1
    lay = lay.replace('</head>', "  {{ 'tdnp-panier.css' | asset_url | stylesheet_tag }}\n  </head>", 1)
    lay = lay.replace('</body>', "    {% section 'tdnp-panier' %}\n    <script src=\"{{ 'tdnp-panier.js' | asset_url }}\" defer></script>\n  </body>", 1)
(E / 'layout/theme.liquid').write_text(lay, encoding='utf-8')

# 2. fiche : on retire le script qui ouvrait le panier Horizon (le nouveau panier gère l'ajout)
p = live['sections/tdn-produit.liquid']
p, nb = re.subn(r'<script type="module">\n  // Raji 17/11 : « Ajouter au panier » ouvre le panier latéral.*?</script>\n', '', p, flags=re.S)
print('script Horizon retiré :', nb)
(E / 'sections/tdn-produit.liquid').write_text(p, encoding='utf-8')

# 3. 14 jours -> 30 jours sur la fiche (Raji : « met 30j dans toute la fiche prod »)
r = live['snippets/tdn-reassurance.liquid']
r = r.replace('<span><strong>Retours gratuits</strong> sous 14 jours</span>', '<span><strong>Garantie 30 jours</strong>, retours gratuits</span>')
r = r.replace("retours gratuits sous 14 jours : politique de retour", "garantie 30 jours, retours gratuits : politique de retour (passée à 30 jours le 17/11)")
assert '14 jours' not in r, r
(E / 'snippets/tdn-reassurance.liquid').write_text(r, encoding='utf-8')
m = live['templates/product.ardoise-lumineuse.json']
m2 = re.sub(r'Retours gratuits sous 14(\s|\xa0)jours après réception', 'Garantie 30 jours : retours gratuits sous 30 jours après réception', m)
assert m2 != m and not re.search(r'14(\s|\xa0)jours', m2)
(E / 'templates/product.ardoise-lumineuse.json').write_text(m2, encoding='utf-8')

t.pousser(T, str(E), [n for n in NOUVEAUX if not n.startswith('sections/')])
t.pousser(T, str(E), ['sections/tdnp-panier.liquid'])
t.pousser(T, str(E), MODIFS)
for n in NOUVEAUX + MODIFS:
    (LEK / 'theme' / n).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(E / n, LEK / 'theme' / n)
