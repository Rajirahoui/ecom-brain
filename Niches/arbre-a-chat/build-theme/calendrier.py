#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le calendrier des offres : une offre court en permanence, sans planificateur.

Le minuteur disparaissait a chaque echeance parce que rien ne reposait l'offre
suivante (constat du 2026-10-05). Ici on pose d'un coup 30 jours de fenetres de
48 h. Chaque fenetre a sa remise automatique Shopify, programmee aux memes
dates : c'est Shopify qui l'allume et l'eteint, aucune machine ne doit tourner.
Le metachamp offre.calendrier porte les fenetres, et le theme choisit celle qui
court (snippets/ch-offre-index.liquid).

La regle qui tient tout : aucune offre ne se succede a elle-meme. Un decompte
qui repart sur la meme offre est une fausse urgence, le gate la refuse. Deux
offres alternent, donc chaque echeance affichee est vraie.

Le calendrier ne marque aucun produit au registre du barre (barre.py) : dans la
rotation aucun prix n'est barre.

Usage : python3 calendrier.py etat
        python3 calendrier.py poser [--ecrire]     30 jours de plus, a relancer le 1er du mois
        python3 calendrier.py retirer [--ecrire]   retour a la pose a la main
"""
import datetime as dt
import json
import re
import sys
import zoneinfo

sys.path.insert(0, ".")

from offres import PREFIXE, offre_par_cle, valeur_metachamp  # noqa: E402

# Decision Raji du 2026-10-05.
ALTERNANCE = ["vingt-des-deux-cents", "dix-des-cent-vingt"]
HEURES = 48
JOURS = 30
RESERVE = 7  # jours : en dessous, etat sort en 1
PARIS = zoneinfo.ZoneInfo("Europe/Paris")
UTC = dt.timezone.utc
TOLERANCE = 60  # secondes


def _dt(iso):
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))


def _iso(instant):
    """L'heure de Paris avec son decalage : +02:00 l'ete, +01:00 l'hiver."""
    return instant.astimezone(PARIS).isoformat()


def _conscient(instant):
    return instant.astimezone() if instant.tzinfo is None else instant


# ---- fonctions pures ----

def planifier(en_cours, maintenant, cles=ALTERNANCE, heures=HEURES, jours=JOURS):
    """Les fenetres qui couvrent `jours` a partir de maintenant.

    L'offre en cours reste premiere telle quelle : son echeance est deja
    annoncee aux visiteurs, on ne la prolonge ni ne la raccourcit. La suite
    part de sa fin, avec l'offre suivante de l'alternance.

    Les durees se comptent en UTC : ajouter 48 h a une heure de Paris qui
    enjambe le 25 octobre donnerait 49 h reelles.
    """
    if len(set(cles)) < 2:
        raise SystemExit("une seule offre ne peut pas alterner : le decompte repartirait sur elle-meme")
    maintenant = _conscient(maintenant)
    horizon = maintenant + dt.timedelta(days=jours)
    fenetres = []
    if en_cours:
        fenetres.append(dict(en_cours))
        curseur = _dt(en_cours["fin"]).astimezone(UTC)
        i = (cles.index(en_cours["cle"]) + 1) % len(cles) if en_cours["cle"] in cles else 0
    else:
        curseur = maintenant.replace(second=0, microsecond=0).astimezone(UTC)
        i = 0
    while curseur < horizon:
        fin = curseur + dt.timedelta(hours=heures)
        fenetres.append({**valeur_metachamp(offre_par_cle(cles[i]), _iso(fin)), "debut": _iso(curseur)})
        curseur, i = fin, (i + 1) % len(cles)
    return fenetres


def fenetre_en_cours(fenetres, maintenant):
    """La fenetre qui court : debut atteint, fin pas encore. Meme regle que le theme."""
    maintenant = _conscient(maintenant)
    for f in fenetres or []:
        if _dt(f["debut"]) <= maintenant < _dt(f["fin"]):
            return f
    return None


def court_encore(cal, maintenant):
    """Vrai si le calendrier porte une fenetre qui n'est pas finie."""
    maintenant = _conscient(maintenant)
    return any(_dt(f["fin"]) > maintenant for f in (cal or {}).get("fenetres") or [])


