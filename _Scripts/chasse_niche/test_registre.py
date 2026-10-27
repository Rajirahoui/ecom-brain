#!/usr/bin/env python3
"""Tests de registre.py : ce que la chasse a déjà vu, vérifié, rendu, et ce que Raji en a dit.

Lancer : python3 _Scripts/chasse_niche/test_registre.py
"""

import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import registre as rg  # noqa: E402

FAILED = []
J = date(2026, 10, 27)
PREUVE = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "aff_min": 200000, "aff_max": 225000, "annonceur": "AR1"}


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_cycle_de_vie():
    print("cycle de vie d'un domaine")
    dossier = Path(tempfile.mkdtemp())
    reg0 = rg.charger(dossier / "absent.json")
    check("registre absent -> vide", reg0 == {"domaines": {}, "annonceurs": {}, "mots": {}, "fichiers_base": [], "niches_exclues": [], "derniere_passe": 0}, reg0)
    reg = rg.charger(dossier / "absent.json")
    check("domaine inconnu -> à vérifier", rg.a_verifier(reg, "a.fr", J))
    rg.noter_verification(reg, "a.fr", True, PREUVE, J)
    check("vérifié aujourd'hui -> pas à revérifier", not rg.a_verifier(reg, "a.fr", J))
    check("vérifié il y a 29 j -> pas à revérifier", not rg.a_verifier(reg, "a.fr", J + timedelta(days=29)))
    check("vérifié il y a 31 j -> à revérifier", rg.a_verifier(reg, "a.fr", J + timedelta(days=31)))
    check("pas encore rendu", not rg.deja_rendu(reg, "a.fr"))
    rg.noter_rendu(reg, ["a.fr"], 1, J)
    check("rendu en passe 1", rg.deja_rendu(reg, "a.fr") and reg["domaines"]["a.fr"]["passe"] == 1)
    rg.noter_verification(reg, "a.fr", True, PREUVE, J + timedelta(days=40))
    check("revérifier ne fait pas oublier le rendu", rg.deja_rendu(reg, "a.fr"))
    reg["domaines"]["a.fr"]["decision"] = {"garde": False, "raison": "marque", "passe": 1}
    rg.noter_verification(reg, "a.fr", True, PREUVE, J + timedelta(days=41))
    check("revérifier ne fait pas oublier la décision", reg["domaines"]["a.fr"].get("decision") == {"garde": False, "raison": "marque", "passe": 1})
    rg.noter_reponse(reg, "a.fr", "non, trop lourd")
    check("réponse de Raji notée", reg["domaines"]["a.fr"]["reponse"] == "non, trop lourd")
    rg.exclure_niche(reg, "Miroirs")
    check("niche exclue, casse ignorée", rg.niche_exclue(reg, "miroirs") and not rg.niche_exclue(reg, "poufs"))
    p = dossier / "reg.json"
    rg.sauver(reg, p)
    check("sauver puis charger rend le même registre", rg.charger(p) == reg)
    check("chemin du vault", str(rg.CHEMIN).endswith("04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json"))


def test_importer_essai():
    print("importer_essai")
    essai = {"beaumiroir.fr": {"annonces": [{"lien": "L", "debutFR": "2026-07-23", "finFR": "2026-10-27", "affMin": "200000", "affMax": "225000", "annonceur": "WENCHENG"}]},
             "le-coussin.fr": {"annonces": [{"lien": "L", "debutFR": "2026-07-29", "finFR": "2026-10-26", "affMin": None, "affMax": None, "annonceur": "DLG"}]},
             "mirovana.com": {"annonces": [{"lien": "L", "debutFR": "2026-10-08", "finFR": "2026-10-26", "affMin": None, "affMax": None, "annonceur": "AR"}]},
             "vide.fr": {"actives7j": 0, "annonces": []}}
    reg = rg.charger(Path(tempfile.mkdtemp()) / "x.json")
    n = rg.importer_essai(reg, essai, ["beaumiroir.fr"], J)
    check("règle réappliquée : 1 validé sur 4", n == 1, n)
    check("le-coussin.fr non validé", reg["domaines"]["le-coussin.fr"]["valide"] is False)
    check("vide.fr non validé, sans preuve", reg["domaines"]["vide.fr"]["valide"] is False and reg["domaines"]["vide.fr"]["preuve"] is None)
    check("déjà vu -> rendu en passe 0", reg["domaines"]["beaumiroir.fr"]["passe"] == 0 and rg.deja_rendu(reg, "beaumiroir.fr"))
    check("affichages convertis en entiers", reg["domaines"]["beaumiroir.fr"]["preuve"]["aff_max"] == 225000)


def main():
    test_cycle_de_vie()
    test_importer_essai()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
