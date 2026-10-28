#!/usr/bin/env python3
"""Tests de regle.py : la règle de Raji, sur le détail d'une annonce et sur une ligne de la base publique.

Lancer : python3 _Scripts/chasse_niche/test_regle.py
"""

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import regle as r  # noqa: E402

FAILED = []
J = date(2026, 10, 27)


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def ligne(region="FR", debut="2026-05-01", fin="2026-10-26", shop=("20000", "25000")):
    return {
        "advertiser_id": "AR1", "creative_id": "CR1",
        "creative_page_url": "https://adstransparency.google.com/advertiser/AR1/creative/CR1",
        "ad_format_type": "IMAGE", "advertiser_disclosed_name": "Boutique Test",
        "advertiser_location": "FR", "advertiser_verification_status": "VERIFIED",
        "region_stats": [{
            "region_code": region, "first_shown": debut, "last_shown": fin,
            "surface_serving_stats": {"surface_serving_stats": [
                {"surface": "SEARCH", "times_shown_lower_bound": "0", "times_shown_upper_bound": "1000"},
                {"surface": "SHOPPING", "times_shown_lower_bound": shop[0], "times_shown_upper_bound": shop[1]},
            ]},
        }],
    }


LIGNE_OK = ligne()
LIGNE_1000 = ligne(shop=("0", "1000"))
LIGNE_DE = ligne(region="DE")
LIGNE_JEUNE = ligne(debut="2026-09-01")


def test_annonce_valide():
    print("annonce_valide")
    check("90 j pile, fin d'hier, affichages -> valide", r.annonce_valide("2026-07-29", "2026-10-26", 200000, 225000, J))
    check("89 j -> non", not r.annonce_valide("2026-07-30", "2026-10-26", 1, 2, J))
    check("fin il y a 8 j -> non", not r.annonce_valide("2026-01-01", "2026-10-19", 1, 2, J))
    check("aucun affichage -> non (le-coussin.fr)", not r.annonce_valide("2026-07-29", "2026-10-26", None, None, J))
    check("plancher 2023-03-01 -> valide", r.annonce_valide("2023-03-01", "2026-10-27", 25000, 30000, J))
    check("20 000 pile -> valide (règle de Raji, minimum 20 000)", r.annonce_valide("2026-01-01", "2026-10-26", 20000, 25000, J))
    check("19 999 au minimum -> non", not r.annonce_valide("2026-01-01", "2026-10-26", 19999, 20000, J))
    check("« 15 000 à 20 000 » -> non : 20 000 n'est pas garanti", not r.annonce_valide("2026-01-01", "2026-10-26", 15000, 20000, J))
    check("« jusqu'à 1 000 » -> non", not r.annonce_valide("2026-01-01", "2026-10-26", None, 1000, J))
    check("« plus de 10 000 000 » -> valide", r.annonce_valide("2026-01-01", "2026-10-26", 10000000, None, J))
    check("début absent -> non", not r.annonce_valide(None, "2026-10-26", 1, 2, J))
    check("fin absente -> non", not r.annonce_valide("2026-01-01", None, 1, 2, J))


def test_ligne_base():
    print("ligne_base")
    ok = r.ligne_base(LIGNE_OK, J)
    check("ligne FR Shopping >= 20 000 gardée", ok is not None and ok["aff_max"] == 25000, ok)
    check("forme rendue", ok == {"annonceur": "AR1", "nom": "Boutique Test", "localisation": "FR",
                                 "lien": "https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR",
                                 "debut": "2026-05-01", "fin": "2026-10-26", "aff_min": 20000, "aff_max": 25000}, ok)
    check("Shopping 0-1000 rejetée", r.ligne_base(LIGNE_1000, J) is None)
    texte = dict(LIGNE_OK, ad_format_type="TEXT")
    check("annonce texte qui a débordé sur Shopping rejetée (cas my-housse.fr)", r.ligne_base(texte, J) is None)
    check("Shopping 15 000-20 000 rejetée", r.ligne_base(ligne(shop=("15000", "20000")), J) is None)
    haute = r.ligne_base(ligne(shop=("10000000", "")), J)
    check("tranche haute « plus de 10 000 000 » gardée", haute is not None and haute["aff_min"] == 10000000 and haute["aff_max"] is None, haute)
    check("sans FR rejetée", r.ligne_base(LIGNE_DE, J) is None)
    check("trop récente rejetée", r.ligne_base(LIGNE_JEUNE, J) is None)
    check("sans surface Shopping rejetée", r.ligne_base({**LIGNE_OK, "region_stats": [{"region_code": "FR", "first_shown": "2026-05-01", "last_shown": "2026-10-26"}]}, J) is None)


def main():
    test_annonce_valide()
    test_ligne_base()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
