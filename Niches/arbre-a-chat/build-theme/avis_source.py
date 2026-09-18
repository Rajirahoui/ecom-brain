#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lit une reponse de l'API d'avis du fournisseur.

Aucun acces reseau ici : tout ce qui touche au reseau vit dans
avis_collecte.py, pour que ce parseur soit eprouvable sur une fixture.

Le piege central, qui a deja trompe un releve du vault : `totalNum` est le
nombre d'avis ECRITS, toujours plus bas que le nombre de NOTES. L'etoile
affichee porte sur les notes. Sur le jouet a macher : 3 588 notes contre 673
avis ecrits.

Deuxieme piege, plus discret : le fournisseur ne publie pas le partage entre
une et deux etoiles. La ventilation les garde ensemble sous la cle "12"
plutot que d'inventer un partage qu'aucune donnee ne porte.
"""


def statistiques(reponse):
    """Note, comptes et ventilation, tels que le fournisseur les publie.

    Rien n'est recalcule : la note rendue est la sienne, arrondie au dixieme
    comme il l'affiche lui meme.
    """
    d = reponse["data"]
    st = d["productEvaluationStatistic"]
    notes = st["positiveNum"] + st["neutralNum"] + st["negativeNum"]
    return {
        "note": round(float(st["evarageStar"]), 1),
        "notes": notes,
        "ecrits": d["totalNum"],
        "ventilation": {
            "5": st["fiveStarNum"],
            "4": st["fourStarNum"],
            "3": st["neutralNum"],
            "12": st["negativeNum"],
        },
    }


def avis_utiles(reponse, mini_etoiles=4):
    """Les avis affichables : un texte non vide, au moins `mini_etoiles`.

    Aucun nom d'acheteur ne sort d'ici, meme anonymise par la source : le site
    n'a aucun usage d'un identifiant de personne, et ne doit donc pas en
    transporter un.

    Ecarter les avis faibles du RENDU ne les efface pas du COMPTAGE : la
    ventilation de `statistiques()` continue de les montrer, y compris les
    negatifs. C'est ce qui distingue une selection d'une dissimulation.
    """
    out, vus = [], set()
    for a in reponse["data"]["evaViewList"]:
        etoiles = int(a.get("buyerEval", 0)) // 20
        if etoiles < mini_etoiles:
            continue
        pays = (a.get("buyerCountry") or "").upper()
        texte = (a.get("buyerTranslationFeedback") or "").strip() \
            or (a.get("buyerFeedback") or "").strip()
        if not texte:
            continue
        # Un meme texte revient parfois deux fois : l'acheteur a poste deux fois,
        # ou la source renvoie le doublon. Publie tel quel, il occupe deux des
        # trois cartes de la fiche et la selection se voit.
        cle = " ".join(texte.split()).lower()
        if cle in vus:
            continue
        vus.add(cle)
        out.append({
            "texte": texte,
            "pays": pays,
            "date": a.get("evalDate") or "",
            "etoiles": etoiles,
            "photos": list(a.get("images") or []),
            # Un avis francais est publie tel quel ; tout autre pays passe par
            # la traduction du fournisseur, et le rendu doit le dire.
            "traduit": pays != "FR",
        })
    return out
