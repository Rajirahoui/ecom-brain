#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le moteur d'offres. Ce qui tourne ne touche jamais au prix d'un produit.

Une baisse de prix se refere au prix le plus bas des 30 jours precedents : en la
repetant chaque jour, il ne resterait plus rien a barrer au bout de trois jours,
et le barre deviendrait faux. Un cadeau, une remise panier et une remise sur un
second article n'annoncent aucune baisse sur le produit principal, donc ils
peuvent revenir tous les trois jours sans rien abimer.

Usage : python3 offres.py            affiche l'offre du jour
        python3 offres.py snapshot   ecrit l'etat d'avant, filet de retour arriere
"""
import datetime as dt
import json
import sys

sys.path.insert(0, ".")

PLANCHER = 2.0

# Trois offres de COMMANDE, jamais de produit.
#
# Decision Raji du 2026-09-30, apres la relecture : Shopify n'applique qu'une
# remise produit par commande, et les quatre CH-REMISE-* occupent deja cette
# place pour faire vivre les formules. Une offre produit qui tournerait ici
# entrerait en collision avec elles, et la perdante serait silencieuse : c'est
# l'incident du 13/09 consigne dans creer_remises.py. Une remise de commande,
# elle, se cumule proprement.
#
# Corollaire licite : une offre conditionnelle sur le total n'annonce aucune
# baisse sur le prix d'un produit, donc elle ne consomme pas la reference des
# 30 jours et peut revenir tous les trois jours sans rien abimer.
ROTATION = [
    {
        "cle": "dix-des-cent-vingt",
        "type": "panier",
        "titre": "10 € de remise dès 120 € d'achat",
        "bandeau": "10 € DE REMISE DÈS 120 € D'ACHAT",
        "cible": "tout",
        "montant": 10,
        "seuil": 120,
    },
    {
        "cle": "vingt-des-deux-cents",
        "type": "panier",
        "titre": "20 € de remise dès 200 € d'achat",
        "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT",
        "cible": "tout",
        "montant": 20,
        "seuil": 200,
    },
    {
        "cle": "trente-cinq-des-trois-cents",
        "type": "panier",
        "titre": "35 € de remise dès 300 € d'achat",
        "bandeau": "35 € DE REMISE DÈS 300 € D'ACHAT",
        "cible": "tout",
        "montant": 35,
        "seuil": 300,
    },
]


def euros(v):
    """9.9 rend '9,90'. La virgule est la separatrice decimale en francais."""
    return f"{v:.2f}".replace(".", ",")


def badge(offre, cat):
    """Le texte de la pastille, calcule sur le prix reellement affiche.

    Un montant fige dans la table ment des que le prix bouge. Celui-ci se lit
    sur le catalogue au moment de poser la remise.
    """
    if offre["type"] == "cadeau":
        return f"{euros(cat[offre['cadeau']]['prix'])} € OFFERTS"
    if offre["type"] == "panier":
        return f"{offre['montant']} € DE REMISE"
    if offre["type"] == "second_article":
        eco = cat[offre["article"]]["prix"] * offre["remise_pct"] / 100
        return f"ÉCONOMISEZ {int(eco)} €"
    raise ValueError(f"type d'offre inconnu : {offre['type']}")


def viabilite(offre, cat, hero, plancher=PLANCHER):
    """La marge du PANIER sous cette offre, et si elle tient le plancher.

    On juge le panier, pas la ligne. Le griffoir vendu a moitie prix sort sous
    son cout sur sa seule ligne, mais le panier qui le porte reste au-dessus du
    plancher : refuser sur la ligne ferait jeter une offre rentable.

    Rend (False, None) si un composant manque au catalogue : un handle absent
    ne vaut pas un cout de zero.
    """
    if hero not in cat:
        return False, None
    prix, cout = cat[hero]["prix"], cat[hero]["cout"]
    if not cout:
        return False, None

    if offre["type"] == "cadeau":
        donne = cat.get(offre["cadeau"])
        if not donne or not donne["cout"]:
            return False, None
        cout += donne["cout"]
    elif offre["type"] == "panier":
        prix -= offre["montant"]
    elif offre["type"] == "second_article":
        art = cat.get(offre["article"])
        if not art or not art["cout"]:
            return False, None
        prix += art["prix"] * (100 - offre["remise_pct"]) / 100
        cout += art["cout"]
    else:
        raise ValueError(f"type d'offre inconnu : {offre['type']}")

    x = prix / cout
    return x >= plancher, x


def offre_du_jour(jour=None):
    """Le creneau du jour. Deterministe : deux appels le meme jour rendent le meme."""
    jour = jour or dt.date.today()
    return ROTATION[jour.toordinal() % len(ROTATION)]


def fin_de_journee(maintenant=None):
    """Minuit du jour en cours, avec son decalage horaire.

    Sans decalage, Liquid lit la chaine dans le fuseau de la boutique et le JS
    du navigateur dans celui du visiteur. Le marche est la France, DOM compris :
    un client en Guadeloupe verrait le decompte continuer six heures apres la
    mort de l'offre. La garde serveur ne rattrape pas ca, elle ne joue qu'au
    chargement de la page.
    """
    maintenant = maintenant or dt.datetime.now()
    if maintenant.tzinfo is None:
        maintenant = maintenant.astimezone()
    return maintenant.replace(hour=23, minute=59, second=0, microsecond=0)


def handles_sains(cat):
    """Les produits qui tiennent le plancher AVANT toute remise.

    Un produit deja sous le plancher n'est pas un verdict sur l'offre : c'est un
    probleme de prix, traite a part. L'inclure ferait echouer toute offre, pour
    toujours, et le controle ne dirait plus rien.
    """
    return [h for h, d in cat.items() if d.get("plafond")]


def viabilite_panier(offre, cat, handles, plancher=PLANCHER):
    """La marge du panier MINIMUM qui declenche le seuil, pour chaque handle.

    Une offre de commande ne se juge pas sur un produit mais sur le plus petit
    panier qui y donne droit : c'est lui qui encaisse la remise avec le moins
    de marge derriere. On prend le nombre entier d'unites qui atteint le seuil,
    jamais une fraction, parce qu'un client n'achete pas 2,4 hamacs.

    Rend le pire des handles. Un handle sans cout est ignore : il sort deja du
    perimetre par plancher.catalogue().
    """
    import math

    pires = []
    for h in handles:
        d = cat.get(h)
        if not d or not d.get("cout") or not d.get("prix"):
            continue
        unites = math.ceil(offre["seuil"] / d["prix"])
        encaisse = unites * d["prix"] - offre["montant"]
        cout = unites * d["cout"]
        pires.append(encaisse / cout)
    if not pires:
        return False, None
    x = min(pires)
    return x >= plancher, x


def viabilite_pire(offre, cat, handles, plancher=PLANCHER):
    """La viabilite du PIRE panier parmi les handles vises, pas celle d'un heros.

    Une offre qui vise une collection s'applique a tous ses produits. La juger
    sur le seul Massif laisserait passer une offre qui casse le plancher sur
    l'arbre a marge la plus courte de la meme collection.

    Un handle vise mais absent du catalogue rend (False, None) : il ne vaut pas
    un panier confortable.
    """
    if not handles:
        return False, None
    resultats = [viabilite(offre, cat, h, plancher) for h in handles]
    inconnus = [r for r in resultats if r[1] is None]
    if inconnus:
        return False, None
    return min(resultats, key=lambda r: r[1])


def snapshot(chemin=None):
    """L'etat d'avant, pour que retour_offres.py puisse tout remettre."""
    from shopify import gql

    chemin = chemin or f"snapshot-offres-{dt.date.today()}.json"
    etat = {
        "remises": gql(
            "{discountNodes(first:50){nodes{id discount{"
            "... on DiscountAutomaticBxgy{title status startsAt endsAt}"
            "... on DiscountAutomaticBasic{title status startsAt endsAt}}}}}"
        )["data"]["discountNodes"]["nodes"],
        "produits": gql(
            "{products(first:100){nodes{id handle variants(first:50)"
            "{nodes{id price compareAtPrice}}}}}"
        )["data"]["products"]["nodes"],
        "pris_le": dt.datetime.now().isoformat(),
    }
    with open(chemin, "w") as f:
        json.dump(etat, f, ensure_ascii=False, indent=1)
    print(f"snapshot ecrit : {chemin}")
    return chemin


HERO = "le-massif"


def etat_du_jour():
    """L'offre du jour avec son badge calcule et la marge du panier qu'elle donne."""
    from plancher import catalogue

    cat = catalogue()
    o = offre_du_jour()
    ok, x = viabilite_panier(o, cat, handles_sains(cat))
    return {
        **o,
        "fin": fin_de_journee().isoformat(),
        "badge_calcule": badge(o, cat),
        "marge_panier": round(x, 2) if x else None,
        "viable": ok,
    }


if __name__ == "__main__":
    if sys.argv[1:2] == ["snapshot"]:
        snapshot()
    elif sys.argv[1:2] == ["controle"]:
        from plancher import catalogue

        cat = catalogue()
        handles = handles_sains(cat)
        casses = [h for h, d in cat.items() if d["cout"] and not d["plafond"]]
        if casses:
            print(f"hors controle, deja sous le plancher sans aucune remise : {', '.join(casses)}")
        for o in ROTATION:
            ok, x = viabilite_panier(o, cat, handles)
            marge = f"x{x:.2f}" if x else "x?"
            print(f"{'OK ' if ok else 'KO '} {marge:>6}  {badge(o, cat):<22}  {o['titre']}")
    else:
        print(json.dumps(etat_du_jour(), ensure_ascii=False, indent=1))
