# -*- coding: utf-8 -*-
"""Nouvelles pages v3 : Aide, Legal, 404, Recherche, Guide7 (desktop + mobile)."""
import re, sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *
from builder_common import _div_bounds, balance_divs

DET_CSS = '<style>.ch-det summary::-webkit-details-marker{display:none} .ch-det summary{list-style:none;cursor:pointer}</style>'

def scan_guide(t, page):
    """Scan adapté aux pages de contenu : l'herbe à chat y est un conseil, pas un bump."""
    import builder_common as B
    keep = "herbe à chat"
    marker = "\u0000CH_OK\u0000"
    B.scan(t.replace(keep, marker), page)

def build(page, drop, out, extra=None):
    order, bl = blocks(page)
    keep = [bl[n] for n in order if n not in drop and not n.startswith(("Bandeau", "Header", "Footer"))]
    t = "\n".join(keep)
    t = swap_imgs(t); t = purge_common(t)
    t = t.replace('Accueil&nbsp;&nbsp;/', '<a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/')
    t = t.replace('Accueil&nbsp;/', '<a href="/" style="color: inherit;">Accueil</a>&nbsp;/')
    t = t.replace('Accueil&nbsp;&nbsp;/&nbsp;&nbsp;Conseils', '<a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/&nbsp;&nbsp;<a href="/pages/guide-maine-coon" style="color: inherit;">Conseils</a>')
    if extra: t = extra(t)
    t = balance_divs(t, page)
    (scan_guide if "Guide7" in page else scan)(t, page)
    open(f"{SP}/theme_out/{out}", "w", encoding="utf-8").write(t)
    print(page, "OK :", len(t))
    return t

def diag(page, drop, out, extra=None):
    try:
        build(page, drop, out, extra)
    except SystemExit as e:
        print(e)
        order, bl = blocks(page)
        keep = [bl[n] for n in order if n not in drop and not n.startswith(("Bandeau", "Header", "Footer"))]
        t = "\n".join(keep)
        for tok in str(e).split(": ")[1].strip("[]'").split("', '"):
            i = t.find(tok); c = 0
            while i >= 0 and c < 2:
                print(f"― {tok}:", repr(t[max(0,i-160):i+90])[-250:]); i = t.find(tok, i+1); c += 1

def fix_aide(t):
    t = t.replace("prenom@exemple.fr", "{EMAIL_CONTACT}")
    t = t.replace('>Suivre ma commande</div>', '>Suivre ma commande</a>')
    t = re.sub(r'<div style="([^"]*)">Suivre ma commande</a>', r'<a href="/pages/suivi-de-commande" style="\1 display: inline-block;">Suivre ma commande</a>', t, count=1)
    return t
diag("Aide", [], "desk_aide.html", fix_aide)
diag("MobileAide", [], "mob_aide.html", fix_aide)
diag("Legal", [], "desk_legal.html")
diag("MobileLegal", [], "mob_legal.html")
diag("Erreur404", [], "desk_404.html")
diag("MobileErreur404", [], "mob_404.html")
def fix_g7(t):
    t = t.replace("Cotes publiées, sisal remplaçable, gabarit d'empreinte à imprimer avant de commander.",
                  "Cotes publiées, sisal remplaçable, dimensions en clair avant de commander.")
    t = t.replace('>Voir Le Massif</div>', '>Voir Le Massif</a>')
    t = re.sub(r'<div style="([^"]*)">Voir Le Massif</a>', r'<a href="/products/le-massif" style="\1 display: inline-block;">Voir Le Massif</a>', t)
    return t
diag("Guide7", [], "desk_guide7.html", fix_g7)
diag("MobileGuide7", [], "mob_guide7.html", fix_g7)
def fix_rech(t):
    return t.replace("Arbre en bois*, 165 cm, cinq niveaux, niche et perchoir", "Arbre en bois*, réglable 144 à 180 cm, niche et perchoirs")
diag("Recherche", ["Etat sans resultat, variante"], "desk_recherche.html", fix_rech)
diag("MobileRecherche", [], "mob_recherche.html", fix_rech)
