#!/usr/bin/env python3
"""Tests de note.py : la note de passe rendue à Raji.

Lancer : python3 _Scripts/chasse_niche/test_note.py
"""

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import note as n  # noqa: E402

FAILED = []
J = date(2026, 10, 27)
SITE_BEAUMIROIR = {"domaine": "beaumiroir.fr", "niche": "miroirs", "vendeur": "WENCHENG ECOMMERCE EMPIRE LTD", "debut": "2026-07-23",
                   "aff_min": 200000, "aff_max": 225000, "lien": "https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR", "deja_vu": True}
SITE_ITALPOUF = {"domaine": "italpouf.fr", "niche": "poufs", "vendeur": "Personeo", "debut": "2023-03-01",
                 "aff_min": 6000000, "aff_max": 7000000, "lien": "L2", "deja_vu": True}
SITE_MIROIRSDESIGN = {"domaine": "miroirsdesign.fr", "niche": "miroirs", "vendeur": "BENOIT MICRO ENTREPRISE", "debut": "2026-06-27",
                      "aff_min": None, "aff_max": 1000, "lien": "L3", "deja_vu": False}
SITE_GROS = {"domaine": "gros.fr", "niche": "tapis", "vendeur": "X", "debut": "2024-01-01", "aff_min": 10000000, "aff_max": None, "lien": "L4", "deja_vu": False}


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_rendre_note():
    print("rendre_note")
    md = n.rendre_note([SITE_GROS, SITE_ITALPOUF, SITE_BEAUMIROIR, SITE_MIROIRSDESIGN], 1, J).replace(" ", " ")
    check("titre", "# Chasse aux sites de niche FR, passe 1 (27-10-2026)" in md)
    check("en-tête YAML", md.startswith("---\ntype: recherche\ndate: 2026-10-27\n"))
    check("hub seul lien", md.count("[[") == 1 and "[[00_Cerveau NICHE]]" in md)
    check("plancher", "au moins 03-2023" in md)
    check("date normale", "23-07-2026" in md)
    check("fourchette", "200 000 à 225 000" in md)
    check("minimum absent", "jusqu'à 1 000" in md)
    check("maximum absent", "plus de 10 000 000" in md)
    check("déjà vu", "| oui |" in md)
    check("lien de l'annonce", "[annonce](https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR)" in md)
    check("tri par niche puis site", md.index("[beaumiroir.fr]") < md.index("[miroirsdesign.fr]") < md.index("[italpouf.fr]") < md.index("[gros.fr]"))
    check("nombre de sites", "4 sites" in md)
    check("règle : annonce produit", "une même annonce produit Shopping" in md)
    check("règle : 20 000 affichages", "au moins 20 000 affichages en France" in md)


def test_nom_fichier():
    print("nom_fichier")
    check("nom de fichier", n.nom_fichier(1, J) == "2026-10-27 — Chasse sites de niche FR (passe 1).md", n.nom_fichier(1, J))
    check("nom de la page de liens", n.nom_page(1, J) == "2026-10-27 — Chasse sites de niche FR (passe 1) — liens à vérifier.html", n.nom_page(1, J))


def test_rendre_page():
    # Raji, 2026-10-28 : « une colonne avec les liens des sites et du Google Transparency, c'est plus rapide pour vérifier ».
    print("rendre_page")
    louche = dict(SITE_MIROIRSDESIGN, niche="miroirs <ronds> & co")
    page = n.rendre_page([SITE_GROS, SITE_ITALPOUF, SITE_BEAUMIROIR, louche], 1, J)
    check("page HTML complète", page.startswith("<!DOCTYPE html>") and page.rstrip().endswith("</html>"))
    check("titre avec la passe et le nombre de sites", "Passe 1 : 4 sites, liens à vérifier" in page)
    check("une ligne par site", page.count("<tr><td>") == 4, page.count("<tr><td>"))
    check("lien du site", '<a href="https://beaumiroir.fr" target="_blank" rel="noopener">beaumiroir.fr</a>' in page)
    check("lien de l'annonce", '<a href="https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR" target="_blank" rel="noopener">voir la pub</a>' in page)
    check("même ordre que la note", page.index(">beaumiroir.fr<") < page.index(">miroirsdesign.fr<") < page.index(">italpouf.fr<") < page.index(">gros.fr<"))
    check("texte échappé", "miroirs &lt;ronds&gt; &amp; co" in page and "<ronds>" not in page)


def main():
    test_rendre_note()
    test_nom_fichier()
    test_rendre_page()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
