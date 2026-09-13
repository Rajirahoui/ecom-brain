#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Source unique des compositions de paliers. Aucun effet de bord.

Regles, spec du 2026-09-13 :
  - le complement est a moitie prix,
  - la remise porte sur l'article le MOINS CHER du palier, comme Shopify,
  - un palier ne s'affiche que si prix_pack / cout_pack >= 2,0,
  - deux paliers partout, trois sur le-massif,
  - les accessoires n'ont pas de pack.

Note sur "le moins cher DU PALIER" (et non du seul complement) :
la fiche souris et la fiche feuille partagent le meme panier (souris a 34,90,
feuille a 44,90) et doivent toutes deux afficher 62,35 EUR. Comparer
uniquement les complements (en excluant l'article de la fiche elle-meme)
donnerait 57,35 EUR quand on regarde depuis la fiche souris, un prix faux
puisque le panier encaisse reellement 62,35 EUR des deux cotes. "moins_cher"
compare donc TOUS les articles du palier, y compris celui de la fiche.
"""
TAUX = 0.50
PLANCHER = 2.0

GRIFFOIR = "griffoir-vertical-42-cm-base-stable"
FEUILLE = "griffoir-mural-sisal-forme-feuille"
SOURIS = "griffoir-mural-sisal-forme-souris"
HAMAC = "hamac-mural"
HERBE = "herbe-a-chat-sechee"
POTEAU = "poteau-sisal-de-rechange"

# handle de fiche -> liste de paliers. Un palier = (cle, nom, sous_titre, [complements]).
# Un complement = (handle, titre_de_variante). None signifie la variante unique.
FICHES = {
    "le-massif": [
        ("seul", "L'arbre seul", "Juste le meuble, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
        ("durable", "L'arbre, le griffoir et la piece d'usure",
         "Le sisal se remplace, l'arbre reste",
         [(GRIFFOIR, None), (POTEAU, "Lot de 2")]),
    ],
    "arbre-a-chat-170-cm-multi-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-multi-niveaux-double-niche": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-compact-2-configurations": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-nid-ferme-entree-de-gamme": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    GRIFFOIR: [
        ("seul", "Le griffoir seul", "Un point de griffe, au sol", []),
        ("essentiel", "Le sol et le mur",
         "Un point au sol, un point a hauteur d'etirement", [(FEUILLE, None)]),
    ],
    FEUILLE: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La feuille et la souris, posees ensemble", [(SOURIS, None)]),
    ],
    SOURIS: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La souris et la feuille, posees ensemble", [(FEUILLE, None)]),
    ],
    "parcours-mural-5-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivee", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac a hauteur de fenetre", [(HAMAC, None)]),
    ],
    "parcours-mural-3-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivee", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac a hauteur de fenetre", [(HAMAC, None)]),
    ],
    HAMAC: [
        ("seul", "Le hamac seul", "Une place, pres de la fenetre", []),
        ("essentiel", "Le coin fenetre",
         "Le hamac et un point de griffe au mur", [(FEUILLE, None)]),
    ],
    "poteau-sisal-de-rechange": [
        ("seul", "Le poteau seul", "Un poteau, la fibre de votre choix", []),
        ("essentiel", "Le poteau et l'herbe",
         "De quoi le faire adopter tout de suite", [(HERBE, None)]),
    ],
}
# Les trois autres fibres portent les memes paliers que le sisal ecru.
for _fibre in ("poteau-sisal-de-rechange-brun", "poteau-sisal-de-rechange-vert",
               "poteau-jute-de-rechange"):
    FICHES[_fibre] = FICHES["poteau-sisal-de-rechange"]

# Exclues des paliers pack, spec § 3. Elles n'ont qu'un palier seul.
EXCLUES = {
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac":
        "cout 82,74 donc x2,04 solo, remise maximale 2,06 EUR",
    "planche-murale-sisal-lot-de-2":
        "cout 28,99 donc x1,38, aucun pack ne passe le plancher",
}
# Sans pack par nature, spec decision 9.
SANS_PACK = {"herbe-a-chat-sechee", "jouet-a-macher-a-lherbe-a-chat"}

# guide partout, jouet sur arbres, muraux et griffoirs seulement.
OFFERTS_JOUET = {GRIFFOIR, FEUILLE, SOURIS, HAMAC,
                 "le-massif", "arbre-a-chat-170-cm-multi-niveaux",
                 "arbre-a-chat-du-sol-au-plafond-5-niveaux",
                 "arbre-a-chat-multi-niveaux-double-niche",
                 "arbre-a-chat-compact-2-configurations",
                 "arbre-a-chat-nid-ferme-entree-de-gamme",
                 "parcours-mural-5-elements", "parcours-mural-3-elements"}


def _prix_cout(cat, handle, variante):
    vs = cat[handle]["variants"]
    cle = variante if variante in vs else list(vs)[0]
    return vs[cle]


def calculer(handle, cat):
    """Rend la liste des paliers chiffres d'une fiche, plancher applique."""
    if handle in EXCLUES or handle in SANS_PACK:
        modele = [FICHES.get(handle, [("seul", "Le produit seul", "", [])])[0]]
    else:
        modele = FICHES[handle]
    prix_f, cout_f = _prix_cout(cat, handle, None)
    sortie = []
    for cle, nom, sous, comps in modele:
        lignes = [{"handle": handle, "variante": None, "prix": prix_f}]
        cout = cout_f or 0.0
        for h, var in comps:
            p, c = _prix_cout(cat, h, var)
            lignes.append({"handle": h, "variante": var, "prix": p})
            cout += c or 0.0
        somme = round(sum(l["prix"] for l in lignes), 2)
        if cle == "seul":
            sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                           "composants": lignes, "barre": None, "prix": somme,
                           "economie": 0.0, "marge": round(somme / cout, 4) if cout else 0,
                           "offerts": ["guide"]})
            continue
        # Moins cher DU PALIER entier (fiche + complements), pas des seuls
        # complements : voir la note de module sur souris/feuille.
        moins_cher = min(l["prix"] for l in lignes)
        eco = round(moins_cher * TAUX, 2)
        pack = round(somme - eco, 2)
        marge = round(pack / cout, 4) if cout else 0
        if marge < PLANCHER:
            continue                      # le palier ne s'affiche pas
        offerts = ["guide"] + (["jouet"] if handle in OFFERTS_JOUET else [])
        sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                       "composants": lignes, "barre": somme, "prix": pack,
                       "economie": eco, "marge": marge, "offerts": offerts})
    return sortie
