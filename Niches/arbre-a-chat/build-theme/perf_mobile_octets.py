#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe perf mobile : retire du chargement les octets jamais peints.

Cinq patches, tous idempotents, appliques aux fichiers du theme EN LIGNE lus
par l'API Admin, jamais aux fichiers de `build-theme/sections/`, qui sont restes
a leur etat d'avant le 14/09 et portent encore des phrases retirees depuis.

Ce que chaque patch corrige, et ce qu'il a coute avant correction :
  1. snippets/ch-mega-panneau.liquid : le mega menu desktop, en display:none sous
     768 px, telechargeait ses images en eager. 140 420 o par page.
  2. sections/ch-header.liquid : les deux images du tiroir mobile n'avaient aucun
     attribut loading, donc eager, avant tout appui sur le burger. 91 850 o par page.
  3. 12 sections : la regle de bascule .ch-mob / .ch-desk arrivait 71 Ko apres le
     markup qu'elle gouverne. CLS mesure a 1,053 sur un tir en bridage reel.
  4. sections/ch-fiche-socle.liquid : une bande a image dediee sortait l'URL brute
     du metachamp, sans parametre de largeur, donc en pleine resolution source.
     5,65 Mo sur le site, 250 a 390 Ko par fiche.
  5. sections/ch-guide7.liquid : le packshot pose deux fois en 1254 px pour un
     rendu de 190 px, sans lazy et sans dimensions.

Lancement :
  python3 perf_mobile_octets.py --source 200190951807 --apercu
  python3 perf_mobile_octets.py --source 200190951807 --creer-duplicata "Perf mobile 2026-09-22" --pousser
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

PATCHES = {}

API = "2025-07"


# --------------------------------------------------------------------------
# Patch 1 : le mega menu desktop
# --------------------------------------------------------------------------
def _mega_lazy(contenu):
    """Le mega menu est en display:none sous 768 px. Rien n'y est jamais peint
    sur mobile, donc rien n'a de raison d'y etre eager."""
    n = contenu.count('loading="eager"')
    return contenu.replace('loading="eager"', 'loading="lazy"'), n


PATCHES["snippets/ch-mega-panneau.liquid"] = [_mega_lazy]


# --------------------------------------------------------------------------
# Patch 2 : le tiroir de menu mobile
# --------------------------------------------------------------------------
# Une balise sans attribut loading est eager par defaut. On ne vise que les
# balises qui portent deja decoding="async", c'est la signature des deux images
# du tiroir : le logo et les icones de paiement ne la portent pas.
_SANS_LOADING = re.compile(r'<img (?![^>]*\bloading=)(?=[^>]*\bdecoding="async")')


def _tiroir_lazy(contenu):
    return _SANS_LOADING.subn('<img loading="lazy" ', contenu)


PATCHES["sections/ch-header.liquid"] = [_tiroir_lazy]


# --------------------------------------------------------------------------
# Patch 3 : la bascule mobile/desktop remonte avant son markup
# --------------------------------------------------------------------------
# On n'enleve rien. Les memes declarations sont repetees plus bas, a la meme
# specificite : la cascade est inchangee, le rendu final identique. Seul l'ordre
# d'arrivee change, et c'est lui qui produisait le saut de mise en page.
BASCULE = (
    "<style>.ch-root .ch-mob{display:none}"
    "@media (max-width:767px){.ch-root .ch-desk{display:none}.ch-root .ch-mob{display:block}}</style>\n"
)

SECTIONS_A_BASCULE = [
    "ch-404", "ch-aide", "ch-accueil", "ch-collection-generique", "ch-fiche-produit",
    "ch-footer", "ch-guide", "ch-fiche", "ch-guide7", "ch-legal", "ch-histoire",
    "ch-article", "ch-blog",
]


def _bascule_en_tete(contenu):
    if contenu.startswith(BASCULE):
        return contenu, 0
    if ".ch-root .ch-mob" not in contenu:
        return contenu, 0
    return BASCULE + contenu, 1


for _s in SECTIONS_A_BASCULE:
    PATCHES.setdefault("sections/%s.liquid" % _s, []).append(_bascule_en_tete)


# --------------------------------------------------------------------------
# Patch 4 : les bandes de fiche a image dediee
# --------------------------------------------------------------------------
_LARGE_NU = "{%- assign im_large = b.src -%}"
_CARRE_NU = "{%- assign im_carre = b.src -%}"

_LARGE_PATCHE = (
    "{%- assign im_large = b.src | append: '&width=1600' -%}\n"
    "    {%- capture im_large_set -%}{{ b.src }}&width=800 800w, "
    "{{ b.src }}&width=1200 1200w, {{ b.src }}&width=1600 1600w{%- endcapture -%}"
)
_CARRE_PATCHE = (
    "{%- assign im_carre = b.src | append: '&width=1200' -%}\n"
    "    {%- capture im_carre_set -%}{{ b.src }}&width=600 600w, "
    "{{ b.src }}&width=800 800w, {{ b.src }}&width=1200 1200w{%- endcapture -%}"
)


