#!/usr/bin/env python3
"""Tests de catalogue.py : résumé d'un catalogue Shopify et classement des erreurs.

Lancer : python3 _Scripts/chasse_niche/test_catalogue.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import catalogue as cat  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_resume():
    print("resume")
    res = cat.resume([{"title": "Miroir arche doré", "product_type": "Miroir"}, {"title": "Miroir rond", "product_type": "Miroir"},
                      {"title": "Crochet", "product_type": ""}])
    check("compte", res["nb"] == 3)
    check("type le plus fréquent d'abord", res["types"][0] == ["Miroir", 2], res["types"])
    check("type vide -> ?", ["?", 1] in res["types"])
    check("titres", res["titres"] == ["Miroir arche doré", "Miroir rond", "Crochet"])
    check("titre coupé à 60", len(cat.resume([{"title": "x" * 80}])["titres"][0]) == 60)
    check("catalogue vide", cat.resume([]) == {"nb": 0, "types": [], "titres": []})


def test_erreurs():
    print("classe_erreur")
    check("429 -> frein", cat.classe_erreur(429) == "frein")
    check("404 -> pas-shopify", cat.classe_erreur(404) == "pas-shopify")
    check("403 -> pas-shopify", cat.classe_erreur(403) == "pas-shopify")
    check("réseau -> autre", cat.classe_erreur(None) == "autre")
    check("Frein est une exception", issubclass(cat.Frein, Exception))


def main():
    test_resume()
    test_erreurs()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
