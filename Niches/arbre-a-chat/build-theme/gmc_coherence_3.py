#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rapport GMC transmis par Raji le 14/09 au soir : trois residus dans le THEME que
gmc_coherence.py n'avait pas attrapes. Corriges sur le theme GMC seul.
  ch-accueil  : « la vis tient dans le bois, pas dans l'aggloméré » (x2) et le paragraphe
                « Le poteau vissé dans l'aggloméré ... la vis tient dans le bois » (x2) :
                l'arbre 184 est en panneau de particules, donc en aggloméré.
  ch-histoire : « le délai réel est écrit sur la fiche » (x2) : aucune fiche ne l'ecrit,
                il est publie sur la page Livraison.
  ch-fiche    : « Ce qui entre à l'atelier » (x2) : Notre histoire dit « je n'ai pas d'atelier ».
Memes garde-fous que gmc_minimal.py (lecture sur le theme cible, comptes affirmes,
plafond de lignes, sauvegarde, relecture).
Usage :
    python3 gmc_coherence_3.py --theme <id>            # dry-run
    python3 gmc_coherence_3.py --theme <id> --ecrire   # pousse, sauvegarde, relit
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from gmc_minimal import remplacer, theme_cible, lire, SAUVEGARDE, POUSSER  # noqa: E402

FICHIERS = ["sections/ch-accueil.liquid", "sections/ch-histoire.liquid", "sections/ch-fiche.liquid"]
INTERDITS = {
    "sections/ch-accueil.liquid": ["dans l'aggloméré", "la vis tient dans le bois"],
    "sections/ch-histoire.liquid": ["délai réel est écrit"],
    "sections/ch-fiche.liquid": ["entre à l'atelier"],
}
PARAGRAPHE = ("Le poteau vissé dans l'aggloméré prend du jeu, et rien ne le rattrape. Nos arbres sont construits "
              "comme des meubles : la vis tient dans le bois, les pièces d'usure se remplacent, et chaque dimension "
              "est publiée au centimètre.")
PARAGRAPHE_APRES = ("Un poteau qui prend du jeu, et rien ne le rattrape. Nos arbres sont construits comme des "
                    "meubles : la matière et la fixation sont dites en clair sur chaque fiche, les pièces d'usure "
                    "se remplacent, et chaque dimension est publiée au centimètre.")


def _accueil(t):
    t = remplacer(t, PARAGRAPHE, PARAGRAPHE_APRES, 2)
    return remplacer(t, "<span>La vis tient dans le bois, pas dans l'aggloméré</span>",
                     "<span>La matière et la fixation, dites en clair</span>", 2)


def _histoire(t):
    return remplacer(t, "et le délai réel est écrit sur la fiche avant que vous payiez.",
                     "et le délai, préparation puis acheminement, est publié sur la page Livraison avant que vous payiez.", 2)


def _fiche(t):
    return remplacer(t, "Ce qui entre à l'atelier : nouveaux formats", "Ce qui entre au catalogue : nouveaux formats", 2)


TRANSFORMATIONS = {"sections/ch-accueil.liquid": _accueil, "sections/ch-histoire.liquid": _histoire,
                   "sections/ch-fiche.liquid": _fiche}


def transformer(f, texte):
    apres = TRANSFORMATIONS[f](texte)
    if texte.count("\n") != apres.count("\n"):
        raise ValueError(f"{f} : le nombre de lignes a change, substitution de texte seulement attendue")
    restes = [m for m in INTERDITS[f] if m in apres]
    if restes:
        raise ValueError(f"{f} : encore present : {restes}")
    return apres


def main(argv):
    if "--theme" not in argv:
        print(__doc__)
        return 2
    tgid = theme_cible(argv[argv.index("--theme") + 1])
    ecrire = "--ecrire" in argv
    originaux = lire(tgid, FICHIERS)
    nouveaux = {f: transformer(f, originaux[f]) for f in FICHIERS}
    for f in FICHIERS:
        print(f"  {f:34} {len(originaux[f]):>7} -> {len(nouveaux[f]):>7} octets")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0
    for f in FICHIERS:
        (SAUVEGARDE / ("coherence3__" + f.replace("/", "__"))).write_text(originaux[f], encoding="utf-8")
    d = gql(POUSSER, {"id": tgid, "files": [{"filename": f, "body": {"type": "TEXT", "value": nouveaux[f]}} for f in FICHIERS]})["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    relus = lire(tgid, FICHIERS)
    ecarts = [f for f in FICHIERS if relus[f] != nouveaux[f]]
    if ecarts:
        print("ARRET : relecture distante differente :", ecarts)
        return 1
    print("relecture distante : 3/3 fichiers identiques au contenu pousse, sauvegarde coherence3__*")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