def titre_remise(fenetre):
    """CH-OFFRE-<cle>-<jour du debut>. Le prefixe reste celui du moteur d'offres."""
    return f"{PREFIXE}{fenetre['cle']}-{_dt(fenetre['debut']).astimezone(PARIS):%Y%m%d}"


def correspond(fenetre, remise):
    """La remise sert cette fenetre : memes dates a la minute, meme montant, meme seuil."""
    if not remise.get("startsAt") or not remise.get("endsAt"):
        return False
    if remise.get("montant") is None or remise.get("seuil") is None:
        return False
    return (
        abs((_dt(remise["startsAt"]) - _dt(fenetre["debut"])).total_seconds()) < TOLERANCE
        and abs((_dt(remise["endsAt"]) - _dt(fenetre["fin"])).total_seconds()) < TOLERANCE
        and float(remise["montant"]) == float(fenetre["montant"])
        and float(remise["seuil"]) == float(fenetre["seuil"])
    )


def _vivantes(remises):
    return [r for r in remises if r["status"] in ("ACTIVE", "SCHEDULED")]


def a_creer(fenetres, remises, maintenant):
    """Les fenetres non finies qu'aucune remise vivante ne sert."""
    maintenant = _conscient(maintenant)
    vivantes = _vivantes(remises)
    return [f for f in fenetres
            if _dt(f["fin"]) > maintenant and not any(correspond(f, r) for r in vivantes)]


def a_retirer(fenetres, remises):
    """Les remises programmees qui ne servent aucune fenetre. Jamais une active :
    elle s'applique a des paniers en ce moment meme."""
    return [r for r in remises
            if r["status"] == "SCHEDULED" and not any(correspond(f, r) for f in fenetres)]


def depuis_courante(courante, remises, maintenant):
    """L'offre posee a la main (offre.courante) vue comme premiere fenetre.

    Son debut se lit sur la remise active qui la sert. Offre morte ou absente :
    None. Offre vivante sans remise : on s'arrete, elle annonce du vide.
    """
    maintenant = _conscient(maintenant)
    if not courante or not courante.get("fin") or _dt(courante["fin"]) <= maintenant:
        return None
    for r in remises:
        if r["status"] != "ACTIVE" or not r.get("endsAt") or not r.get("startsAt"):
            continue
        if (abs((_dt(r["endsAt"]) - _dt(courante["fin"])).total_seconds()) < TOLERANCE
                and float(r["montant"]) == float(courante["montant"])
                and float(r["seuil"]) == float(courante["seuil"])):
            return {**courante, "debut": _iso(_dt(r["startsAt"]))}
    raise SystemExit("offre.courante annonce une offre qu'aucune remise active ne sert, rien n'est pose")


def controles(cal, remises, maintenant):
    """Ce qui doit etre vrai pour que le minuteur ne mente pas."""
    maintenant = _conscient(maintenant)
    fen = (cal or {}).get("fenetres") or []
    yield "le calendrier porte au moins une fenetre", bool(fen)
    if not fen:
        return
    yield "chaque date porte un decalage horaire", all(
        re.search(r"[+-]\d{2}:\d{2}$", f[k]) for f in fen for k in ("debut", "fin")
    )
    yield "les fenetres se suivent sans trou ni chevauchement", all(
        _dt(a["fin"]) == _dt(b["debut"]) for a, b in zip(fen, fen[1:])
    )
    yield "aucune offre ne se succede a elle-meme", all(
        a["cle"] != b["cle"] for a, b in zip(fen, fen[1:])
    )
    vivantes = _vivantes(remises)
    yield "chaque fenetre en cours ou a venir a sa remise, memes dates, meme montant, meme seuil", all(
        any(correspond(f, r) for r in vivantes) for f in fen if _dt(f["fin"]) > maintenant
    )
    yield "aucune remise active ou programmee hors calendrier", all(
        any(correspond(f, r) for f in fen) for r in vivantes
    )
    yield "une fenetre court en ce moment", fenetre_en_cours(fen, maintenant) is not None


# ---- lecture et ecriture chez Shopify ----

