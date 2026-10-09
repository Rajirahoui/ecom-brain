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
remise automatique porte sur les N articles les MOINS CHERS de sa propre
liste remisable presents au panier (N etant sa quantite remisable), a
condition qu'un AUTRE article du panier serve de declencheur pour cette
regle. L'economie d'un palier est la somme sur les regles qui s'appliquent :
voir `_regles()` et `remise_du_panier()`.

Ruling du 13/09 (deuxieme revue, apres l'epreuve de panier reel de la
tache 3) : cinq regles independantes ne suffisent pas des que deux d'entre
elles partagent le meme declencheur en quantite 1 au panier. Shopify
consomme la ligne declencheuse pour la premiere regle qui la reclame, et la
seconde ne trouve plus rien a declencher : ce n'est pas une competition
arbitraire, c'est le fonctionnement normal de « achetez X, obtenez Y ».
Constate en reel : le panier Durable du Massif (le-massif + griffoir +
poteau lot de 2) ne rendait que 29,50 EUR de remise (regle ARBRES), jamais
43,45, parce que `CH-REMISE-MASSIF-POTEAU` partageait `le-massif` avec
`CH-REMISE-ARBRES` en quantite 1 chacune. Premiere correction tentee :
fusionner les deux dans `CH-REMISE-ARBRES` avec une quantite remisable de
2. Rejetee : l'epreuve de panier a montre qu'avec quantite 2, la regle ne
se declenche PAS DU TOUT des qu'un seul article remisable est present (le
palier Essentiel, present sur les 6 fiches arbre, tombait a zero remise
au lieu de 29,50). Reparation d'urgence : quantite revenue a 1 sur
`CH-REMISE-ARBRES`, remisable encore griffoir + 4 fibres a ce stade.

Troisieme piste envisagee, jamais poussee jusqu'au panier reel : une
cinquieme regle `CH-REMISE-POTEAU-AVEC-GRIFFOIR` (declencheur le griffoir,
remisable les 4 fibres de poteau), pour verifier si un article deja remise
par une regle peut servir de declencheur a une autre. Le code a ete ecrit
mais l'epreuve de panier n'a jamais eu lieu : Raji a tranche avant, sur le
principe plutot que sur un resultat, que le palier Durable n'a pas besoin
de cumuler deux remises. La piste est abandonnee, aucune regle
`CH-REMISE-POTEAU-AVEC-GRIFFOIR` ne doit exister chez Shopify.

Ruling du 13/09 (decision finale) : le palier Durable du Massif encaisse
UNE seule remise, celle de `CH-REMISE-ARBRES` sur le griffoir (29,50 EUR),
pas deux. `CH-REMISE-ARBRES` revient a sa toute premiere forme : remisable
= griffoir SEUL (les 4 fibres de poteau en sont retirees ; les y laisser
ferait remiser le poteau, le moins cher des deux, au lieu du griffoir, et
changerait le montant sans le dire). Quatre regles au total, toutes en
quantite remisable 1. La table REFERENCE de `verif_paliers.py` porte
desormais 29,50 d'economie sur les trois variantes du Durable (poteau a
l'unite, lot de 2, lot de 4), et non plus 43,45.

