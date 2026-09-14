#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit de coherence du 14/09 au soir : ce que les DONNEES (descriptions, metachamps,
pages, policy) disent encore de faux. Vaut pour les deux themes, ces phrases sont
deja fausses sur le live. Decisions de Raji du 14/09 au soir.
  Descriptions (5) : « les deux existent en pack sur la boutique » et variantes,
                     alors que les bundles sont en DRAFT.
  fiche.bandes (5) : « le lot des deux existe a 71,90 EUR » (2 griffoirs muraux) ;
                     « Le guide part dans le carton » (3 arbres) -> a lire en ligne.
  Pages : cgv (2 phrases : le delai n'est pas « indique sur la fiche Produit »),
          cgu (72 heures et fiche produit), questions-frequentes (corps non affiche,
          aligne quand meme : 14 jours -> 14 etendus a 30, fiche produit),
          confidentialite := corps de la policy Shopify PRIVACY_POLICY.
  Policy TERMS_OF_SERVICE : memes 2 phrases que la page cgv (les deux sont identiques).
Chaque substitution affirme son compte, tout l'etat d'avant est sauvegarde dans
backup-gmc-2026-09-14/coherence-donnees-avant.json, et chaque ecriture est relue.
Usage :
    python3 coherence_donnees.py            # dry-run
    python3 coherence_donnees.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

SAUVEGARDE = Path(__file__).parent / "backup-gmc-2026-09-14" / "coherence-donnees-avant.json"
GUIDE_AVANT = "Le guide « Les 7 premiers jours » part dans le carton justement pour que ça n'arrive pas."
GUIDE_APRES = "Le guide « Les 7 premiers jours », à lire en ligne, est là justement pour que ça n'arrive pas."

PRODUITS = {
    "arbre-a-chat-170-cm-multi-niveaux": {
        "description": [("Un griffoir vertical peut le compléter au salon, les deux existent d'ailleurs en pack sur la boutique.",
                         "Un griffoir vertical peut le compléter au salon.")],
        "bandes": [(GUIDE_AVANT, GUIDE_APRES)],
    },
    "griffoir-vertical-42-cm-base-stable": {
        "description": [("Il complète un arbre au salon, les deux existent d'ailleurs en pack.",
                         "Il complète un arbre au salon.")],
    },
    "planche-murale-sisal-lot-de-2": {
        "description": [("Elles se combinent avec le hamac mural en coin sieste, le pack existe sur la boutique.",
                         "Elles se combinent avec le hamac mural en coin sieste.")],
    },
    "parcours-mural-3-elements": {
        "description": [("Il se prolonge d'un <strong>hamac mural</strong> à hauteur de fenêtre, le pack des deux existe sur la boutique.",
                         "Il se prolonge d'un <strong>hamac mural</strong> à hauteur de fenêtre.")],
    },
    "parcours-mural-5-elements": {
        "description": [("Le parcours se prolonge d'un hamac à hauteur de fenêtre : le mur complet existe en pack sur la boutique.",
                         "Le parcours se prolonge d'un hamac à hauteur de fenêtre.")],
    },
    "griffoir-mural-sisal-forme-feuille": {
        "bandes": [("La souris à 34,90 € se combine avec celle-ci, et le lot des deux existe à 71,90 €.",
                    "La souris à 34,90 € se combine avec celle-ci.")],
    },
    "griffoir-mural-sisal-forme-souris": {
        "bandes": [("La feuille est à 44,90 €, celle-ci à 34,90 €, et le lot des deux à 71,90 €.",
                    "La feuille est à 44,90 €, celle-ci à 34,90 €.")],
    },
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": {"bandes": [(GUIDE_AVANT, GUIDE_APRES)]},
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": {"bandes": [(GUIDE_AVANT, GUIDE_APRES)]},
}

CGV = [
    ("Le délai de livraison correspond au délai d'expédition indiqué sur la fiche Produit auquel s'ajoute le délai "
     "de traitement et d'acheminement. Les produits sont livrés dans un délai moyen de ceux affichés sur la page "
     "Politique d'expédition à l'adresse indiquée par le Client",
     "Le délai de livraison est celui publié sur la page Livraison (politique d'expédition) : délai de préparation "
     "puis délai d'acheminement, en jours ouvrés. Les Produits sont livrés à l'adresse indiquée par le Client"),
    ("Les délais applicables sont ceux affichés sur la page Politique d'expédition et sur la fiche de chaque produit.",
     "Les délais applicables sont ceux affichés sur la page Politique d'expédition."),
]
PAGES = {
    "cgv": CGV,
    "cgu": [("Les délais applicables sont ceux affichés sur la page Politique d'expédition et sur la fiche de chaque "
             "produit. Vous recevrez un numéro de tracking lorsque votre colis sera expédié. Si vous ne recevez pas ce "
             "numéro de tracking au bout de 72 heures, n'hésitez pas à nous contacter par mail à l'adresse "
             "contact@chateliers.com. Notre service client vous enverra rapidement votre numéro de tracking.",
             "Les délais applicables sont ceux affichés sur la page Politique d'expédition. Vous recevez un numéro de "
             "suivi lorsque votre colis est expédié, au plus tard 3 jours ouvrés après votre commande, le temps de "
             "préparation publié sur la page Livraison. Si vous ne l'avez pas reçu passé ce délai, écrivez-nous à "
             "contact@chateliers.com : nous vous l'envoyons.")],
    "questions-frequentes": [
        ("Les délais applicables sont ceux affichés sur la page Livraison et sur la fiche de chaque produit.",
         "Les délais applicables sont ceux affichés sur la page Livraison."),
        ("Vous disposez de quatorze (14) jours à compter de la réception pour changer d'avis, sans motif.",
         "Vous disposez de quatorze (14) jours de rétractation légale à compter de la réception, étendus à trente (30) "
         "jours satisfait ou remboursé, sans motif."),
    ],
}

LIRE_PRODUITS = """{ products(first: 60, query: "status:active") { nodes { id handle descriptionHtml
  metafields(first: 40) { nodes { id namespace key type value } } } } }"""
LIRE_PAGES = "{ pages(first: 50) { nodes { id handle body } } }"
LIRE_POLICIES = "{ shop { shopPolicies { type body } } }"
MAJ_PRODUIT = "mutation($input: ProductInput!) { productUpdate(input: $input) { product { id } userErrors { field message } } }"
MAJ_META = "mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { key } userErrors { field message } } }"
MAJ_PAGE = "mutation($id: ID!, $page: PageUpdateInput!) { pageUpdate(id: $id, page: $page) { page { id } userErrors { field message } } }"
MAJ_POLICY = "mutation($p: ShopPolicyInput!) { shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"


def remplacer(texte, avant, apres, attendu=1):
    n = texte.count(avant)
    if n != attendu:
        raise ValueError(f"{avant[:60]!r} : {n} occurrence(s), {attendu} attendue(s)")
    return texte.replace(avant, apres)


def appliquer(texte, paires):
    for avant, apres in paires:
        texte = remplacer(texte, avant, apres)
    return texte


def erreurs(r, cle):
    d = (r.get("data") or {}).get(cle) or {}
    return r.get("errors") or d.get("userErrors")


def main(argv):
    ecrire = "--ecrire" in argv
    produits = {p["handle"]: p for p in gql(LIRE_PRODUITS)["data"]["products"]["nodes"]}
    pages = {p["handle"]: p for p in gql(LIRE_PAGES)["data"]["pages"]["nodes"]}
    policies = {p["type"]: p["body"] for p in gql(LIRE_POLICIES)["data"]["shop"]["shopPolicies"]}

    avant, apres = {"produits": {}, "pages": {}, "policies": {}}, {"produits": {}, "pages": {}, "policies": {}}
    for handle, champs in PRODUITS.items():
        p = produits[handle]
        metas = {m["key"]: m for m in p["metafields"]["nodes"]}
        avant["produits"][handle], apres["produits"][handle] = {}, {}
        for champ, paires in champs.items():
            val = p["descriptionHtml"] if champ == "description" else metas[champ]["value"]
            neuf = appliquer(val, paires)
            if champ != "description":
                json.loads(neuf)  # le metachamp reste un JSON valide
            avant["produits"][handle][champ] = val
            apres["produits"][handle][champ] = neuf
            print(f"  {handle[:34]:34} {champ:12} {len(val):>6} -> {len(neuf):>6}")
    for handle, paires in PAGES.items():
        val = pages[handle]["body"]
        avant["pages"][handle], apres["pages"][handle] = val, appliquer(val, paires)
        print(f"  page {handle:29} {len(val):>6} -> {len(apres['pages'][handle]):>6}")
    avant["pages"]["confidentialite"] = pages["confidentialite"]["body"]
    apres["pages"]["confidentialite"] = policies["PRIVACY_POLICY"]
    print(f"  page {'confidentialite':29} {len(avant['pages']['confidentialite']):>6} -> {len(apres['pages']['confidentialite']):>6} (copie de la policy)")
    avant["policies"]["TERMS_OF_SERVICE"] = policies["TERMS_OF_SERVICE"]
    apres["policies"]["TERMS_OF_SERVICE"] = appliquer(policies["TERMS_OF_SERVICE"], CGV)
    print(f"  policy TERMS_OF_SERVICE          {len(avant['policies']['TERMS_OF_SERVICE']):>6} -> {len(apres['policies']['TERMS_OF_SERVICE']):>6}")
    if apres["pages"]["cgv"] != apres["policies"]["TERMS_OF_SERVICE"]:
        print("  note : page cgv et policy TERMS_OF_SERVICE ne sont pas octet pour octet identiques (elles ne l'etaient pas avant non plus ?"
              f" avant : {'identiques' if avant['pages']['cgv'] == avant['policies']['TERMS_OF_SERVICE'] else 'differentes'})")
    if not ecrire:
        print("\ndry-run : rien ecrit. Relancer avec --ecrire.")
        return 0

    SAUVEGARDE.parent.mkdir(exist_ok=True)
    SAUVEGARDE.write_text(json.dumps(avant, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\netat d'avant sauvegarde dans {SAUVEGARDE.name}")

    for handle, champs in apres["produits"].items():
        p = produits[handle]
        metas = {m["key"]: m for m in p["metafields"]["nodes"]}
        if "description" in champs:
            r = gql(MAJ_PRODUIT, {"input": {"id": p["id"], "descriptionHtml": champs["description"]}})
            if erreurs(r, "productUpdate"):
                print("ERREUR productUpdate", handle, erreurs(r, "productUpdate")); return 1
        if "bandes" in champs:
            r = gql(MAJ_META, {"m": [{"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
                                      "type": metas["bandes"]["type"], "value": champs["bandes"]}]})
            if erreurs(r, "metafieldsSet"):
                print("ERREUR metafieldsSet", handle, erreurs(r, "metafieldsSet")); return 1
    for handle, corps in apres["pages"].items():
        r = gql(MAJ_PAGE, {"id": pages[handle]["id"], "page": {"body": corps}})
        if erreurs(r, "pageUpdate"):
            print("ERREUR pageUpdate", handle, erreurs(r, "pageUpdate")); return 1
    r = gql(MAJ_POLICY, {"p": {"type": "TERMS_OF_SERVICE", "body": apres["policies"]["TERMS_OF_SERVICE"]}})
    if erreurs(r, "shopPolicyUpdate"):
        print("ERREUR shopPolicyUpdate", erreurs(r, "shopPolicyUpdate")); return 1

    # relecture
    produits2 = {p["handle"]: p for p in gql(LIRE_PRODUITS)["data"]["products"]["nodes"]}
    pages2 = {p["handle"]: p["body"] for p in gql(LIRE_PAGES)["data"]["pages"]["nodes"]}
    policies2 = {p["type"]: p["body"] for p in gql(LIRE_POLICIES)["data"]["shop"]["shopPolicies"]}
    ecarts = []
    for handle, champs in apres["produits"].items():
        p = produits2[handle]
        metas = {m["key"]: m["value"] for m in p["metafields"]["nodes"]}
        if "description" in champs and p["descriptionHtml"] != champs["description"]:
            ecarts.append(f"{handle} description")
        if "bandes" in champs and json.loads(metas["bandes"]) != json.loads(champs["bandes"]):
            ecarts.append(f"{handle} bandes")
    for handle, corps in apres["pages"].items():
        if pages2[handle] != corps:
            ecarts.append(f"page {handle}")
    if policies2["TERMS_OF_SERVICE"] != apres["policies"]["TERMS_OF_SERVICE"]:
        ecarts.append("policy TERMS_OF_SERVICE")
    if ecarts:
        print("ARRET : relecture differente pour", ecarts)
        return 1
    print(f"relecture : {sum(len(c) for c in apres['produits'].values())} champs produit, "
          f"{len(apres['pages'])} pages, 1 policy identiques a l'attendu")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