def lire():
    """Le metachamp offre.calendrier, ou None."""
    from shopify import gql

    m = gql('{shop{metafield(namespace:"offre",key:"calendrier"){value}}}')["data"]["shop"]["metafield"]
    return json.loads(m["value"]) if m else None


def remises_offre():
    """Les remises automatiques CH-OFFRE-*, expirees comprises."""
    from shopify import gql

    r = gql(
        "{discountNodes(first:100){pageInfo{hasNextPage}nodes{id discount{"
        "... on DiscountAutomaticBasic{title status startsAt endsAt "
        "minimumRequirement{... on DiscountMinimumSubtotal{greaterThanOrEqualToSubtotal{amount}}}"
        "customerGets{value{... on DiscountAmount{amount{amount}}}}}}}}}"
    )["data"]["discountNodes"]
    if r["pageInfo"]["hasNextPage"]:
        raise SystemExit("plus de 100 remises en base : paginer avant de conclure")
    out = []
    for n in r["nodes"]:
        d = n["discount"] or {}
        if not d.get("title", "").startswith(PREFIXE):
            continue
        seuil = ((d.get("minimumRequirement") or {}).get("greaterThanOrEqualToSubtotal") or {}).get("amount")
        montant = (((d.get("customerGets") or {}).get("value") or {}).get("amount") or {}).get("amount")
        out.append({"id": n["id"], "title": d["title"], "status": d["status"],
                    "startsAt": d["startsAt"], "endsAt": d["endsAt"],
                    "montant": float(montant) if montant is not None else None,
                    "seuil": float(seuil) if seuil is not None else None})
    return out


def _courante():
    from verif_offres import offre_en_base

    m = offre_en_base()
    return json.loads(m["value"]) if m else None


def _retirer_remise(gid):
    from shopify import gql

    r = gql("mutation($id:ID!){discountAutomaticDelete(id:$id){userErrors{message}}}", {"id": gid})
    erreurs = r.get("errors") or r["data"]["discountAutomaticDelete"]["userErrors"]
    if erreurs:
        raise SystemExit(f"retrait refuse pour {gid} : {erreurs}")


def _creer_remise(fenetre):
    from offres import payload_remise
    from shopify import gql

    p = payload_remise(offre_par_cle(fenetre["cle"]), fenetre["debut"], fenetre["fin"])
    p["title"] = titre_remise(fenetre)
    r = gql(
        "mutation($d:DiscountAutomaticBasicInput!){discountAutomaticBasicCreate(automaticBasicDiscount:$d)"
        "{automaticDiscountNode{id}userErrors{field message}}}",
        {"d": p},
    )
    noeud = (r.get("data") or {}).get("discountAutomaticBasicCreate") or {}
    if r.get("errors") or noeud.get("userErrors") or not noeud.get("automaticDiscountNode"):
        raise RuntimeError(f"{p['title']} : {r.get('errors') or noeud.get('userErrors')}")
    return noeud["automaticDiscountNode"]["id"]


def _ecrire(cal):
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    m = gql(
        "mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{field message}}}",
        {"m": [{"ownerId": boutique, "namespace": "offre", "key": "calendrier",
                "type": "json", "value": json.dumps(cal, ensure_ascii=False)}]},
    )["data"]["metafieldsSet"]
    if m["userErrors"]:
        raise SystemExit(f"metachamp refuse : {m['userErrors']}")


def _effacer():
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    r = gql(
        "mutation($m:[MetafieldIdentifierInput!]!){metafieldsDelete(metafields:$m){userErrors{field message}}}",
        {"m": [{"ownerId": boutique, "namespace": "offre", "key": "calendrier"}]},
    )
    erreurs = r.get("errors") or r["data"]["metafieldsDelete"]["userErrors"]
    if erreurs:
        raise SystemExit(f"suppression du metachamp refusee : {erreurs}")


def _plancher():
    """Chaque offre de l'alternance tient-elle x2 sur le pire panier ?"""
    from offres import handles_sains, viabilite_panier
    from plancher import catalogue

    cat = catalogue()
    handles = handles_sains(cat)
    tient = True
    for cle in ALTERNANCE:
        o = offre_par_cle(cle)
        ok, x = viabilite_panier(o, cat, handles)
        print(f"  {'OK ' if ok else 'KO '} plancher x{x:.2f}  {o['titre']}" if x else f"  KO  plancher x?  {o['titre']}")
        tient = tient and ok
    return tient