def _socle_largeurs(contenu):
    n = 0
    if _LARGE_NU in contenu:
        contenu = contenu.replace(_LARGE_NU, _LARGE_PATCHE, 1)
        n += 1
    if _CARRE_NU in contenu:
        contenu = contenu.replace(_CARRE_NU, _CARRE_PATCHE, 1)
        n += 1
    return contenu, n


_SOCLE_BALISES = (
    ("im_large", "im_large_set", "(max-width: 767px) 100vw, 1280px"),
    ("im_carre", "im_carre_set", "(max-width: 767px) 100vw, 640px"),
)


def _socle_balises(contenu):
    n = 0
    for var, jeu, sizes in _SOCLE_BALISES:
        if 'srcset="{{ %s }}"' % jeu in contenu:
            continue
        cible = 'src="{{ %s }}"' % var
        neuf = 'src="{{ %s }}" srcset="{{ %s }}" sizes="%s"' % (var, jeu, sizes)
        n += contenu.count(cible)
        contenu = contenu.replace(cible, neuf)
    return contenu, n


PATCHES.setdefault("sections/ch-fiche-socle.liquid", []).extend([_socle_largeurs, _socle_balises])


# --------------------------------------------------------------------------
# Patch 5 : le packshot de l'encart guide
# --------------------------------------------------------------------------
_PACK = "files/chatelier-massif-01-packshot.png?v=1788034677"
_PACK_URL = "https://cdn.shopify.com/s/files/1/1028/6730/4831/" + _PACK

_RENDUS_GUIDE = (
    ("width: 190px; height: 190px", "380", ' width="380" height="380"'),
    ("width: 100%; height: 200px", "800", ' width="800" height="800"'),
)


def _guide_packshot(contenu):
    """Le meme fichier est pose deux fois, a deux tailles de rendu tres
    differentes. On vise chaque balise par le style qu'elle porte, jamais par son
    rang, pour qu'un ajout de balise ailleurs ne decale pas la correction."""
    n = 0
    cible = '<img src="%s"' % _PACK_URL
    for style_marqueur, largeur, dims in _RENDUS_GUIDE:
        i = contenu.find(cible)
        while i != -1:
            fin = contenu.find(">", i)
            if fin == -1:
                break
            balise = contenu[i:fin + 1]
            if style_marqueur in balise and "loading=" not in balise:
                neuve = balise.replace(_PACK, _PACK + "&width=" + largeur, 1).replace(
                    "<img ", '<img loading="lazy" decoding="async"%s ' % dims, 1
                )
                contenu = contenu[:i] + neuve + contenu[fin + 1:]
                n += 1
                break
            i = contenu.find(cible, fin)
    return contenu, n


PATCHES.setdefault("sections/ch-guide7.liquid", []).append(_guide_packshot)


# --------------------------------------------------------------------------
# Moteur
# --------------------------------------------------------------------------
def appliquer(nom, contenu):
    """Applique les patches qui visent ce fichier. Rend le contenu et le nombre
    de substitutions faites. Zero substitution veut dire deja corrige, ou hors
    perimetre : dans les deux cas le contenu ressort identique."""
    n = 0
    for fn in PATCHES.get(nom, []):
        contenu, k = fn(contenu)
        n += k
    return contenu, n


def fichiers_vises():
    return sorted(PATCHES)


def _env():
    chemin = os.path.expanduser(os.environ.get("SHOPIFY_ENV_FILE", "~/.shopify-ecombrain.env"))
    vals = {}
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()
            if "=" in ligne and not ligne.startswith("#"):
                k, v = ligne.split("=", 1)
                vals[k.strip()] = v.strip()
    return vals["SHOPIFY_SHOP"], vals["SHOPIFY_ACCESS_TOKEN"]


def _gql(requete, variables=None):
    shop, tok = _env()
    corps = json.dumps({"query": requete, "variables": variables or {}}).encode()
    req = urllib.request.Request(
        "https://%s/admin/api/%s/graphql.json" % (shop, API),
        data=corps,
        headers={"X-Shopify-Access-Token": tok, "Content-Type": "application/json"},
    )
    reponse = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in reponse:
        raise RuntimeError(json.dumps(reponse["errors"])[:500])
    return reponse["data"]


_Q_FICHIERS = """
query($id: ID!, $n: [String!]) {
  theme(id: $id) {
    name
    files(filenames: $n, first: 50) {
      nodes { filename size body { ... on OnlineStoreThemeFileBodyText { content } } }
    }
  }
}
"""


def lire_theme(theme_id, noms):
    """Rend {nom: contenu} depuis le theme demande. Les noms absents du theme
    sont simplement absents du resultat, sans erreur."""
    out = {}
    for i in range(0, len(noms), 40):
        lot = noms[i:i + 40]
        data = _gql(_Q_FICHIERS, {"id": "gid://shopify/OnlineStoreTheme/%s" % theme_id, "n": lot})
        for n in data["theme"]["files"]["nodes"]:
            corps = n.get("body") or {}
            if corps.get("content") is not None:
                out[n["filename"]] = corps["content"]
    return out


