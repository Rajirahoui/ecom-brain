#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Attend que Raji publie le theme GMC minimal, puis fait ce qui doit suivre la
bascule a la seconde : couper les quatre remises automatiques (avant, le theme
en ligne annoncait des economies ; apres, plus rien ne les annonce) et relever
les fichiers qui different entre l'ancien theme et le nouveau au dela des cinq
attendus (un push tiers arrive entre la copie et la bascule).
Usage :
    python3 veilleur_bascule.py <id GMC> <id ancien> [--intervalle 30] [--duree 43200]
Codes : 0 bascule traitee, 2 bascule traitee avec ecarts, 3 duree expiree,
        4 theme MAIN inattendu, 1 remises non coupees.
"""
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from empreintes_theme import empreintes, diff  # noqa: E402
from gmc_minimal import FICHIERS as FICHIERS_MINIMAL  # noqa: E402
from gmc_coherence import FICHIERS as FICHIERS_COHERENCE  # noqa: E402

# Les fichiers que le theme GMC a le droit de differer de l'ancien : les 5 du retrait
# des formules, les 3 de l'audit de coherence (ch-aide, ch-histoire, ch-accueil) et le
# template de la page contact (bouton « Submit » devenu « Envoyer », passe GMC du soir).
FICHIERS = sorted(set(FICHIERS_MINIMAL) | set(FICHIERS_COHERENCE) | {"templates/page.contact.json"})
from remises_gmc import basculer  # noqa: E402

JOURNAL = Path(__file__).parent / "veilleur_bascule.log"


def log(msg):
    ligne = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  {msg}"
    print(ligne, flush=True)
    with JOURNAL.open("a", encoding="utf-8") as f:
        f.write(ligne + "\n")


def verdict(main_id, gmc, ancien):
    if main_id == gmc:
        return "bascule"
    if main_id == ancien:
        return "attente"
    return "inattendu"


def ecarts_inattendus(modifies, seulement_a, seulement_b, attendus):
    return ([f"modifie : {m}" for m in modifies if m not in attendus]
            + [f"seulement ancien : {m}" for m in seulement_a]
            + [f"seulement GMC : {m}" for m in seulement_b])


def theme_main():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    return n["id"].rsplit("/", 1)[-1], n["name"]


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    gmc, ancien = argv[0], argv[1]
    intervalle = int(argv[argv.index("--intervalle") + 1]) if "--intervalle" in argv else 30
    duree = int(argv[argv.index("--duree") + 1]) if "--duree" in argv else 43200
    debut = time.time()
    log(f"veilleur lance : GMC {gmc}, ancien {ancien}, toutes les {intervalle} s, {duree} s au plus")
    while time.time() - debut < duree:
        try:
            main_id, nom = theme_main()
        except Exception as e:  # noqa: BLE001  reseau ou jeton : on note et on reessaie
            log(f"lecture MAIN impossible : {e!r}")
            time.sleep(intervalle)
            continue
        v = verdict(main_id, gmc, ancien)
        if v == "inattendu":
            log(f"MAIN inattendu : {nom} ({main_id}). Arret, rien fait.")
            return 4
        if v == "bascule":
            log(f"BASCULE VUE : {nom} ({main_id}) est en ligne")
            code = basculer("desactiver")
            log(f"remises : {'4/4 INACTIVE' if code == 0 else 'ECHEC, code ' + str(code)}")
            if code != 0:
                return 1
            m, sa, sb = diff(empreintes(ancien), empreintes(gmc))
            ecarts = ecarts_inattendus(m, sa, sb, FICHIERS)
            log(f"diff ancien/GMC : {len(m)} modifies, attendus {len(FICHIERS)}")
            for e in ecarts:
                log(f"ECART : {e}")
            log("termine" if not ecarts else "termine avec ecarts a rejouer")
            return 0 if not ecarts else 2
        time.sleep(intervalle)
    log("duree expiree sans bascule, rien fait")
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
