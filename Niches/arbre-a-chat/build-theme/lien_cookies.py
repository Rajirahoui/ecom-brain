#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lien « Gérer les cookies » dans le pied de page (2026-10-02).

Le bandeau Shopify se rouvre par window.privacyBanner.showPreferences() : un
visiteur qui a deja choisi doit pouvoir changer d'avis aussi simplement qu'il a
accepte (cerveau 01, section 6). Le lien se pose dans la colonne INFORMATIONS de
ch-footer (ordinateur et mobile), juste apres « Confidentialité (RGPD) ». Sans l'API du bandeau (region
ou le bandeau n'est pas servi), le lien mene a la section cookies de la page de
confidentialite.

Lecture et ecriture du fichier EN LIGNE du theme vise, jamais de la copie locale :
les sections de build-theme/sections/ sont perimees (voir garde_gmc.py).

Usage :
    python3 lien_cookies.py --theme <id>                         essai a blanc
    python3 lien_cookies.py --theme <id> --ecrire                ecrit sur une copie
    python3 lien_cookies.py --theme <id MAIN> --ecrire --go-raji  ecrit sur le theme en ligne
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

FICHIER = "sections/ch-footer.liquid"
ATTENDU = 2  # colonne INFORMATIONS : ordinateur puis mobile
ANCRE = '<a href="/pages/confidentialite" style="color: inherit;">Confidentialité (RGPD)</a>'
LIEN = ('<a href="/pages/confidentialite#cookies" '
        'onclick="if (window.privacyBanner) { window.privacyBanner.showPreferences(); return false; }" '
        'style="color: inherit;">Gérer les cookies</a>')

LIRE = """query($id:ID!,$n:[String!]){ theme(id:$id){ name role
  files(first:5, filenames:$n){ nodes{ filename
    body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
UPSERT = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename }
    userErrors{ filename message } } }"""


def poser_lien(txt):
    """Rend (texte, statut) : statut « pose » ou « deja ». La colonne INFORMATIONS
    existe deux fois (ordinateur, mobile) : ValueError si l'ancre n'y est pas
    exactement deux fois, si elle n'est pas seule sur sa ligne, ou si le lien
    n'est pose qu'a moitie."""
    n, poses = txt.count(ANCRE), txt.count(LIEN)
    if n != ATTENDU:
        raise ValueError(f"{n} ancre(s) « Confidentialité (RGPD) », {ATTENDU} attendue(s)")
    if poses == ATTENDU:
        return txt, "deja"
    if poses:
        raise ValueError(f"lien pose {poses} fois sur {ATTENDU} : etat a moitie ecrit")
    morceaux, reste = [], txt
    for _ in range(ATTENDU):
        debut = reste.index(ANCRE)
        indent = reste[reste.rfind("\n", 0, debut) + 1:debut]
        if indent.strip():
            raise ValueError("l'ancre n'est pas seule sur sa ligne")
        fin = debut + len(ANCRE)
        morceaux.append(reste[:fin] + "\n" + indent + LIEN)
        reste = reste[fin:]
    return "".join(morceaux) + reste, "pose"


def main():
    from garde_gmc import chaines_fautives, fichiers_interdits
    from shopify import gql

    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", required=True)
    ap.add_argument("--ecrire", action="store_true")
    ap.add_argument("--go-raji", action="store_true")
    a = ap.parse_args()

    gid = f"gid://shopify/OnlineStoreTheme/{a.theme}"
    t = gql(LIRE, {"id": gid, "n": [FICHIER]})["data"]["theme"]
    print(f"Theme {a.theme} « {t['name']} » ({t['role']})")
    if t["role"] == "MAIN" and a.ecrire and not a.go_raji:
        raise SystemExit("ARRET : theme en ligne. Ecrire d'abord sur une copie, puis --go-raji.")
    txt = t["files"]["nodes"][0]["body"]["content"]
    neuf, statut = poser_lien(txt)
    if statut == "deja":
        print("Lien deja pose. Rien a ecrire.")
        return
    if fichiers_interdits(t["name"], [(FICHIER, neuf)]):
        raise SystemExit(f"ARRET garde : {chaines_fautives(neuf)}")
    print(f"  + {LIEN[:60]}...  apres « Confidentialité (RGPD) »")
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    r = gql(UPSERT, {"id": gid, "f": [{"filename": FICHIER, "body": {"type": "TEXT", "value": neuf}}]})
    err = r["data"]["themeFilesUpsert"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    relu = gql(LIRE, {"id": gid, "n": [FICHIER]})["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
    ok = relu == neuf
    print(f"Ecrit. Relecture : {'conforme' if ok else 'ECHEC'}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