Trois pieges a respecter dans `remise_du_panier()` :
  1. les candidats remisables se cherchent parmi TOUTES les lignes du
     panier, produit principal compris, pas seulement les complements
     (Shopify voit un panier, pas la fiche d'origine : c'est ce qui fait
     que la fiche souris et la fiche feuille sortent toutes deux a 62,35) ;
  2. une regle ne s'applique que si un article AUTRE que celui qu'on remise
     figure dans ses declencheurs (un article seul ne peut pas etre a la
     fois l'achat et le cadeau) ;
  3. une regle remise jusqu'a N articles (sa quantite), pas un seul : on
     prend les N moins chers parmi les eligibles, pas seulement le premier.
"""
TAUX = 0.50
# 2,0 jusqu'au 2026-10-09. Baisse de prix decidee par Raji (« tant que je fais
# du benefice ») : a 2,0 la formule arbre + griffoir disparaissait de cinq
# arbres alors qu'elle garde 44 a 95 EUR de marge nette au pire jour de la
# rotation. Le plus mince des packs affiches est a x1,752 (le-massif duo) ;
# a 1,75 le pack 184 cm + griffoir (x1,71) reste hors fiche, comme decide.
PLANCHER = 1.75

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
LOTS_POTEAU = ["À l'unité", "Lot de 2", "Lot de 4"]

# Tache 6 : les quatre fibres du poteau de rechange ne sont PAS quatre variantes
# d'un produit, ce sont quatre PRODUITS distincts (memes cotes : Ø 6,5 cm, insert
# M8 aux deux extremites), chacun portant les trois memes variantes de lot. Un
# composant qui porte cette cle peut se substituer par fibre (changement de
# handle) et par lot (changement de variante, a l'interieur du handle choisi).
# "defaut" est le couple deja pose en dur sur la ligne (POTEAU, "Lot de 2")
# juste en dessous : ce n'est pas une deuxieme source de verite, seulement de
# quoi le JS sache ou revenir si besoin.
# Depuis le 27/09 le poteau se vend aussi par longueur (10 a 50 cm). Le bundle du
# Massif doit donc en viser une : personne n'a mesure celle montee sur cet arbre,
# Raji a tranche pour la mediane, 30 cm, en attendant la commande test. Le thème
# lit cette cle pour apparier `option2` ; sans elle il apparie le seul lot.
LONGUEUR_BUNDLE = "30 cm"
# Shopify nomme une variante a deux options « option1 / option2 » : le lot puis
# la longueur. Chercher « Lot de 2 » seul ne trouvait plus rien depuis le 27/09,
# et `_prix_cout` retombait en silence sur la PREMIERE variante du produit, la
# moins chere : le palier affichait alors un prix que le panier ne pratiquait pas.
VARIANTE_BUNDLE = f"{LOTS_POTEAU[1]} / {LONGUEUR_BUNDLE}"

SUBSTITUTS_POTEAU = {
    "fibre": FIBRES_POTEAU,
    "lot": LOTS_POTEAU,
    "longueur": LONGUEUR_BUNDLE,
    "defaut": [POTEAU, LOTS_POTEAU[1]],
    # `defaut` reste le couple (handle, lot) que le JS pre-selectionne : le
    # thème y ajoute la longueur par la cle ci-dessus.
}

# handle de fiche -> liste de paliers. Un palier = (cle, nom, sous_titre, [complements]).
# Un complement = (handle, titre_de_variante). None signifie la variante unique.
FICHES = {
    "le-massif": [
        ("seul", "L'arbre seul", "Juste le meuble, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
        ("durable", "L'arbre, le griffoir et la pièce d'usure",
         "Le sisal se remplace, l'arbre reste",
         [(GRIFFOIR, None), (POTEAU, VARIANTE_BUNDLE, SUBSTITUTS_POTEAU)]),
    ],
    "arbre-a-chat-170-cm-multi-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-multi-niveaux-double-niche": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-compact-2-configurations": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-nid-ferme-entree-de-gamme": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canapé",
         "Le griffoir se pose là où le chat griffe déjà", [(GRIFFOIR, None)]),
    ],
    GRIFFOIR: [
        ("seul", "Le griffoir seul", "Un point de griffe, au sol", []),
        ("essentiel", "Le sol et le mur",
         "Un point au sol, un point à hauteur d'étirement", [(FEUILLE, None)]),
    ],
    FEUILLE: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La feuille et la souris, posées ensemble", [(SOURIS, None)]),
    ],
    SOURIS: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La souris et la feuille, posées ensemble", [(FEUILLE, None)]),
    ],
    "parcours-mural-5-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivée", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac à hauteur de fenêtre", [(HAMAC, None)]),
    ],
    "parcours-mural-3-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivée", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac à hauteur de fenêtre", [(HAMAC, None)]),
    ],
    HAMAC: [
        ("seul", "Le hamac seul", "Une place, près de la fenêtre", []),
        ("essentiel", "Le coin fenêtre",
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

# Familles qui ajoutent le jouet au palier PACK (arbres, arbres muraux,
# griffoirs) : decision du proprietaire, le jouet n'est jamais du a un
# produit seul, seulement a une formule complete. Depuis la fusion du
# 2026-09-13 (point 2 de la revue), ce n'est plus le tableau qui decide de
# CE QUE porte le carton : c'est le metachamp fiche.offerts (guide + toute
# piece materielle : visserie, tenons, chevilles, boucle, sangle,
# deux-planches), lu par calculer() ci-dessous. OFFERTS_JOUET ne sert plus
# qu'a UNE seule decision, conditionnelle au palier : ajouter 'jouet' en
# plus de fiche.offerts quand le palier est un pack ET que la fiche est de
# cette famille. Le jouet n'est jamais lui-meme une cle de fiche.offerts en
# vigueur : s'il y trainait encore (ecrire_offerts_jouet.py, tache 8), il
# est retire par calculer() avant toute autre chose (voir base_offerts).
OFFERTS_JOUET = {GRIFFOIR, FEUILLE, SOURIS, HAMAC,
                 "le-massif", "arbre-a-chat-170-cm-multi-niveaux",
                 "arbre-a-chat-du-sol-au-plafond-5-niveaux",
                 "arbre-a-chat-multi-niveaux-double-niche",
                 "arbre-a-chat-compact-2-configurations",
                 "arbre-a-chat-nid-ferme-entree-de-gamme",
                 "parcours-mural-5-elements", "parcours-mural-3-elements"}


def _prix_cout(cat, handle, variante):
    """Prix et cout d'une variante nommee. Une variante demandee et introuvable
    est une ERREUR, pas un repli : jusqu'au 27/09 le repli prenait la premiere
    variante du produit, donc la moins chere, et le palier annoncait un prix que
    le panier ne pratiquait pas. Seul `variante=None` autorise le repli, pour les
    fiches a variante unique."""
    vs = cat[handle]["variants"]
    if variante is None:
        return vs[list(vs)[0]]
    if variante not in vs:
        raise ValueError(
            f"variante introuvable au catalogue : {handle} / {variante!r}. "
            f"Connues : {sorted(vs)[:6]}...")
    return vs[variante]


def _regles():
    """Les 4 regles de remise automatique Shopify, une par famille.

    Chaque regle est un quadruplet (nom, declencheurs, remisables, quantite) :
    achetez un handle des declencheurs, obtenez jusqu'a `quantite` handles
    des remisables a moitie prix (les moins chers d'abord). `creer_remises.py`
    cree les regles Shopify a partir de cette meme liste, pour que le prix
    affiche et le prix encaisse ne puissent pas diverger par recopie.

    `CH-REMISE-MASSIF-POTEAU` n'existe plus (voir le ruling en tete de
    fichier), pas plus que la quantite remisable de 2 ni la regle
    `CH-REMISE-POTEAU-AVEC-GRIFFOIR` un temps envisagees pour lui redonner
    une deuxieme remise. Decision finale : `CH-REMISE-ARBRES` remise le
    griffoir SEUL (quantite 1), jamais le poteau. Le palier Durable du
    Massif n'encaisse donc plus qu'une seule remise (29,50 EUR sur le
    griffoir), pas deux.
    """
    return [
        ("CH-REMISE-ARBRES", ARBRES_ELIGIBLES, [GRIFFOIR], 1),
        ("CH-REMISE-GRIFFOIRS", [GRIFFOIR, FEUILLE, SOURIS], [FEUILLE, SOURIS], 1),
        ("CH-REMISE-MURAUX", [PARCOURS5, PARCOURS3, HAMAC], [HAMAC, FEUILLE], 1),
        ("CH-REMISE-PIECES", FIBRES_POTEAU, [HERBE], 1),
    ]


def remise_du_panier(lignes):
    """Economie totale d'un panier : somme des regles qui s'y appliquent.

    Pour chaque regle (nom, declencheurs, remisables, quantite) : on cherche
    parmi TOUTES les lignes du panier (produit principal compris, piege 1)
    celles dont le handle est remisable, puis parmi elles celles pour qui un
    AUTRE article du panier figure dans les declencheurs (piege 2 : un
    article seul ne peut pas etre a la fois l'achat et le cadeau). Parmi les
    eligibles, la regle remise les `quantite` moins chers (piege 3 : jusqu'a
    N articles, pas un seul). Le total est la somme sur les regles qui
    s'appliquent : il n'y a pas de formule unique, c'est le jeu des regles
    qui produit le chiffre.
    """
    total = 0.0
    for _nom, declencheurs, remisables, quantite in _regles():
        eligibles = []
        for ligne in lignes:
            if ligne["handle"] not in remisables:
                continue
            a_un_declencheur = any(
                autre is not ligne and autre["handle"] in declencheurs
                for autre in lignes)
            if a_un_declencheur:
                eligibles.append(ligne)
        eligibles.sort(key=lambda l: l["prix"])
        for ligne in eligibles[:quantite]:
            total += round(ligne["prix"] * TAUX, 2)
    return round(total, 2)


def calculer(handle, cat):
    """Rend la liste des paliers chiffres d'une fiche, plancher applique.

    Un unitCost absent au catalogue (None) est une erreur de donnee, pas un
    zero : on leve plutot que de laisser une marge gonflee a l'infini (ou
    un palier vendu a perte) passer sans qu'aucun echec ne s'affiche.

    Fusion du 2026-09-13 (bloc « DANS LE CARTON » retire des sections,
    fusionne dans l'accordeon des paliers) : les offerts d'un palier sont
    les cles de fiche.offerts de la fiche (lu au catalogue, cat[handle]
    ["offerts"], guide et toute piece materielle : visserie, tenons,
    chevilles, boucle, sangle, deux-planches), MOINS 'jouet' (retire
    inconditionnellement, qu'il y traine ou non), PLUS 'jouet' si et
    seulement si ce palier precis est un pack ET que la fiche appartient a
    une famille eligible (OFFERTS_JOUET). Le jouet reste le seul offert dont
    la presence depend du palier : tout le reste est dans le carton quoi
    qu'il arrive et s'affiche identiquement sur tous les paliers, produit
    seul compris.
    """
    if handle in EXCLUES or handle in SANS_PACK:
        modele = [FICHES.get(handle, [("seul", "Le produit seul", "", [])])[0]]
    else:
        modele = FICHES[handle]
    prix_f, cout_f = _prix_cout(cat, handle, None)
    if cout_f is None:
        raise ValueError(f"unitCost manquant au catalogue : {handle}")
    base_offerts = [k for k in cat[handle].get("offerts", []) if k != "jouet"]
    sortie = []
    for cle, nom, sous, comps in modele:
        lignes = [{"handle": handle, "variante": None, "prix": prix_f}]
        cout = cout_f
        for comp in comps:
            # Un composant ordinaire est (handle, variante) ; un composant a
            # substituts (tache 6) porte un troisieme element, le dict
            # substituts (fibre/lot/defaut) recopie tel quel dans la ligne.
            h, var, subs = comp if len(comp) == 3 else (*comp, None)
            p, c = _prix_cout(cat, h, var)
            if c is None:
                variante = f" ({var})" if var else ""
                raise ValueError(f"unitCost manquant au catalogue : {h}{variante}")
            ligne = {"handle": h, "variante": var, "prix": p}
            if subs:
                ligne["substituts"] = subs
            lignes.append(ligne)
            cout += c
        somme = round(sum(l["prix"] for l in lignes), 2)
        if cle == "seul":
            sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                           "composants": lignes, "barre": None, "prix": somme,
                           "economie": 0.0, "marge": round(somme / cout, 4),
                           "offerts": list(base_offerts)})
            continue
        eco = remise_du_panier(lignes)
        pack = round(somme - eco, 2)
        marge = round(pack / cout, 4)
        if marge < PLANCHER:
            continue                      # le palier ne s'affiche pas
        offerts = base_offerts + (["jouet"] if handle in OFFERTS_JOUET else [])
        sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                       "composants": lignes, "barre": somme, "prix": pack,
                       "economie": eco, "marge": marge, "offerts": offerts})
    return sortie
