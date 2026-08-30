# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *
from builder_common import _div_bounds

def check(t, page, out):
    try:
        scan(t, page)
        open(f"{SP}/theme_out/{out}", "w", encoding="utf-8").write(t)
        print(page, "OK :", len(t))
    except SystemExit as e:
        print(e)
        for tok in str(e).split(": ")[1].strip("[]'").split("', '"):
            i = t.find(tok); c = 0
            while i >= 0 and c < 3:
                print(f"― {tok} @{i}:", repr(t[max(0,i-180):i+110])[-290:]); i = t.find(tok, i+1); c += 1

def links_prod(t):
    t = t.replace(">Le Massif</div>", '>Le Massif</div><a href="/products/le-massif" style="position:absolute; inset:0; z-index:2;" aria-label="Le Massif"></a>', 1) if False else t
    return t

# ═══ COLLECTION desktop ═══
order, bl = blocks("Collection")
t = "\n".join([bl["En-tete collection"], bl["Grille produits"]])
t = swap_imgs(swap := t); t = purge_common(t)
t = t.replace("Des arbres construits comme des meubles : bois véritable*, bouclette et sisal naturel.",
              "Des arbres construits comme des meubles : bois*, bouclette et sisal naturel.")
t = t.replace("Le Griffoir vertical*", "Le griffoir vertical*")
t = t.replace("Arbre en bois*, 165 cm, cinq niveaux, niche et perchoir", "Arbre en bois*, réglable 144 à 180 cm, niche et perchoirs")
t = t.replace('Accueil&nbsp;&nbsp;/', '<a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/')
def linktabs(t):
    for lab, url in [("Tous", "/collections/arbres-a-chat"), ("Sur pied", "/collections/arbres-a-chat"),
                     ("Muraux", "/collections/arbres-muraux"), ("Pièces de rechange", "/collections/pieces-de-rechange")]:
        t = re.sub(r'<(div|span) style="([^"]*)">' + lab + r'</\1>',
                   lambda m, lab=lab, url=url: f'<a href="{url}" style="{m.group(2)} display: inline-block;">{lab}</a>', t, count=1)
    return t
t = linktabs(t)
check(t, "collection-desktop", "desk_collection.html")

# ═══ COLLECTION mobile ═══
order, bm = blocks("MobileCollection")
t = "\n".join([bm["En-tête collection"], bm["Filtres, en rail horizontal"], bm["Grille produits, deux colonnes"]])
t = swap_imgs(t); t = purge_common(t)
t = t.replace("bois véritable*", "bois*")
t = t.replace("Bois*, 165 cm, cinq niveaux, niche et perchoir", "Bois*, réglable 144 à 180 cm, niche et perchoirs")
t = linktabs(t)
check(t, "collection-mobile", "mob_collection.html")

# ═══ GUIDE desktop ═══
order, bl = blocks("Guide")
t = bl["Article"]
t = swap_imgs(t); t = purge_common(t)
t = t.replace("Mis à jour le [date]", "Mis à jour le 29 août 2026")
t = t.replace('>Voir les arbres</div>', '>Voir les arbres</a>')
t = re.sub(r'<div style="([^"]*)">Voir les arbres</a>', r'<a href="/collections/arbres-a-chat" style="\1 display: inline-block;">Voir les arbres</a>', t)
t = t.replace('Accueil&nbsp;&nbsp;/', '<a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/')
check(t, "guide-desktop", "desk_guide.html")

# ═══ GUIDE mobile ═══
order, bm = blocks("MobileGuide")
t = "\n".join([bm["Chapeau d'article"], bm["Corps de l'article"]])
t = swap_imgs(t); t = purge_common(t)
t = t.replace("Mis à jour le [date]", "Mis à jour le 29 août 2026")
t = t.replace('>Voir les arbres</div>', '>Voir les arbres</a>')
t = re.sub(r'<div style="([^"]*)">Voir les arbres</a>', r'<a href="/collections/arbres-a-chat" style="\1 display: inline-block;">Voir les arbres</a>', t)
check(t, "guide-mobile", "mob_guide.html")

# ═══ HISTOIRE desktop ═══
order, bl = blocks("Histoire")
t = "\n".join([bl[n] for n in ["Ouverture", "Le canapé", "Les trois", "Les arbres rachetés", "Les deux colères", "Ce que je fais", "Ce que ça change", "Porte vers le catalogue"]])
t = swap_imgs(t); t = purge_common(t)
t = t.replace("Lire le guide des 7 premiers jours", "Lire le guide Maine Coon")
t = t.replace('href="#"', 'href="/collections/arbres-a-chat"')
def fix_histoire_links(t):
    t = re.sub(r'href="[^"]*"( style="[^"]*">Voir la fiche du Massif</a>)', r'href="/products/le-massif"\1', t)
    t = re.sub(r'href="[^"]*"( style="[^"]*">Voir les pièces de rechange</a>)', r'href="/collections/pieces-de-rechange"\1', t)
    t = re.sub(r'<(div|span) style="([^"]*)">Lire le guide Maine Coon</\1>',
               lambda m: f'<a href="/pages/guide-maine-coon" style="{m.group(2)} display: inline-block;">Lire le guide Maine Coon</a>', t, count=1)
    return t
t = fix_histoire_links(t)
check(t, "histoire-desktop", "desk_histoire.html")

# ═══ HISTOIRE mobile ═══
order, bm = blocks("MobileHistoire")
t = "\n".join([bm[n] for n in ["Ouverture", "Le canapé", "Les trois", "Les arbres rachetés", "Les deux colères", "Ce que je fais", "Ce que ça change", "Porte vers le catalogue"]])
t = swap_imgs(t); t = purge_common(t)
t = t.replace("Lire le guide des 7 premiers jours", "Lire le guide Maine Coon")
t = t.replace('href="#"', 'href="/collections/arbres-a-chat"')
t = fix_histoire_links(t)
check(t, "histoire-mobile", "mob_histoire.html")
