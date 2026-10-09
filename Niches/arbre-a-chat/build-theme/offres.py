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
        python3 offres.py appliquer --cle vingt-des-deux-cents --heures 48 [--ecrire]
                                     pose l'offre nommee pour la duree donnee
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
        "bandeau_court": "10 € DÈS 120 €",
        "cible": "tout",
        "montant": 10,
        "seuil": 120,
    },
    {
        "cle": "vingt-des-deux-cents",
        "type": "panier",
        "titre": "20 € de remise dès 200 € d'achat",
        "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT",
        "bandeau_court": "20 € DÈS 200 €",
        "cible": "tout",
        "montant": 20,
        "seuil": 200,
    },
    {
        "cle": "trente-cinq-des-trois-cents",
        "type": "panier",
        "titre": "35 € de remise dès 300 € d'achat",
        "bandeau": "35 € DE REMISE DÈS 300 € D'ACHAT",
        "bandeau_court": "35 € DÈS 300 €",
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


def fin_dans(heures, maintenant=None):
    """L'echeance d'une offre posee a la main pour un nombre d'heures donne.

    A la minute, avec son decalage horaire, pour la meme raison que
    fin_de_journee : la remise et le minuteur lisent le MEME instant.
    """
    if heures <= 0:
        raise SystemExit(f"duree refusee : {heures} h, une offre dure au moins une heure")
    maintenant = maintenant or dt.datetime.now()
    if maintenant.tzinfo is None:
        maintenant = maintenant.astimezone()
    return maintenant.replace(second=0, microsecond=0) + dt.timedelta(hours=heures)


def offre_par_cle(cle):
    """L'offre de la table qui porte cette cle. Cle inconnue : on n'invente rien."""
    for offre in ROTATION:
        if offre["cle"] == cle:
            return offre
    raise SystemExit(f"cle inconnue : {cle}. Connues : {', '.join(o['cle'] for o in ROTATION)}")


def fin_a_reporter(valeur_avant, maintenant=None):
    """La fin de l'offre remplacee, seulement si cette offre court encore.

    barre.marquer reporte la marque des produits barres sous l'offre remplacee.
    Ca ne vaut que pour une offre remplacee en cours de route. Une offre deja
    morte a laisse le produit revenir a son prix : le rebarrer serait un second
    passage dans les 30 jours, et le registre l'interdit.
    """
    fin = (valeur_avant or {}).get("fin")
    if not fin:
        return None
    echeance = dt.datetime.fromisoformat(fin)
    maintenant = maintenant or dt.datetime.now(echeance.tzinfo)
    if maintenant.tzinfo is None:
        maintenant = maintenant.astimezone()
    return fin if echeance > maintenant else None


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


PREFIXE = "CH-OFFRE-"


def payload_remise(offre, debut, fin):
    """La remise automatique de COMMANDE qui porte l'offre du jour.

    De commande, pas de produit : Shopify n'applique qu'une remise produit par
    commande, et les quatre CH-REMISE-* occupent deja cette place pour faire
    vivre les formules. Une remise produit posee ici les eteindrait, en silence.

    Son prefixe est CH-OFFRE-, jamais CH-REMISE- : creer_remises.py est
    proprietaire exclusif de cet espace de noms et supprime comme orpheline
    toute regle de ce prefixe absente de sa table.

    Elle se cumule explicitement avec les remises produit et de livraison,
    sinon elle exclurait les formules au lieu de s'y ajouter.
    """
    return {
        "title": f"{PREFIXE}{offre['cle']}",
        "startsAt": debut,
        "endsAt": fin,
        "combinesWith": {
            "productDiscounts": True,
            "shippingDiscounts": True,
            "orderDiscounts": False,
        },
        "minimumRequirement": {
            "subtotal": {"greaterThanOrEqualToSubtotal": f"{offre['seuil']}.00"}
        },
        "customerGets": {
            "value": {"discountAmount": {"amount": f"{offre['montant']}.00", "appliesOnEachItem": False}},
            "items": {"all": True},
        },
    }


def offres_posees():
    """Les remises CH-OFFRE-* actuellement en base, avec leur gid."""
    from shopify import gql

    r = gql("{discountNodes(first:50){nodes{id discount{"
            "... on DiscountAutomaticBasic{title endsAt}}}}}")
    return [
        (n["id"], n["discount"]["title"], n["discount"].get("endsAt"))
        for n in r["data"]["discountNodes"]["nodes"]
        if (n["discount"] or {}).get("title", "").startswith(PREFIXE)
    ]


def valeur_metachamp(offre, fin):
    """Ce que le theme lit dans offre.courante.

    Montant et seuil y sont en nombres : l'encart de la fiche calcule le prix
    au panier avec eux. Les deviner dans le texte ferait mentir le prix le jour
    ou le texte change.
    """
    return {
        "cle": offre["cle"],
        "titre": offre["titre"],
        "bandeau": offre["bandeau"],
        "bandeau_court": offre["bandeau_court"],
        "badge": f"{offre['montant']} € DE REMISE",
        "cible": offre["cible"],
        "montant": offre["montant"],
        "seuil": offre["seuil"],
        "fin": fin,
    }


def completer_metachamp(existant):
    """Le metachamp en place, complete de montant et seuil, meme date de fin.

    Sert a mettre a niveau l'offre deja posee sans toucher a sa remise : la
    date de fin reste celle que la remise porte. Cle inconnue ou fin absente :
    None, on n'invente rien.
    """
    if not existant.get("fin"):
        return None
    for offre in ROTATION:
        if offre["cle"] == existant.get("cle"):
            return valeur_metachamp(offre, existant["fin"])
    return None


def ecrire_metachamp(valeur):
    """Ecrit offre.courante sur la boutique."""
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    m = gql(
        "mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m)"
        "{userErrors{field message}}}",
        {"m": [{"ownerId": boutique, "namespace": "offre", "key": "courante",
                "type": "json", "value": json.dumps(valeur, ensure_ascii=False)}]},
    )["data"]["metafieldsSet"]
    if m["userErrors"]:
        raise SystemExit(f"metachamp refuse : {m['userErrors']}")
    print("  metachamp offre.courante ecrit")


def garde_calendrier(cal, maintenant=None):
    """Refuse la pose a la main tant qu'un calendrier court.

    appliquer retire TOUTES les remises CH-OFFRE-* avant de poser la sienne :
    il effacerait les remises programmees du calendrier, qui continuerait
    d'annoncer des offres que plus rien n'applique.
    """
    from calendrier import court_encore

    if court_encore(cal, maintenant or dt.datetime.now().astimezone()):
        raise SystemExit(
            "un calendrier d'offres court : la pose a la main effacerait ses remises programmees. "
            "D'abord `python3 calendrier.py retirer --ecrire`."
        )


def appliquer(offre=None, fin=None, sec=True):
    """Pose l'offre du jour : une remise de commande datee, et le metachamp.

    Idempotent : toute remise CH-OFFRE-* existante est retiree avant la pose,
    donc deux lancements le meme jour laissent exactement une remise. Les
    CH-REMISE-* ne sont jamais touchees.

    Le metachamp porte la MEME date de fin que la remise. C'est ce qui empeche
    le minuteur de mentir, et verif_offres.py --api le controle.
    """
    from shopify import gql
    from calendrier import lire

    garde_calendrier(lire())
    offre = offre or offre_du_jour()
    fin = fin or fin_de_journee().isoformat()
    debut = dt.datetime.now().astimezone().isoformat()
    p = payload_remise(offre, debut, fin)
    valeur = valeur_metachamp(offre, fin)

    anciennes = offres_posees()
    from verif_offres import offre_en_base

    meta_avant = offre_en_base()
    fin_remplacee = fin_a_reporter(json.loads(meta_avant["value"]) if meta_avant else None)
    print(f"offre du jour : {offre['titre']}")
    print(f"  fin         : {fin}")
    print(f"  a retirer   : {[t for _, t, _ in anciennes] or 'aucune'}")
    if sec:
        print("\na blanc. Relancer avec --ecrire pour poser la remise et le metachamp.")
        return None

    for gid, titre, _ in anciennes:
        gql("mutation($id:ID!){discountAutomaticDelete(id:$id){userErrors{message}}}", {"id": gid})
        print(f"  retiree {titre}")

    r = gql(
        "mutation($d:DiscountAutomaticBasicInput!){discountAutomaticBasicCreate(automaticBasicDiscount:$d)"
        "{automaticDiscountNode{id}userErrors{field message}}}",
        {"d": p},
    )
    noeud = r.get("data", {}).get("discountAutomaticBasicCreate") or {}
    if r.get("errors") or noeud.get("userErrors"):
        raise SystemExit(f"pose refusee : {r.get('errors') or noeud.get('userErrors')}")
    print(f"  posee {p['title']}")

    ecrire_metachamp(valeur)
    from barre import marquer

    marquer(offre, fin, fin_remplacee=fin_remplacee)
    return p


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
    elif sys.argv[1:2] == ["appliquer"]:
        # Sans --cle : le creneau du jour, fin a minuit. Avec : l'offre nommee,
        # pour --heures (24 par defaut).
        offre = fin = None
        if "--cle" in sys.argv:
            offre = offre_par_cle(sys.argv[sys.argv.index("--cle") + 1])
            heures = int(sys.argv[sys.argv.index("--heures") + 1]) if "--heures" in sys.argv else 24
            fin = fin_dans(heures).isoformat()
        elif "--heures" in sys.argv:
            raise SystemExit("--heures demande --cle : la duree se pose sur une offre nommee")
        appliquer(offre, fin, sec="--ecrire" not in sys.argv)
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
    elif sys.argv[1:2] == ["metachamp"]:
        from verif_offres import offre_en_base

        meta = offre_en_base()
        if meta is None:
            raise SystemExit("aucun metachamp offre.courante en place, rien a completer")
        nouveau = completer_metachamp(json.loads(meta["value"]))
        if nouveau is None:
            raise SystemExit(f"cle inconnue ou fin absente : {meta['value']}")
        print(json.dumps(nouveau, ensure_ascii=False, indent=1))
        if "--ecrire" in sys.argv:
            ecrire_metachamp(nouveau)
        else:
            print("a blanc. Relancer avec --ecrire.")
    else:
        print(json.dumps(etat_du_jour(), ensure_ascii=False, indent=1))
