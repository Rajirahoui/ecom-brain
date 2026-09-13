#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reecrit la fiche jouet : le cadeau n'est plus reserve aux arbres.

Le bloc formules (taches 0-7) offre deja ce jouet sur les paliers pack de
trois familles (arbres, arbres muraux, griffoirs). Sa propre fiche publiait
encore l'inverse en sept endroits : quatre passages releves dans le brief
de la tache 8 (descriptionHtml x2 titres + x2 paragraphes), et trois autres
trouves en relisant la fiche entiere (une ligne de specs, un bloc « Offert »
entier, une reponse de FAQ), plus une puce du metachamp fiche.benefices.
Dix remplacements en tout, sur quatre champs : descriptionHtml,
fiche.bandes, fiche.benefices, global.description_tag (+ seo.description,
qui portait le meme texte).

Ecriture catalogue live, pas un thème d'aperçu : chaque remplacement lit
d'abord la valeur fraiche, verifie que l'ancien texte y est present
EXACTEMENT une fois (aucune variante approchee n'est acceptee), construit
la nouvelle valeur, puis relit apres ecriture pour confirmer l'egalite
stricte avec ce qui etait attendu.

Usage :
    python3 reecrire_jouet.py --verifier   n'ecrit rien, affiche avant/apres
    python3 reecrire_jouet.py --ecrire      ecrit puis revalide
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

JOUET = "jouet-a-macher-a-lherbe-a-chat"

# (champ, ancien, nouveau). L'ordre n'importe pas : les huit ancres sont
# disjointes deux a deux (verifie a la main sur le texte live du 13/09).
REMPLACEMENTS = [
    ("descriptionHtml",
     "<h3>Offert avec votre arbre</h3>",
     "<h3>Offert avec toute formule complète</h3>"),
    ("descriptionHtml",
     "<p>Ce jouet vous est offert pour toute commande d'un arbre à chat. "
     "Son prix seul est son vrai prix : si vous le commandez sans arbre, "
     "il vous est facturé.</p>",
     "<p>Ce jouet vous est offert dès que vous choisissez une formule "
     "complète. Son prix seul est son vrai prix : commandé seul, il vous "
     "est facturé.</p>"),
    ("descriptionHtml",
     "<h3>Offert avec un arbre, facturé seul</h3>",
     "<h3>Offert avec une formule, facturé seul</h3>"),
    # Nuance non listee dans le brief (qui donnait la phrase sans balises) :
    # le live enveloppe « arbre à chat » dans un <strong>. La nouvelle
    # phrase ne reprend plus ce segment, le <strong> disparait avec lui.
    ("descriptionHtml",
     "<p>Pour toute commande d'un <strong>arbre à chat</strong>, ce jouet "
     "est offert. Commandé sans arbre, il est facturé : son prix seul est "
     "son vrai prix.</p>",
     "<p>Dès que vous choisissez une formule complète, ce jouet est "
     "offert. Commandé seul, il est facturé : son prix seul est son vrai "
     "prix.</p>"),
    # Trouves en relisant la fiche entiere (fiche.bandes) : meme reserve
    # aux arbres, hors des quatre passages listes par le brief.
    ("fiche.bandes",
     '"Offert","avec tout arbre à chat"]',
     '"Offert","avec toute formule complète"]'),
    ("fiche.bandes",
     '"titre":"Il part dans le carton de tout arbre à chat, sans rien demander"',
     '"titre":"Il part dans le carton de toute formule complète, sans rien demander"'),
    ("fiche.bandes",
     "il est offert avec chaque arbre du catalogue,",
     "il est offert avec chaque formule complète du catalogue,"),
    ("fiche.bandes",
     "Oui, avec tout arbre à chat du catalogue. Il apparaît dans la liste "
     "du carton sur chaque fiche d'arbre. Commandé seul, il est facturé "
     "4,90 €.",
     "Oui, avec toute formule complète du catalogue. Il apparaît dans la "
     "liste du carton sur chaque fiche concernée. Commandé seul, il est "
     "facturé 4,90 €."),
    # fiche.benefices : puce "Promesse : preuve", meme reserve.
    ("fiche.benefices",
     "Offert avec un arbre",
     "Offert avec toute formule complète"),
    # global.description_tag (le brief demande de le verifier ; identique
    # a seo.description, les deux sont ecrits pour rester synchronises).
    ("global.description_tag",
     "Offert pour toute commande d'un arbre à chat.",
     "Offert dès que vous choisissez une formule complète."),
]

ECRIRE = "--ecrire" in sys.argv


def produit():
    q = """{ products(first:1, query:"handle:%s"){ nodes{
             id descriptionHtml
             seo { description }
             metafields(first:20){ nodes{ id namespace key value } } } } }""" % JOUET
    n = gql(q)["data"]["products"]["nodes"]
    if not n:
        raise SystemExit(f"ARRET : {JOUET} introuvable au catalogue")
    p = n[0]
    mf = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    return p, mf


def valeurs_actuelles(p, mf):
    return {
        "descriptionHtml": p["descriptionHtml"],
        "fiche.bandes": mf["fiche.bandes"]["value"],
        "fiche.benefices": mf["fiche.benefices"]["value"],
        "global.description_tag": mf["global.description_tag"]["value"],
    }


def appliquer(valeurs):
    """Applique les remplacements, un champ a la fois. Chaque ancien texte
    doit apparaitre EXACTEMENT une fois dans la valeur fraiche : zero
    occurrence est une fiche deja changee sous nos pieds ou un texte mal
    recopie (on s'arrete, on ne devine pas), plus d'une est une ancre trop
    courte (on s'arrete aussi)."""
    nouvelles = dict(valeurs)
    rapport = []
    for champ, ancien, nouveau in REMPLACEMENTS:
        n = nouvelles[champ].count(ancien)
        if n != 1:
            raise SystemExit(
                f"ARRET [{champ}] : « {ancien[:70]}... » trouve {n} fois, "
                f"attendu 1. Rien n'est ecrit.")
        nouvelles[champ] = nouvelles[champ].replace(ancien, nouveau, 1)
        rapport.append((champ, ancien, nouveau))
    return nouvelles, rapport


def verifier_structure_bandes(avant, apres):
    """Le remplacement est du texte dans une valeur JSON : on verifie que
    le JSON reste valide et que sa structure (nombre de blocs, type et
    ordre de chacun) est inchangee. Un remplacement qui grignoterait une
    virgule ou une accolade se voit ici, pas seulement au premier rendu
    Liquid casse."""
    a = json.loads(avant)
    b = json.loads(apres)
    assert len(a) == len(b), f"{len(a)} blocs avant, {len(b)} apres"
    assert [x.get("type") for x in a] == [x.get("type") for x in b], \
        "l'ordre ou la nature des blocs a change"


def main():
    p, mf = produit()
    avant = valeurs_actuelles(p, mf)
    apres, rapport = appliquer(avant)
    verifier_structure_bandes(avant["fiche.bandes"], apres["fiche.bandes"])

    print(f"{len(rapport)} remplacement(s) a appliquer sur {JOUET}\n")
    for champ, ancien, nouveau in rapport:
        print(f"[{champ}]")
        print(f"  avant : {ancien}")
        print(f"  apres : {nouveau}\n")

    if not ECRIRE:
        print("(--verifier, rien ecrit)")
        return 0

    m_product = """
    mutation($product: ProductUpdateInput!) {
      productUpdate(product: $product) {
        product { id }
        userErrors { field message }
      }
    }"""
    r = gql(m_product, {"product": {
        "id": p["id"],
        "descriptionHtml": apres["descriptionHtml"],
        "seo": {"description": apres["global.description_tag"]},
    }})
    err = r["data"]["productUpdate"]["userErrors"]
    if err:
        raise SystemExit(f"ERREUR productUpdate : {err}")
    print("descriptionHtml + seo.description ecrits")

    m_mf = """
    mutation($mf: [MetafieldsSetInput!]!) {
      metafieldsSet(metafields: $mf) {
        metafields { namespace key }
        userErrors { field message }
      }
    }"""
    lot = [
        {"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
         "type": "json", "value": apres["fiche.bandes"]},
        {"ownerId": p["id"], "namespace": "fiche", "key": "benefices",
         "type": "multi_line_text_field", "value": apres["fiche.benefices"]},
        {"ownerId": p["id"], "namespace": "global", "key": "description_tag",
         "type": "single_line_text_field", "value": apres["global.description_tag"]},
    ]
    r = gql(m_mf, {"mf": lot})
    err = r["data"]["metafieldsSet"]["userErrors"]
    if err:
        raise SystemExit(f"ERREUR metafieldsSet : {err}")
    print(f"{len(r['data']['metafieldsSet']['metafields'])} metachamp(s) ecrits")

    # Verification post-ecriture : on relit et on exige l'egalite stricte.
    p2, mf2 = produit()
    relu = valeurs_actuelles(p2, mf2)
    for champ in apres:
        assert relu[champ] == apres[champ], f"ECHEC verification post-ecriture : {champ}"
    assert p2["seo"]["description"] == apres["global.description_tag"], \
        "ECHEC verification post-ecriture : seo.description"
    print("\nrelu et verifie : le catalogue live porte exactement le texte attendu")
    return 0


if __name__ == "__main__":
    sys.exit(main())
