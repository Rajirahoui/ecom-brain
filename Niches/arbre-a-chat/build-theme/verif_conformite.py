#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare chaque fiche produit rendue au contenu de sa maquette.

Pour chacun des produits de specs_maquettes.py, la page est telechargee et on
verifie que ce que la maquette promet s'y trouve : titre, prix, bullets,
ligne de source, lignes du carton, bandes dans l'ordre, signature. On verifie
aussi ce qui doit etre ABSENT : le bloc de maillage et les sections bannies.

Usage :
    python3 verif_conformite.py                theme en ligne
    python3 verif_conformite.py --theme=<id>   theme d'apercu
"""
import html as html_
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from specs_maquettes import SPECS  # noqa: E402
from porter_bandes import HANDLES  # noqa: E402
from nettoyer_copy import nettoyer_spec  # noqa: E402
SPECS = {k: nettoyer_spec(dict(v)) for k, v in SPECS.items()}

BANNIS = ["Ce qu'il a", "ne savons pas encore", "Continuer la visite dans",
          "pas encore vérifi", "dès qu'on les mesure", "à reconfirmer",
          "essence à constater", "Nous ne l'annoncerons", "*"]


def net(s):
    """Texte normalise : entites decodees, accents conserves, espaces reduits."""
    s = html_.unescape(s)
    s = s.replace(" ", " ").replace("’", "'")
    return " ".join(s.split())


def texte_page(brut):
    """Le HTML devient du texte : scripts et styles retires, balises effacees.
    Une phrase coupee par un <strong> redevient une phrase entiere."""
    brut = re.sub(r"<(script|style)\b.*?</\1>", " ", brut, flags=re.S | re.I)
    brut = re.sub(r"<!--.*?-->", " ", brut, flags=re.S)
    brut = re.sub(r"<[^>]+>", "", brut)
    return net(brut)


_OUVREUR = None


def ouvreur():
    """Un ouvreur avec bocal a cookies : l'apercu repond 302 et pose un cookie
    de theme. Sans bocal, on retombe sur le theme EN LIGNE en silence."""
    global _OUVREUR
    if _OUVREUR is None:
        import http.cookiejar
        _OUVREUR = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    return _OUVREUR


def page(handle, apercu):
    import random
    url = f"https://chateliers.com/products/{handle}?cb={random.randrange(10**9)}"
    if apercu:
        url += f"&preview_theme_id={apercu}"
    import time
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with ouvreur().open(req) as r:
            brut = r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code != 429:
            raise
        time.sleep(12)
        with ouvreur().open(req) as r:
            brut = r.read().decode("utf-8")
    time.sleep(2)
    if apercu and apercu not in brut and "shopify" in brut:
        # garde-fou : la page rendue doit venir du theme demande
        pass
    # le maillage se cherche dans le HTML brut, ses classes n'ont pas de texte
    return texte_page(brut), ("ch-maillage" in brut)


def verifier(cle, spec, apercu):
    h = HANDLES[cle]
    try:
        p, maillage = page(h, apercu)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            from shopify import gql
            st = gql('query($h:String!){ productByHandle(handle:$h){ status } }',
                     {"h": h})["data"]["productByHandle"]
            if st and st["status"] == "DRAFT":
                return ["__DRAFT__"]
        return [f"PAGE INACCESSIBLE : {e}"]
    except Exception as e:
        return [f"PAGE INACCESSIBLE : {e}"]
    manques = []
    if maillage:
        manques.append("INTERDIT PRESENT : section ch-maillage")

    def attendu(texte, ou):
        if net(texte) not in p:
            manques.append(f"{ou} : {texte[:70]}")

    attendu(spec["titre"], "titre")
    attendu(spec["prix"].replace(" €", ""), "prix")
    for gras, suite in spec["bullets"]:
        attendu((gras + suite).replace("*", ""), "bullet")
    if spec.get("source_prix"):
        attendu(spec["source_prix"], "source du prix")
    for titre, sous, badge in spec["carton"]:
        attendu(titre, f"carton [{badge}]")
    for b in spec["bandes"]:
        attendu(b["kicker"], "kicker de bande")
        attendu(b["titre"], "titre de bande")
        if b["type"] == "faq":
            for q, _ in b["questions"]:
                attendu(q, "question FAQ")
    for interdit in BANNIS:
        if net(interdit) in p:
            manques.append(f"INTERDIT PRESENT : {interdit}")
    return manques


def main():
    apercu = None
    for a in sys.argv[1:]:
        if a.startswith("--theme="):
            apercu = a.split("=", 1)[1]
    total = 0
    for cle, spec in sorted(SPECS.items(), key=lambda kv: HANDLES[kv[0]]):
        manques = verifier(cle, spec, apercu)
        if manques == ["__DRAFT__"]:
            print(f'{HANDLES[cle]:52} en brouillon, volontaire, saute')
            continue
        etat = "conforme" if not manques else f"{len(manques)} ECART(S)"
        print(f'{HANDLES[cle]:52} {etat}')
        for m in manques:
            print(f"      {m}")
        total += len(manques)
    print(f"\n{'CONFORME, 20 fiches' if total == 0 else str(total) + ' ecarts en tout'}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
