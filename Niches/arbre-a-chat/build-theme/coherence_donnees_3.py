#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rapport GMC transmis par Raji le 14/09 au soir : residus dans les DONNEES.
  Collection arbres-a-chat : « structure bois » alors que l'arbre 184 est en panneau
                              de particules -> « structure bois ou panneau, dite en clair
                              sur chaque fiche ».
  Page livraison, meta description : « ce que nous refusons d'annoncer comme délai tant
                              que nous ne l'avons pas mesuré » -> le delai est publie.
  Parcours 5 elements : « pin massif » sans source -> une ligne « annoncé par le
                              fabricant » dans la liste « Ce que vous recevez » et dans
                              les benefices.
  Page confidentialite : le corps copie ce soir etait le GABARIT Liquid de la policy
                              ({{ phone }}, {% if %}) ; on y met le HTML RENDU de
                              /policies/privacy-policy, avec l'espace manquant avant
                              l'e-mail (« l'adressecontact@ » dans le gabarit Shopify).
Usage :
    python3 coherence_donnees_3.py <corps-rendu-policy.html>            # dry-run
    python3 coherence_donnees_3.py <corps-rendu-policy.html> --ecrire   # applique, sauvegarde, relit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from coherence_donnees import remplacer, erreurs, MAJ_PRODUIT, MAJ_META, MAJ_PAGE  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "coherence-donnees-3-avant.json"
COLLECTION = "arbres-a-chat"
COLL_AVANT = "<strong>structure bois</strong>, bouclette et <strong>sisal naturel</strong>"
COLL_APRES = "structure bois ou panneau, dite en clair sur chaque fiche, bouclette et <strong>sisal naturel</strong>"
META_LIVRAISON_APRES = ("Comment se passe la préparation puis l'acheminement de votre commande, en jours ouvrés, "
                        "avec la livraison offerte en France métropolitaine et le suivi envoyé par e-mail.")
PARCOURS = "parcours-mural-5-elements"
P5_LI_AVANT = "<li>Une maisonnette fermée, en pin massif</li>"
P5_LI_APRES = "<li>Une maisonnette fermée, en pin massif annoncé par le fabricant</li>"
P5_BENEF_AVANT = "Du vrai bois: maisonnette en pin"
P5_BENEF_APRES = "Maisonnette en pin, matière annoncée par le fabricant"
MAJ_COLLECTION = "mutation($input: CollectionInput!) { collectionUpdate(input: $input) { collection { id } userErrors { field message } } }"


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    corps_policy = Path(argv[0]).read_text(encoding="utf-8")
    ecrire = "--ecrire" in argv
    if "{{" in corps_policy or "{%" in corps_policy:
        raise SystemExit("ARRET : le corps fourni contient encore du Liquid")
    corps_policy = remplacer(corps_policy, "l’adressecontact@", "l’adresse contact@", 1) if "l’adressecontact@" in corps_policy else corps_policy

    coll = [c for c in gql('{ collections(first: 20) { nodes { id handle descriptionHtml } } }')["data"]["collections"]["nodes"] if c["handle"] == COLLECTION][0]
    pages = {p["handle"]: p for p in gql('{ pages(first: 50) { nodes { id handle body metafields(first: 10) { nodes { id namespace key type value } } } } }')["data"]["pages"]["nodes"]}
    meta_liv = [m for m in pages["livraison"]["metafields"]["nodes"] if m["key"] == "description_tag"][0]
    p5 = gql('query($h: String!) { productByHandle(handle: $h) { id descriptionHtml metafields(first: 40) { nodes { id namespace key type value } } } }', {"h": PARCOURS})["data"]["productByHandle"]
    benef = [m for m in p5["metafields"]["nodes"] if m["key"] == "benefices"][0]

    avant = {"collection": coll["descriptionHtml"], "meta_livraison": meta_liv["value"], "p5_description": p5["descriptionHtml"],
             "p5_benefices": benef["value"], "page_confidentialite": pages["confidentialite"]["body"]}
    apres = {"collection": remplacer(coll["descriptionHtml"], COLL_AVANT, COLL_APRES),
             "meta_livraison": META_LIVRAISON_APRES,
             "p5_description": remplacer(p5["descriptionHtml"], P5_LI_AVANT, P5_LI_APRES),
             "p5_benefices": remplacer(benef["value"], P5_BENEF_AVANT, P5_BENEF_APRES),
             "page_confidentialite": corps_policy}
    for k in apres:
        print(f"  {k:22} {len(avant[k]):>6} -> {len(apres[k]):>6}")
    if not ecrire:
        print("\ndry-run : rien ecrit. Relancer avec --ecrire.")
        return 0
    SAUVEGARDE.write_text(json.dumps(avant, ensure_ascii=False, indent=1), encoding="utf-8")

    r = gql(MAJ_COLLECTION, {"input": {"id": coll["id"], "descriptionHtml": apres["collection"]}})
    if erreurs(r, "collectionUpdate"): print("ERREUR collectionUpdate", erreurs(r, "collectionUpdate")); return 1
    r = gql(MAJ_META, {"m": [{"ownerId": pages["livraison"]["id"], "namespace": "global", "key": "description_tag", "type": meta_liv["type"], "value": apres["meta_livraison"]},
                             {"ownerId": p5["id"], "namespace": "fiche", "key": "benefices", "type": benef["type"], "value": apres["p5_benefices"]}]})
    if erreurs(r, "metafieldsSet"): print("ERREUR metafieldsSet", erreurs(r, "metafieldsSet")); return 1
    r = gql(MAJ_PRODUIT, {"input": {"id": p5["id"], "descriptionHtml": apres["p5_description"]}})
    if erreurs(r, "productUpdate"): print("ERREUR productUpdate", erreurs(r, "productUpdate")); return 1
    r = gql(MAJ_PAGE, {"id": pages["confidentialite"]["id"], "page": {"body": apres["page_confidentialite"]}})
    if erreurs(r, "pageUpdate"): print("ERREUR pageUpdate", erreurs(r, "pageUpdate")); return 1

    # relecture
    coll2 = [c for c in gql('{ collections(first: 20) { nodes { handle descriptionHtml } } }')["data"]["collections"]["nodes"] if c["handle"] == COLLECTION][0]
    pages2 = {p["handle"]: p for p in gql('{ pages(first: 50) { nodes { handle body metafields(first: 10) { nodes { key value } } } } }')["data"]["pages"]["nodes"]}
    p52 = gql('query($h: String!) { productByHandle(handle: $h) { descriptionHtml metafields(first: 40) { nodes { key value } } } }', {"h": PARCOURS})["data"]["productByHandle"]
    ecarts = []
    if coll2["descriptionHtml"] != apres["collection"]: ecarts.append("collection")
    if [m for m in pages2["livraison"]["metafields"]["nodes"] if m["key"] == "description_tag"][0]["value"] != apres["meta_livraison"]: ecarts.append("meta livraison")
    if p52["descriptionHtml"] != apres["p5_description"]: ecarts.append("p5 description")
    if [m for m in p52["metafields"]["nodes"] if m["key"] == "benefices"][0]["value"] != apres["p5_benefices"]: ecarts.append("p5 benefices")
    conf = pages2["confidentialite"]["body"]
    if "{{" in conf or "{%" in conf or "adressecontact" in conf: ecarts.append("page confidentialite (Liquid ou e-mail colle)")
    if ecarts:
        print("ARRET : relecture inattendue :", ecarts)
        return 1
    print(f"relecture : collection, meta Livraison, parcours 5 (description + benefices) identiques ; page confidentialite {len(conf)} caracteres sans Liquid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