def _afficher(fenetres, maintenant, marque=None):
    courante = fenetre_en_cours(fenetres, maintenant)
    for f in fenetres:
        signe = ">" if f is courante else " "
        note = f"  {marque[id(f)]}" if marque and id(f) in marque else ""
        print(f"  {signe} {f['debut'][:16]} -> {f['fin'][:16]}  {f['bandeau_court']}{note}")


def poser(sec=True):
    """Pose ou prolonge le calendrier. Relancable : ne cree que ce qui manque."""
    maintenant = dt.datetime.now().astimezone()
    if not _plancher():
        raise SystemExit("une offre de l'alternance casse le plancher x2, rien n'est pose")
    cal, remises = lire(), remises_offre()
    en_cours = fenetre_en_cours((cal or {}).get("fenetres"), maintenant) \
        or depuis_courante(_courante(), remises, maintenant)
    plan = planifier(en_cours, maintenant)
    creer, retirer_ = a_creer(plan, remises, maintenant), a_retirer(plan, remises)
    _afficher(plan, maintenant, {id(f): "a creer" for f in creer})
    print(f"{len(plan)} fenetres, {len(creer)} remises a creer, {len(retirer_)} programmees a retirer")
    if sec:
        print("\na blanc. Relancer avec --ecrire.")
        return plan
    for r in retirer_:
        _retirer_remise(r["id"])
        print(f"  retiree {r['title']}")
    crees = []
    try:
        for f in creer:
            crees.append(_creer_remise(f))
    except Exception as e:  # une serie a moitie posee annoncerait des offres sans remise
        for gid in crees:
            _retirer_remise(gid)
        raise SystemExit(f"pose annulee, {len(crees)} remises de ce lancement retirees, metachamp inchange : {e}")
    print(f"  {len(crees)} remises creees")
    _ecrire({"pose_le": _iso(maintenant), "fenetres": plan})
    print("  metachamp offre.calendrier ecrit")
    return plan


def retirer(sec=True):
    """Retour a la pose a la main. L'offre en cours reste annoncee jusqu'a sa fin."""
    from offres import ecrire_metachamp

    maintenant = dt.datetime.now().astimezone()
    cal = lire()
    if cal is None:
        raise SystemExit("aucun calendrier en place")
    programmees = [r for r in remises_offre() if r["status"] == "SCHEDULED"]
    courante = fenetre_en_cours(cal["fenetres"], maintenant)
    print(f"{len(programmees)} remises programmees a retirer")
    print(f"offre en cours gardee : {courante['titre'] + ', fin ' + courante['fin'] if courante else 'aucune'}")
    if sec:
        print("\na blanc. Relancer avec --ecrire.")
        return
    for r in programmees:
        _retirer_remise(r["id"])
    if courante:
        ecrire_metachamp({k: v for k, v in courante.items() if k != "debut"})
    _effacer()
    print("calendrier retire")


def etat():
    """L'etat reel, et 1 si un controle echoue ou s'il reste moins de RESERVE jours."""
    maintenant = dt.datetime.now().astimezone()
    cal = lire()
    if cal is None:
        print("aucun calendrier en place")
        return 1
    _afficher(cal["fenetres"], maintenant)
    ko = 0
    for nom, ok in controles(cal, remises_offre(), maintenant):
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    ko += 0 if _plancher() else 1
    reste = (_dt(cal["fenetres"][-1]["fin"]) - maintenant) / dt.timedelta(days=1)
    assez = reste >= RESERVE
    print(f"  {'OK ' if assez else 'KO '} il reste {reste:.1f} jours de calendrier (reserve {RESERVE})")
    ko += 0 if assez else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["etat"]:
        raise SystemExit(etat())
    elif a[:1] == ["poser"]:
        poser(sec="--ecrire" not in a)
    elif a[:1] == ["retirer"]:
        retirer(sec="--ecrire" not in a)
    else:
        raise SystemExit(__doc__)
