#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le lien « Gérer les cookies » rouvre les preferences du bandeau, profil Chrome neuf.

Parcours : accueil (avec preview_theme_id si --theme vise une copie), clic sur
Refuser pour fermer le bandeau (le cas reel : un visiteur qui a deja choisi et
change d'avis), defilement jusqu'au lien du pied de page, vrai clic souris apres
hit-test, puis la fenetre « Preferences en matiere de cookies » doit etre visible.
Deux largeurs, une navigation chacune : le pied de page porte deux colonnes
INFORMATIONS (ordinateur, mobile) et une seule est affichee a une largeur donnee ;
le harnais vise le lien VISIBLE, jamais le premier du document.

Refuse de conclure sur la page de verification (429), et sur un autre theme que
celui vise : Shopify.theme.id est relu dans la page, le cookie d'apercu n'est
jamais cru sur parole.

Usage : python3 verif_lien_cookies.py [--theme <id>]   (sans --theme : theme en ligne)
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SEL_LIEN = 'a[href="/pages/confidentialite#cookies"]'
CIBLE = '[data-verif-cible="1"]'
LARGEURS = (390, 1280)
DIALOGUE = "#shopify-pc__prefs__dialog"


def verdict(etat):
    """etat : theme_servi, theme_attendu, lien_present, dialogue_avant, clic, dialogue_visible.
    Rend la liste des ecarts, vide si conforme. S'arrete au premier ecart bloquant."""
    if etat["theme_servi"] != etat["theme_attendu"]:
        return [f"theme servi {etat['theme_servi']} au lieu de {etat['theme_attendu']}"]
    if not etat["lien_present"]:
        return ["lien « Gérer les cookies » absent du pied de page"]
    if etat.get("dialogue_avant", True):
        return ["fenetre des preferences deja ouverte avant le clic : le clic ne prouverait rien"]
    if not etat["clic"]:
        return ["clic impossible sur le lien (masque ou recouvert)"]
    if not etat["dialogue_visible"]:
        return ["fenetre des preferences cookies non ouverte apres le clic"]
    return []


def theme_principal():
    from shopify import gql
    r = gql("{ themes(first: 20, roles: [MAIN]) { nodes { id } } }")
    return r["data"]["themes"]["nodes"][0]["id"].split("/")[-1]


def mesurer(attendu, apercu, largeur, port):
    from verif_consent_google import ACCUEIL, BTN_REFUSER, Navigateur

    url = f"{ACCUEIL}?preview_theme_id={attendu}" if apercu else ACCUEIL
    n = Navigateur(port)
    try:
        n.cmd("Emulation.setDeviceMetricsOverride", width=largeur, height=900,
              deviceScaleFactor=1, mobile=largeur < 768)
        n.goto(url, wait=1)
        n.attendre(6)
        if "Verifying your connection" in (n.js("document.body.innerText") or ""):
            raise SystemExit("boutique en 429 (page de verification) : aucune conclusion")
        servi = n.js("window.Shopify && Shopify.theme ? String(Shopify.theme.id) : null")
        if n.js(f"!!document.querySelector('{BTN_REFUSER}')"):
            n.cliquer(BTN_REFUSER)
            n.attendre(2)
        present = bool(n.js(f"""(() => {{
            const v = [...document.querySelectorAll('{SEL_LIEN}')].find(a => a.offsetParent);
            if (v) v.setAttribute('data-verif-cible', '1');
            return !!v; }})()"""))
        visible = f"""(() => {{ const d = document.querySelector('{DIALOGUE}');
            return !!(d && getComputedStyle(d).display !== 'none' && d.getBoundingClientRect().height > 0); }})()"""
        avant = bool(n.js(visible))
        clic = ouvert = False
        if present and not avant:
            n.js(f"document.querySelector('{CIBLE}').scrollIntoView({{block: 'center'}})")
            n.attendre(2)
            clic = n.cliquer(CIBLE)
            n.attendre(2)
            ouvert = bool(n.js(visible))
        return {"theme_servi": servi, "theme_attendu": attendu, "lien_present": present,
                "dialogue_avant": avant, "clic": clic, "dialogue_visible": ouvert}
    finally:
        n.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme")
    a = ap.parse_args()
    attendu = a.theme or theme_principal()
    echec = False
    for i, largeur in enumerate(LARGEURS):
        etat = mesurer(attendu, apercu=bool(a.theme), largeur=largeur, port=9361 + i)
        ecarts = verdict(etat)
        echec = echec or bool(ecarts)
        print(f"{'ok   ' if not ecarts else 'ECHEC'} lien Gérer les cookies a {largeur} px  {etat}")
        for e in ecarts:
            print("      ", e)
    return 1 if echec else 0


if __name__ == "__main__":
    sys.exit(main())
