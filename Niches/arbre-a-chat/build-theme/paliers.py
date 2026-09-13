#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Source unique des compositions de paliers. Aucun effet de bord.

Regles, spec du 2026-09-13, corrigees le meme jour apres la revue de tache 1 :
  - un palier ne s'affiche que si prix_pack / cout_pack >= 2,0,
  - deux paliers partout, trois sur le-massif,
  - les accessoires n'ont pas de pack.

La remise n'est PAS "la moitie du moins cher du palier" : cette formule
reproduisait 10 des 11 paliers de la spec mais ratait le Durable du Massif
(griffoir + poteau lot de 2), ou deux remises distinctes s'additionnent.
La regle juste, celle que Shopify applique reellement : chaque regle de
remise automatique porte sur l'article le MOINS CHER de sa propre liste
remisable present au panier, a condition qu'un AUTRE article du panier
serve de declencheur pour cette regle. L'economie d'un palier est la somme
sur les regles qui s'appliquent : voir `_regles()` et `remise_du_panier()`.

Deux pieges a respecter dans `remise_du_panier()` :
  1. les candidats remisables se cherchent parmi TOUTES les lignes du
     panier, produit principal compris, pas seulement les complements
     (Shopify voit un panier, pas la fiche d'origine : c'est ce qui fait
     que la fiche souris et la fiche feuille sortent toutes deux a 62,35) ;
  2. une regle ne s'applique que si un article AUTRE que celui qu'on remise
     figure dans ses declencheurs (un article seul ne peut pas etre a la
     fois l'achat et le cadeau).
"""
TAUX = 0.50
PLANCHER = 2.0

GRIFFOIR = "griffoir-vertical-42-cm-base-stable"
FEUILLE = "griffoir-mural-sisal-forme-feuille"
SOURIS = "griffoir-mural-sisal-forme-souris"
HAMAC = "hamac-mural"
HERBE = "herbe-a-chat-sechee"
POTEAU = "poteau-sisal-de-rechange"
PARCOURS5 = "parcours-mural-5-elements"
PARCOURS3 = "parcours-mural-3-elements"

ARBRES_ELIGIBLES = [
    "le-massif",
    "arbre-a-chat-170-cm-multi-niveaux",
    "arbre-a-chat-du-sol-au-plafond-5-niveaux",
    "arbre-a-chat-multi-niveaux-double-niche",
    "arbre-a-chat-compact-2-configurations",
    "arbre-a-chat-nid-ferme-entree-de-gamme",
]
FIBRES_POTEAU = [
    "poteau-sisal-de-rechange",
    "poteau-sisal-de-rechange-brun",
    "poteau-sisal-de-rechange-vert",
    "poteau-jute-de-rechange",
]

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


def _regles():
    """Les 5 regles de remise automatique Shopify, une par famille.

    Chaque regle est un triplet (nom, declencheurs, remisables) : achetez un
    handle des declencheurs, obtenez un handle des remisables a moitie prix.
    La tache 4 (`creer_remises.py`) cree les regles Shopify a partir de cette
    meme liste, pour que le prix affiche et le prix encaisse ne puissent pas
    diverger par recopie.
    """
    return [
        ("CH-REMISE-ARBRES", ARBRES_ELIGIBLES, [GRIFFOIR]),
        ("CH-REMISE-MASSIF-POTEAU", ["le-massif"], FIBRES_POTEAU),
        ("CH-REMISE-GRIFFOIRS", [GRIFFOIR, FEUILLE, SOURIS], [FEUILLE, SOURIS]),
        ("CH-REMISE-MURAUX", [PARCOURS5, PARCOURS3, HAMAC], [HAMAC, FEUILLE]),
        ("CH-REMISE-PIECES", FIBRES_POTEAU, [HERBE]),
    ]


def remise_du_panier(lignes):
    """Economie totale d'un panier : somme des regles qui s'y appliquent.

    Pour chaque regle (nom, declencheurs, remisables) : on cherche parmi
    TOUTES les lignes du panier (produit principal compris, piege 1) celles
    dont le handle est remisable, puis parmi elles celles pour qui un AUTRE
    article du panier figure dans les declencheurs (piege 2 : un article
    seul ne peut pas etre a la fois l'achat et le cadeau). Si au moins un
    candidat est eligible, la regle remise le moins cher d'entre eux, une
    fois. Le total est la somme sur les regles qui s'appliquent : il n'y a
    pas de formule unique, c'est le jeu des regles qui produit le chiffre.
    """
    total = 0.0
    for _nom, declencheurs, remisables in _regles():
        eligibles = []
        for ligne in lignes:
            if ligne["handle"] not in remisables:
                continue
            a_un_declencheur = any(
                autre is not ligne and autre["handle"] in declencheurs
                for autre in lignes)
            if a_un_declencheur:
                eligibles.append(ligne)
        if eligibles:
            moins_cher = min(l["prix"] for l in eligibles)
            total += round(moins_cher * TAUX, 2)
    return round(total, 2)


def calculer(handle, cat):
    """Rend la liste des paliers chiffres d'une fiche, plancher applique.

    Un unitCost absent au catalogue (None) est une erreur de donnee, pas un
    zero : on leve plutot que de laisser une marge gonflee a l'infini (ou
    un palier vendu a perte) passer sans qu'aucun echec ne s'affiche.
    """
    if handle in EXCLUES or handle in SANS_PACK:
        modele = [FICHES.get(handle, [("seul", "Le produit seul", "", [])])[0]]
    else:
        modele = FICHES[handle]
    prix_f, cout_f = _prix_cout(cat, handle, None)
    if cout_f is None:
        raise ValueError(f"unitCost manquant au catalogue : {handle}")
    sortie = []
    for cle, nom, sous, comps in modele:
        lignes = [{"handle": handle, "variante": None, "prix": prix_f}]
        cout = cout_f
        for h, var in comps:
            p, c = _prix_cout(cat, h, var)
            if c is None:
                variante = f" ({var})" if var else ""
                raise ValueError(f"unitCost manquant au catalogue : {h}{variante}")
            lignes.append({"handle": h, "variante": var, "prix": p})
            cout += c
        somme = round(sum(l["prix"] for l in lignes), 2)
        if cle == "seul":
            sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                           "composants": lignes, "barre": None, "prix": somme,
                           "economie": 0.0, "marge": round(somme / cout, 4),
                           "offerts": ["guide"]})
            continue
        eco = remise_du_panier(lignes)
        pack = round(somme - eco, 2)
        marge = round(pack / cout, 4)
        if marge < PLANCHER:
            continue                      # le palier ne s'affiche pas
        offerts = ["guide"] + (["jouet"] if handle in OFFERTS_JOUET else [])
        sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                       "composants": lignes, "barre": somme, "prix": pack,
                       "economie": eco, "marge": marge, "offerts": offerts})
    return sortie
