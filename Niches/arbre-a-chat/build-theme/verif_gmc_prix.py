#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle Merchant Center : le prix affiche a l'ouverture egale le prix du flux.

C'est la tache qui autorise, ou refuse, la publication (tache 9 du plan bloc
formules). Rien ne part live avant qu'elle passe.

Sur chacune des 20 fiches publiques (handles lus depuis build-theme/paliers.py,
memes lecteurs que verif_paliers.py, aucun catalogue reecrit), trois egalites :

  1. le prix du JSON-LD (Offer.price) egale le prix de la variante par defaut
     du produit, lu du flux public /products.json (ce que Merchant Center
     consulte reellement) ;
  2. le prix ecrit dans le bouton d'achat (.ch-cta-prix) au chargement, sans
     aucun clic (page recuperee par urllib, aucun JS n'a tourne), egale ce
     meme prix ;
  3. aucun prix barre n'apparait sur le palier coche a l'ouverture, qui doit
     etre le palier "seul" : verifie en deux temps, la cle du/des radio(s)
     coche(s) au chargement vaut "seul", et chaque balise .ch-cta-barre porte
     bien l'attribut "hidden" tel que rendu par Liquid (jamais un JS qui
     tournerait ici, on lit du HTML brut).

Thread THEME D'APERCU uniquement (199961215359 par defaut). Jamais le theme en
ligne par defaut : le porte-cookies pose le cookie d'apercu sur la premiere
requete (la racine du site), puis chaque fiche est lue avec le MEME
porte-cookies. Sans cette sequence, le cookie n'est jamais pose et toutes les
pages suivantes rendent silencieusement le theme en ligne (meme motif que
verif_conseils.py). Chaque page est en plus controlee : elle doit declarer
l'id de theme demande dans `Shopify.theme`, sinon le script refuse de
conclure au lieu de rendre un resultat qui semblerait passer.

Usage :
    python3 verif_gmc_prix.py                  # theme d'apercu 199961215359
    python3 verif_gmc_prix.py --theme <id>      # un autre theme d'apercu
    python3 verif_gmc_prix.py --live            # theme EN LIGNE, explicite uniquement