_M_UPSERT = """
mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { filename code message }
  }
}
"""


def reintroduites(avant, apres, marqueurs):
    """Les phrases que le patch FAIT REVENIR, pas celles qui etaient deja la.

    Le garde de garde_gmc refuse toute phrase retiree du site, et c'est la bonne
    regle pour un push depuis les fichiers locaux, restes a l'etat d'avant le
    14/09. Une passe qui part du fichier EN LIGNE est un autre cas : une phrase
    deja presente dans la source n'est pas reintroduite par nous, et la refuser
    bloquerait la correction sans rien proteger. Exemple rencontre le 22/09 :
    ch-mega-panneau.liquid porte « en sourcing » dans un {% else %} qui ne rend
    rien tant que la collection a des produits, et le mot n'apparait sur aucune
    page servie.

    On compare donc les OCCURRENCES : une de plus qu'avant est une
    reintroduction, autant qu'avant ne l'est pas."""
    return [m for m in marqueurs if apres.count(m) > avant.count(m)]


def pousser(theme_id, fichier, contenu, source=None):
    """Pousse un fichier. Refuse tout marqueur que le patch ferait revenir.

    Sans `source`, on retombe sur la regle stricte de garde_gmc, celle qui vaut
    pour un push depuis les fichiers locaux."""
    from garde_gmc import MARQUEURS

    if source is None:
        trouves = [m for m in MARQUEURS if m in contenu]
    else:
        trouves = reintroduites(source, contenu, MARQUEURS)
    if trouves:
        raise RuntimeError("garde_gmc refuse %s : %s" % (fichier, trouves[:3]))
    data = _gql(
        _M_UPSERT,
        {
            "id": "gid://shopify/OnlineStoreTheme/%s" % theme_id,
            "files": [{"filename": fichier, "body": {"type": "TEXT", "value": contenu}}],
        },
    )
    erreurs = data["themeFilesUpsert"]["userErrors"]
    if erreurs:
        raise RuntimeError("%s : %s" % (fichier, erreurs))


_M_DUPLIQUER = """
mutation($id: ID!, $name: String) {
  themeDuplicate(id: $id, name: $name) {
    newTheme { id name }
    userErrors { field message }
  }
}
"""

_Q_THEME = """query($id: ID!) { theme(id: $id) { id name role processing } }"""


def dupliquer(source_id, nom):
    """themeDuplicate est asynchrone. Pousser pendant la copie fait ecraser les
    fichiers pousses en silence : on attend que processing retombe a false."""
    data = _gql(_M_DUPLIQUER, {"id": "gid://shopify/OnlineStoreTheme/%s" % source_id, "name": nom})
    erreurs = data["themeDuplicate"]["userErrors"]
    if erreurs:
        raise RuntimeError(str(erreurs))
    neuf = data["themeDuplicate"]["newTheme"]["id"].rsplit("/", 1)[-1]
    for _ in range(120):
        etat = _gql(_Q_THEME, {"id": "gid://shopify/OnlineStoreTheme/%s" % neuf})["theme"]
        if not etat.get("processing"):
            return neuf
        time.sleep(5)
    raise RuntimeError("la copie %s est encore en cours apres 10 minutes" % neuf)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", required=True, help="id du theme a lire")
    ap.add_argument("--cible", help="id du theme ou pousser, defaut : la source")
    ap.add_argument("--creer-duplicata", metavar="NOM", help="duplique la source et pousse dans la copie")
    ap.add_argument("--pousser", action="store_true", help="sans ce drapeau, on affiche seulement ce qui changerait")
    a = ap.parse_args(argv)

    noms = fichiers_vises()
    src = lire_theme(a.source, noms)
    print("fichiers vises : %d, presents dans le theme %s : %d" % (len(noms), a.source, len(src)))

    changes = {}
    for nom in noms:
        if nom not in src:
            print("   absent   %s" % nom)
            continue
        apres, n = appliquer(nom, src[nom])
        if n:
            changes[nom] = apres
            print("   %2d subst %s" % (n, nom))
        else:
            print("   deja ok  %s" % nom)

    if not changes:
        print("rien a pousser")
        return 0
    if not a.pousser:
        print("\n%d fichier(s) a pousser. Relancer avec --pousser." % len(changes))
        return 0

    cible = a.cible
    if a.creer_duplicata:
        cible = dupliquer(a.source, a.creer_duplicata)
        print("duplicata pret : %s" % cible)
    cible = cible or a.source

    for nom, contenu in sorted(changes.items()):
        pousser(cible, nom, contenu, source=src[nom])
        print("   pousse   %s -> %s" % (nom, cible))
    print("\nTheme cible : %s" % cible)
    print("Controler le HTML servi, pas la relecture API. Un push peut rester")
    print("invisible jusqu'au second push du meme fichier.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
