"""Passe de rattrapage : range la file de contrôle par promesse, puis la coupe en parties.

  python3 file_par_parties.py ranger <taille>   # après le tri : garde les <taille> premiers dans a_controler, met le reste de côté
  python3 file_par_parties.py suivante <taille> # partie livrée : charge les <taille> suivants
  python3 file_par_parties.py fusionner <taille> # après un tri ajouté : range a_controler et la file de côté ensemble, puis recoupe

Promesse : boutique avec une vraie liste de produits d'abord (Shopify puis autres), puis gros catalogues, puis sites sans plan.
À lancer seulement quand aucune collecte ne tourne.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

V = Path("/Users/redle/Desktop/Ecom Brain")
sys.path.insert(0, str(V / "_Scripts/chasse_niche"))
import registre  # noqa: E402

CHEMIN = V / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json"
RESTE = V / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-29 — Chasse sites de niche FR (passe de rattrapage)/_donnees/file-controle-restante.json"


def rang(plan: dict | None) -> int:
    plan = plan or {}
    nb = plan.get("nb") or 0
    if 2 <= nb <= 1000:
        return 0 if plan.get("shopify") else 1
    if nb:
        return 2
    return 3 if plan.get("titre") else 4


def main(commande: str, taille: int) -> None:
    if subprocess.run(["pgrep", "-f", "passe.py collecte"], capture_output=True).returncode == 0:
        sys.exit("une collecte tourne : rien n'est modifié")
    reg = registre.charger(CHEMIN)
    if commande in ("ranger", "fusionner"):
        attente = [d for d in reg["a_controler"] if d not in reg.get("tri", {})]
        if attente:
            sys.exit(f"{len(attente)} domaines attendent encore le tri")
        plans = reg.get("plans", {})
        file = list(reg["a_controler"])
        if commande == "fusionner":  # ajoute à la file en cours celle mise de côté, puis range le tout
            file += [d for d in json.loads(RESTE.read_text(encoding="utf-8")) if d not in set(file)]
        file = sorted(file, key=lambda d: (rang(plans.get(d)), d))
    else:
        file = json.loads(RESTE.read_text(encoding="utf-8"))
        if reg["a_controler"]:
            sys.exit(f"la partie en cours n'est pas finie : {len(reg['a_controler'])} domaines encore à contrôler")
    reg["a_controler"], reste = file[:taille], file[taille:]
    RESTE.write_text(json.dumps(reste, ensure_ascii=False, indent=0), encoding="utf-8")
    registre.sauver(reg, CHEMIN)
    print(f"partie chargée : {len(reg['a_controler'])} domaines ; restent de côté : {len(reste)}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
