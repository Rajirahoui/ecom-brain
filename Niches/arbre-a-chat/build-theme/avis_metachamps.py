#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note, le nombre de notes et les avis retenus sur les fiches.

Le theme ne calcule rien : il rend ce que ces trois metachamps portent. Un
produit sans note n'a AUCUN des trois, et le theme n'affiche alors ni etoile ni
section. C'est le comportement voulu, pas un cas d'erreur, et c'est ce qui evite
une ligne d'etoiles vide sur les six produits que nous composons nous memes.

Trois avis au maximum par fiche. Les avis choisis sont ceux qui portent une
photo retenue a la revue a l'oeil, completes au besoin par des avis sans photo :
une photo ecartee parce qu'une personne y apparait ne doit pas faire disparaitre
le texte de l'avis, qui, lui, reste publiable.

Usage : python3 avis_metachamps.py            essai a blanc
        python3 avis_metachamps.py --ecrire   ecrit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
MAX_AVIS = 3
MINI_TEXTE = 45   # en deca, un avis ne dit rien d'utile

# Avis ecartes du RENDU, jamais du comptage : la ventilation continue de les
# porter. Chaque motif a sa raison, et aucune n'est « il est negatif » : les
# trois ci-dessous sont a cinq etoiles.
ECARTES = [
    ("contreplaqué", "parle d'une matiere que la fiche ne revendique plus"),
    ("pas en bois", "parle d'une matiere que la fiche ne revendique plus"),
    ("cubes de carton", "decrit la matiere des poteaux autrement que la fiche"),
    ("ce qu'ils ne vous disent pas", "met en cause la description du vendeur"),
    ("ciseaux", "traduction d'un avis portant sur un autre article"),
    ("tondeuse", "traduction d'un avis portant sur un autre article"),
]


def a_ecarter(texte):
    bas = texte.lower()
    for motif, raison in ECARTES:
        if motif in bas:
            return raison
    return None

M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""
LIRE = "{ products(first:250){nodes{ id handle status }} }"
RELU = """{ products(first:250){nodes{ handle status
  note: metafield(namespace:"fiche", key:"note"){ value }
  avis_n: metafield(namespace:"fiche", key:"avis_n"){ value }
  avis: metafield(namespace:"fiche", key:"avis"){ value } }}}"""


def dernier_releve():
    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve. Lancer avis_collecte.py.")
    return json.loads(fichiers[-1].read_text()), fichiers[-1].name


def main():
    ecrire = "--ecrire" in sys.argv
    releve, nom_releve = dernier_releve()
    urls = json.loads((AVIS / "photos" / "urls.json").read_text())
    produits = {n["handle"]: n for n in gql(LIRE)["data"]["products"]["nodes"]}
    print(f"releve : {nom_releve}")

    # Plusieurs fiches peuvent partager une annonce : les quatre poteaux de
    # rechange, dont les fibres sont des variantes. Leur servir les trois memes
    # avis donnerait quatre pages manifestement recopiees. On decale donc la
    # selection d'une fiche a l'autre : memes avis, ordre different, et chacun
    # reste mot pour mot celui du releve.
    par_ref = {}
    for h, x in releve["produits"].items():
        par_ref.setdefault(x["ref"], []).append(h)

    lot, absents = [], []
    for handle, p in releve["produits"].items():
        n = produits.get(handle)
        if not n:
            absents.append(handle)
            continue
        photos = list(urls.get(handle, {}).values())
        # Les mieux notes d'abord ; les FRANCAIS ensuite, parce qu'un avis
        # ecrit en francais se lit mieux qu'une traduction automatique du
        # fournisseur (« ce qui permet aux voitures de voir a l'interieur »
        # etait le premier avis retenu avant ce tri) ; les plus longs enfin, un
        # texte detaille valant mieux qu'un « parfait » de trois mots.
        retenus, ecartes = [], []
        for a in p["avis"]:
            raison = a_ecarter(a["texte"])
            (ecartes if raison else retenus).append((a, raison))
        for a, raison in ecartes:
            print(f"    ecarte ({raison}) : {a['texte'][:56]}")
        # Ordre : les mieux notes, puis ceux qui DISENT quelque chose (« C'est
        # bon. » et « bon griffoir » ne valent pas une carte), puis les francais
        # devant les traductions automatiques, puis les plus longs. C'est un
        # plancher de longueur, pas un filtre de sentiment : l'avis a 4 etoiles
        # « facile a installer, mais il vacille » passe devant un « super » de
        # trois mots, et c'est voulu.
        classes = sorted((a for a, _ in retenus),
                         key=lambda a: (-a["etoiles"], len(a["texte"]) < MINI_TEXTE,
                                        a["pays"] != "FR", -len(a["texte"])))
        freres = par_ref[p["ref"]]
        if len(freres) > 1 and len(classes) > MAX_AVIS:
            decalage = (freres.index(handle) * MAX_AVIS) % len(classes)
            classes = classes[decalage:] + classes[:decalage]
        # Les photos, elles, ne tournent PAS entre fiches soeurs. Essaye le
        # 18/09 : avec six photos classees 750, 750, 750, 326, 326, 284, faire
        # tourner donne les trois nettes a deux fiches et les trois floues aux
        # deux autres. Quatre fiches qui montrent les memes photos disent la
        # verite, elles partagent une annonce ; deux fiches floues, non. La
        # nettete passe avant la variete.
        choisis = []
        for a in classes[:MAX_AVIS]:
            choisis.append({
                "texte": a["texte"],
                "pays": a["pays"],
                "date": a["date"],
                "etoiles": a["etoiles"],
                "traduit": a["traduit"],
                "photo": photos[len(choisis)] if len(choisis) < len(photos) else "",
            })
        # `photos` garde TOUTES les urls retenues a la revue, pas seulement
        # les trois posees sur les avis affiches : une photo relevee et
        # televersee ne doit pas se perdre parce que le rendu du jour n'a que
        # trois cartes.
        charge = {"releve_le": releve["releve_le"], "ecrits": p["ecrits"],
                  "ventilation": p["ventilation"], "avis": choisis,
                  "photos": photos}
        print(f"  {handle} : {p['note']} sur {p['notes']} notes, "
              f"{len(choisis)} avis, {sum(1 for c in choisis if c['photo'])} photo(s)")
        lot += [
            {"ownerId": n["id"], "namespace": "fiche", "key": "note",
             "type": "number_decimal", "value": str(p["note"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis_n",
             "type": "number_integer", "value": str(p["notes"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis",
             "type": "json", "value": json.dumps(charge, ensure_ascii=False)},
        ]

    if absents:
        print(f"\nhandles du releve absents du catalogue : {absents}")
    print(f"\n{len(lot)} metachamp(s) a ecrire sur {len(lot) // 3} fiche(s)")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    for i in range(0, len(lot), 25):
        r = gql(M_SET, {"m": lot[i:i + 25]})
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
    print("Ecrit.")

    manques = []
    for n in gql(RELU)["data"]["products"]["nodes"]:
        if n["status"] != "ACTIVE":
            continue
        attendu = n["handle"] in releve["produits"]
        porte = bool(n["note"] and n["avis_n"] and n["avis"])
        if attendu != porte:
            manques.append(f"{n['handle']} attendu={attendu} porte={porte}")
        if porte:
            charge = json.loads(n["avis"]["value"])
            if sum(charge["ventilation"].values()) != int(n["avis_n"]["value"]):
                manques.append(f"{n['handle']} ventilation != avis_n")
    print("Relecture :", "conforme" if not manques else f"ECHEC {manques}")
    return 1 if manques else 0


sys.exit(main())
