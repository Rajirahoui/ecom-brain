#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse EN LIGNE le revert de largeur du 14/09 01h16, qui n'y etait jamais arrive.

CAUSE RACINE, etablie le 14/09 au soir.
Le revert « le site revient a 1280, seul le haut de fiche reste large » a ete
applique aux fichiers LOCAUX, commite, et verifie par `verif_largeur.py`. Mais
ce harnais ne parle jamais a Shopify : il lit `build-theme/sections/*.liquid` sur
le disque. Il annoncait donc « 0 echec » sur un etat que personne ne servait.
Le theme en ligne est reste a 1680 px partout depuis l'essai de la veille.

Preuve que la passe GMC du 14/09 n'y est pour rien : `backup-theme-2026-09-14`,
le cliché pris par le tout premier push de la journee AVANT toute modification,
porte deja 1680px et zero 1280px.

CE QUE FAIT CE SCRIPT, et pourquoi il ne repousse pas simplement les fichiers locaux.
Les corrections de conformite du 14/09 ont ete ecrites sur le theme EN LIGNE, pas
en local. Repousser les fichiers locaux ramenerait « Expedie de France », « bois
massif », les references fournisseur et les promesses intenables. On part donc du
contenu en ligne et on n'y touche QUE la largeur.

LA REGLE, telle que `verif_largeur.py` l'encode :
  - tout revient a 1280 px ;
  - sauf DEUX conteneurs par gabarit de fiche, qui restent a 1680 : le fil
    d'Ariane et le bloc image et texte partage 57/43.
  `ch-fiche-produit.liquid` est deja juste en ligne (2 sur 2). `ch-fiche.liquid`
  en porte trois : le troisieme, le bloc en colonne, redescend a 1280.

Usage :
    python3 pousser_largeur_1280.py            # dry-run
    python3 pousser_largeur_1280.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-largeur-2026-09-14"

# Fichiers ou AUCUN conteneur ne reste large : 1680 -> 1280 partout.
TOUT_A_1280 = [
    "assets/chatelier.css",
    "sections/ch-accueil.liquid",
    "sections/ch-aide.liquid",
    "sections/ch-collection-generique.liquid",
    "sections/ch-collection.liquid",
    "sections/ch-footer.liquid",
    "sections/ch-header.liquid",
    "sections/ch-legal.liquid",
    "sections/ch-panier.liquid",
    "snippets/ch-mega-panneau.liquid",
]

# Le seul conteneur en trop du gabarit historique, repere par sa declaration
# complete pour ne pas toucher aux deux qui doivent rester larges.
CAS_PARTICULIER = ("sections/ch-fiche.liquid", [
    ('<div style="max-width: 1680px; margin: 0 auto; display: flex; flex-direction: column; gap: 34px;"',
     '<div style="max-width: 1280px; margin: 0 auto; display: flex; flex-direction: column; gap: 34px;"'),
])

# Deja conforme en ligne : 2 conteneurs larges, les bons. On le lit pour le prouver.
A_VERIFIER = {"sections/ch-fiche-produit.liquid": 2, "sections/ch-fiche.liquid": 2}

LIRE = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
POUSSER = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    noms = TOUT_A_1280 + [CAS_PARTICULIER[0], "sections/ch-fiche-produit.liquid"]
    live = {n["filename"]: n["body"]["content"]
            for n in gql(LIRE, {"id": THEME, "f": noms})["data"]["theme"]["files"]["nodes"]}
    assert len(live) == len(noms), f"{len(live)} fichiers lus sur {len(noms)}"

    a_pousser, total = [], 0
    for f in TOUT_A_1280:
        avant = live[f]
        (SAUVEGARDE / f.replace("/", "__")).write_text(avant, encoding="utf-8")
        n = avant.count("1680px")
        apres = avant.replace("1680px", "1280px")
        assert apres.count("\n") == avant.count("\n"), f"{f} a perdu des lignes"
        print(f"  {n:>2} -> 1280  {f}")
        total += n
        if apres != avant:
            a_pousser.append({"filename": f, "body": {"type": "TEXT", "value": apres}})

    f, paires = CAS_PARTICULIER
    avant = live[f]
    (SAUVEGARDE / f.replace("/", "__")).write_text(avant, encoding="utf-8")
    apres, n = avant, 0
    for vieux, neuf in paires:
        c = apres.count(vieux)
        if not c:
            print(f"  ATTENTION {f} : conteneur en trop introuvable, rien change")
        n += c
        apres = apres.replace(vieux, neuf)
    assert apres.count("\n") == avant.count("\n"), f"{f} a perdu des lignes"
    print(f"  {n:>2} -> 1280  {f}  (les 2 conteneurs de haut de fiche restent larges)")
    total += n
    if apres != avant:
        a_pousser.append({"filename": f, "body": {"type": "TEXT", "value": apres}})

    print("\n  controle des conteneurs qui doivent RESTER larges :")
    for f, attendu in A_VERIFIER.items():
        reste = (apres if f == CAS_PARTICULIER[0] else live[f]).count("1680px")
        etat = "ok" if reste == attendu else "ECART"
        print(f"    {etat:<5} {f} : {reste} large(s), attendu {attendu}")

    print(f"\ntotal : {total} conteneurs ramenes a 1280, {len(a_pousser)} fichiers a pousser")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return
    r = gql(POUSSER, {"id": THEME, "f": a_pousser})
    print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")


main()
