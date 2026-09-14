#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit de coherence du 14/09 au soir (audit_coherence.py sur l'apercu GMC) : ce que
le THEME dit encore de faux ou de contradictoire, corrige sur le theme GMC seul.
Decisions de Raji du 14/09 au soir :
  ch-fiche-produit : 4 x « des qu'il est constate sur une commande reelle » retires
                     (le delai est publie depuis midi) ; 2 x « En stock » -> « Disponible »
                     (tout est prepare a la commande).
  ch-fiche (Massif): 5 x « constate » ; 2 x « En stock » ; 2 x « Expedition depuis la
                     France » -> « preparee a la commande » (entrepot jamais documente) ;
                     le bloc comparatif « Ou Chateliers gagne » retire, desktop et mobile
                     (chiffres concurrents sans source).
  ch-aide          : 2 x « constate ».
  ch-histoire      : « Les remises sont automatiques » -> « Aucun code, aucune remise
                     cachee », et sa phrase (plus aucune remise apres la bascule), x2.
  ch-accueil       : 4 x « Du bois veritable » -> « La matiere dite en clair »
                     (l'arbre 184 est en panneau de particules, et le dit).
Memes garde-fous que gmc_minimal.py : lecture sur le theme cible, comptes affirmes,
bornes par equilibrage de balises, plafond de lignes, refus d'un theme MAIN ou mal
nomme, sauvegarde, relecture distante.
Usage :
    python3 gmc_coherence.py --theme <id>            # dry-run
    python3 gmc_coherence.py --theme <id> --ecrire   # pousse, sauvegarde, relit
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from gmc_minimal import (remplacer, retirer_elements, theme_cible, lire,  # noqa: E402
                         SAUVEGARDE, POUSSER)

FICHIERS = [
    "sections/ch-fiche-produit.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-aide.liquid",
    "sections/ch-histoire.liquid",
    "sections/ch-accueil.liquid",
]
PLAFOND_LIGNES = {
    "sections/ch-fiche-produit.liquid": 0,
    "sections/ch-fiche.liquid": 260,
    "sections/ch-aide.liquid": 0,
    "sections/ch-histoire.liquid": 0,
    "sections/ch-accueil.liquid": 0,
}
INTERDITS = {
    "sections/ch-fiche-produit.liquid": ["constaté sur une commande réelle", "En stock"],
    "sections/ch-fiche.liquid": ["constaté sur une commande réelle", "En stock", "depuis la France",
                                 "LE COMPARATIF", "Où Chateliers gagne"],
    "sections/ch-aide.liquid": ["constaté sur une commande réelle"],
    "sections/ch-histoire.liquid": ["Les remises sont automatiques", "la remise s'applique"],
    "sections/ch-accueil.liquid": ["Du bois véritable"],
}

CLAUSE = " dès qu'il est constaté sur une commande réelle"
HISTOIRE_TITRE = "Les remises sont automatiques"
HISTOIRE_TITRE_APRES = "Aucun code, aucune remise cachée"
HISTOIRE_TEXTE = ("Aucun code à chercher, aucune condition cachée : la remise s'applique au panier, "
                  "la même pour tout le monde, et le prix payé est celui qui s'affiche.")
HISTOIRE_TEXTE_APRES = ("Le prix affiché est le prix payé, le même pour tout le monde. "
                        "Aucun code à chercher, aucune condition.")
COMPARATIF_DESK = '<div style="background: #EDE4D3; padding: 112px 120px;">'
COMPARATIF_MOB = '<div style="background: #EDE4D3; padding: 72px 20px;">'


def _fiche_produit(t):
    t = remplacer(t, CLAUSE, "", 4)
    return remplacer(t, "En stock, livraison offerte", "Disponible, livraison offerte", 2)


def _massif(t):
    t = remplacer(t, CLAUSE, "", 5)
    t = remplacer(t, "En stock{% else %}Bientôt de retour{% endif %}, livraison offerte",
                  "Disponible{% else %}Bientôt de retour{% endif %}, livraison offerte", 2)
    t = remplacer(t, 'text-align: right;">depuis la France</span>',
                  'text-align: right;">préparée à la commande</span>', 2)
    t = retirer_elements(t, COMPARATIF_DESK, "div", 1, contenant="LE COMPARATIF")
    return retirer_elements(t, COMPARATIF_MOB, "div", 1, contenant="LE COMPARATIF")


def _aide(t):
    return remplacer(t, CLAUSE, "", 2)


def _histoire(t):
    t = remplacer(t, HISTOIRE_TITRE, HISTOIRE_TITRE_APRES, 2)
    return remplacer(t, HISTOIRE_TEXTE, HISTOIRE_TEXTE_APRES, 2)


def _accueil(t):
    t = remplacer(t, "Du bois véritable, des vis qui tiennent", "La matière dite en clair, des vis qui tiennent", 2)
    return remplacer(t, ">Du bois véritable</span>", ">La matière dite en clair</span>", 2)


TRANSFORMATIONS = {
    "sections/ch-fiche-produit.liquid": _fiche_produit,
    "sections/ch-fiche.liquid": _massif,
    "sections/ch-aide.liquid": _aide,
    "sections/ch-histoire.liquid": _histoire,
    "sections/ch-accueil.liquid": _accueil,
}


def transformer(filename, texte):
    apres = TRANSFORMATIONS[filename](texte)
    perdues = texte.count("\n") - apres.count("\n")
    if perdues > PLAFOND_LIGNES[filename]:
        raise ValueError(f"{filename} : {perdues} lignes perdues, plafond {PLAFOND_LIGNES[filename]}")
    restes = [m for m in INTERDITS[filename] if m in apres]
    if restes:
        raise ValueError(f"{filename} : encore present apres transformation : {restes}")
    return apres


def main(argv):
    if "--theme" not in argv:
        print(__doc__)
        return 2
    tgid = theme_cible(argv[argv.index("--theme") + 1])
    ecrire = "--ecrire" in argv
    originaux = lire(tgid, FICHIERS)
    nouveaux = {}
    for f in FICHIERS:
        nouveaux[f] = transformer(f, originaux[f])
        print(f"  {f:36} {len(originaux[f]):>7} -> {len(nouveaux[f]):>7} octets, "
              f"{originaux[f].count(chr(10)) - nouveaux[f].count(chr(10))} lignes perdues")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.mkdir(exist_ok=True)
    for f in FICHIERS:
        (SAUVEGARDE / ("coherence__" + f.replace("/", "__"))).write_text(originaux[f], encoding="utf-8")
    print(f"\noriginaux sauvegardes dans {SAUVEGARDE.name}/coherence__*")
    files = [{"filename": f, "body": {"type": "TEXT", "value": nouveaux[f]}} for f in FICHIERS]
    d = gql(POUSSER, {"id": tgid, "files": files})["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    confirmes = {x["filename"] for x in d["upsertedThemeFiles"]}
    manques = [f for f in FICHIERS if f not in confirmes]
    if manques:
        print("ARRET : accepte sans confirmation pour", manques)
        return 1
    relus = lire(tgid, FICHIERS)
    ecarts = [f for f in FICHIERS if relus[f] != nouveaux[f]]
    if ecarts:
        print("ARRET : relecture distante differente du contenu pousse :", ecarts)
        return 1
    print("relecture distante : 5/5 fichiers identiques au contenu pousse")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