"""
import http.cookiejar
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, EXCLUES, SANS_PACK  # noqa: E402

BASE = "https://chateliers.com"
THEME_APERCU_DEFAUT = "199961215359"
THEME_LIVE = "199887847807"

# Les 20 handles publics : memes ensembles que verif_paliers.py (aucune
# deuxieme liste tapee a la main). FICHES porte les 4 fibres de poteau comme
# cles distinctes (le for-loop de paliers.py les copie), donc l'union vaut 20.
HANDLES = sorted(set(FICHES) | set(EXCLUES) | set(SANS_PACK))


def ouvreur():
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    op.addheaders = [("User-Agent", "Mozilla/5.0 (verif GMC Chateliers, tache 9)")]
    return op


def charger(ouvre, url, tentatives=3):
    """GET simple, tolerant au 429 (memoire storefront-429-lu-comme-une-page-vide) :
    on attend et on rejoue plutot que de lire un 429 comme un contenu valide."""
    derniere = None
    for i in range(tentatives):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with ouvre.open(req, timeout=60) as r:
                assert r.status == 200, f"{url} rend {r.status}"
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            derniere = e
            if e.code == 429 and i < tentatives - 1:
                time.sleep(10)
                continue
            raise
    raise derniere


def theme_rendu(html):
    m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', html)
    return m.group(1) if m else None


def prix_catalogue():
    """handle -> prix de la variante par defaut, lu du flux PUBLIC (le meme
    que consulte Merchant Center), pas de l'Admin API : c'est le prix du
    flux, exactement ce que ce controle doit egaler."""
    d = json.loads(charger(ouvreur(), f"{BASE}/products.json?limit=250"))
    return {p["handle"]: float(p["variants"][0]["price"]) for p in d["products"]}


def prix_jsonld(html):
    for bloc in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            d = json.loads(bloc)
        except ValueError:
            continue
        trouve = []

        def marche(o):
            if isinstance(o, dict):
                if "price" in o and "priceCurrency" in o:
                    trouve.append(float(o["price"]))
                for v in o.values():
                    marche(v)
            elif isinstance(o, list):
                for v in o:
                    marche(v)
        marche(d)
        if trouve:
            return trouve[0]
    raise AssertionError("aucun prix dans le JSON-LD")


def prix_cta(html):
    """Tous les prix ecrits dans les boutons d'achat (.ch-cta-prix) au
    chargement, sans clic (urllib ne fait tourner aucun JS). Plusieurs
    occurrences existent par page (bouton principal, bandeau sticky) : elles
    doivent toutes s'accorder, donc on les rend TOUTES plutot que la
    premiere seule."""
    valeurs = re.findall(r'class="ch-cta-prix"[^>]*>\s*([\d\s ]+,\d{2})', html)
    assert valeurs, "aucun prix dans le bouton d'achat"
    return [float(v.replace(" ", "").replace(" ", "").replace(",", ".")) for v in valeurs]


def paliers_coches(html):
    """Cle(s) du/des radio(s) 'ch-formule' coches au chargement (une par
    branche desktop/mobile quand le bloc formules existe sur la page)."""
    return re.findall(r'name="ch-formule"[^>]*value="([^"]+)"\s+checked\b', html)


def barres_non_cachees(html):
    """Balises .ch-cta-barre qui NE portent PAS l'attribut hidden tel que
    rendu (aucun JS n'a tourne : c'est strictement ce que Liquid a ecrit)."""
    return [tag for tag in re.findall(r'<s class="ch-cta-barre"[^>]*>', html)
            if not re.search(r'\bhidden\b', tag)]


ECHECS = []
LIGNES = []  # une entree par fiche, pour le tableau du rapport


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)
    return condition


def controler_fiche(ouvre, handle, prix_flux, theme_id):
    url = f"{BASE}/products/{handle}"
    html = charger(ouvre, url)
    rendu = theme_rendu(html)
    exiger(rendu == theme_id,
           f"{handle} : theme rendu {rendu} == theme demande {theme_id} "
           f"(sinon on lirait le mauvais theme sans le savoir)")

    jsonld = prix_jsonld(html)
    ctas = prix_cta(html)
    coches = paliers_coches(html)
    non_cachees = barres_non_cachees(html)

    eg_jsonld = abs(jsonld - prix_flux) < 0.005
    eg_cta = all(abs(c - prix_flux) < 0.005 for c in ctas)
    seul_ouvert = bool(coches) and all(c == "seul" for c in coches)
    aucun_barre = not non_cachees

    exiger(eg_jsonld, f"{handle} : JSON-LD {jsonld} == flux {prix_flux}")
    exiger(eg_cta, f"{handle} : CTA {ctas} == flux {prix_flux}")
    exiger(seul_ouvert,
           f"{handle} : palier(s) coche(s) a l'ouverture {coches or '(aucun trouve)'} == ['seul']")
    exiger(aucun_barre,
           f"{handle} : aucune balise .ch-cta-barre visible au chargement "
           f"({len(non_cachees)} non cachee(s) trouvee(s))" if non_cachees
           else f"{handle} : aucune balise .ch-cta-barre visible au chargement")

    LIGNES.append({
        "handle": handle, "flux": prix_flux, "jsonld": jsonld, "cta": ctas,
        "coches": coches, "barres_non_cachees": len(non_cachees),
        "jsonld_ok": eg_jsonld, "cta_ok": eg_cta, "seul_ok": seul_ouvert,
        "barre_ok": aucun_barre,
    })


def main():
    theme_id = THEME_APERCU_DEFAUT
    if "--live" in sys.argv:
        theme_id = None  # aucun preview_theme_id pose : lit le theme en ligne, explicitement
    elif "--theme" in sys.argv:
        theme_id = sys.argv[sys.argv.index("--theme") + 1]

    ouvre = ouvreur()
    if theme_id:
        print(f"apercu vise : theme {theme_id}")
        page_racine = charger(ouvre, f"{BASE}/?preview_theme_id={theme_id}")
        rendu_racine = theme_rendu(page_racine)
        exiger(rendu_racine == theme_id,
               f"cookie d'apercu pose : racine rend le theme {rendu_racine} "
               f"(demande {theme_id})")
    else:
        print("--live explicite : theme EN LIGNE, aucun cookie d'apercu pose")
        theme_id = THEME_LIVE  # ce que la racine doit rendre sans cookie d'apercu

    print("\nprix du flux (/products.json, le meme que Merchant Center)")
    flux = prix_catalogue()
    exiger(set(flux) == set(HANDLES),
           f"le flux et paliers.py (FICHES+EXCLUES+SANS_PACK) portent les memes "
           f"20 handles (ecart : {set(flux) ^ set(HANDLES)})")

    print(f"\ncontrole des {len(HANDLES)} fiches (theme {theme_id})")
    for handle in HANDLES:
        print(f"\n{handle}")
        if handle not in flux:
            exiger(False, f"{handle} absent du flux /products.json")
            continue
        time.sleep(1.2)  # espacement volontaire, memoire storefront-429
        controler_fiche(ouvre, handle, flux[handle], theme_id)

    print(f"\n{len(ECHECS)} echec(s) sur {len(HANDLES)} fiches")
    print("\n=== JSON (pour le rapport) ===")
    print(json.dumps(LIGNES, ensure_ascii=False, indent=2))
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
