#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit le delai decompose sur /pages/livraison et sur la policy d'expedition.

Une seule chaine, recopiee au caractere pres aux deux endroits : c'est la regle
d'identite litterale du cerveau 01 (Merchant_Center_et_Flux_Produit paragraphe 3).
La decomposition vient des fenetres fournisseur relevees dans `Sourcing - tableau
produits` (2 a 9 j pour l'arbre 184 depuis la France, 6 a 11 j pour le parcours,
et jusqu'a 25 j pour les lignes chinoises acceptees par l'arbitrage du 30/08),
elargie pour couvrir les lignes jamais ouvertes.

Arbitrage de Raji du 14/09 : ecart assume avec la regle du delai constate, parce
qu'aucune commande n'a ete recue. Plafond de 30 jours du gate HALAL tenu, 20 jours
ouvres valant environ 28 jours calendaires. A remplacer par un delai constate des
la premiere commande reelle livree.

Usage :
    python3 gmc_delais.py            # dry-run
    python3 gmc_delais.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SAUVEGARDE = Path(__file__).parent / "backup-pages-2026-09-14"

ANCIEN_DELAI = (
    "<p>Toutes les commandes sont préparées et expédiées dès que possible, et livrées "
    "<strong>sous 30 jours au plus</strong> à compter de votre paiement.</p>\n"
    "<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>\n"
    "<p>Délai maximum de livraison : <strong>30 jours</strong> à compter du paiement.<br>"
    "Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, "
    "avec son numéro de suivi.</p>"
)

NOUVEAU_DELAI = (
    "<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>\n"
    "<p>Votre commande passe par deux temps, et les deux sont comptés :</p>\n"
    "<p><strong>Préparation</strong> : 1 à 3 jours ouvrés.<br>"
    "<strong>Acheminement</strong> : 3 à 17 jours ouvrés.<br>"
    "<strong>Total</strong> : 4 à 20 jours ouvrés à compter de votre paiement.</p>\n"
    "<p>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, "
    "avec son numéro de suivi.</p>"
)

ANCIEN_FRAIS = (
    "<p>La livraison standard est offerte en France métropolitaine, quel que soit le montant "
    "de la commande. Une option « Express » à 10,99 € TTC figure à l'étape de paiement.</p>"
)

NOUVEAU_FRAIS = (
    "<p>La livraison est offerte en France métropolitaine, quel que soit le montant de la "
    "commande. Aucune autre option de livraison n'est proposée.</p>"
)

REMPLACEMENTS = [(ANCIEN_DELAI, NOUVEAU_DELAI), (ANCIEN_FRAIS, NOUVEAU_FRAIS)]


def corriger(corps, ou):
    for ancien, nouveau in REMPLACEMENTS:
        if ancien not in corps:
            print(f"  ATTENTION {ou} : fragment introuvable, rien change sur ce bloc")
            print(f"    debut cherche : {ancien[:70]}")
            continue
        corps = corps.replace(ancien, nouveau)
        print(f"  OK {ou} : bloc remplace")
    return corps


def main():
    SAUVEGARDE.mkdir(exist_ok=True)

    pages = gql("{ pages(first:30){ nodes{ id handle body } } }")["data"]["pages"]["nodes"]
    livraison = [p for p in pages if p["handle"] == "livraison"][0]
    (SAUVEGARDE / "pages_livraison.html").write_text(livraison["body"], encoding="utf-8")
    neuf_page = corriger(livraison["body"], "/pages/livraison")

    pol = gql("{ shop{ shopPolicies{ type body } } }")["data"]["shop"]["shopPolicies"]
    ship = [p for p in pol if p["type"] == "SHIPPING_POLICY"][0]
    (SAUVEGARDE / "policy_shipping.html").write_text(ship["body"], encoding="utf-8")
    neuf_pol = corriger(ship["body"], "/policies/shipping-policy")

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    r = gql("""mutation($id:ID!,$p:PageUpdateInput!){
                 pageUpdate(id:$id, page:$p){ page{ id } userErrors{ field message } } }""",
            {"id": livraison["id"], "p": {"body": neuf_page}})
    print("pageUpdate :", r["data"]["pageUpdate"]["userErrors"] or "OK")

    r = gql("""mutation($p:ShopPolicyInput!){
                 shopPolicyUpdate(shopPolicy:$p){ shopPolicy{ type } userErrors{ field message } } }""",
            {"p": {"type": "SHIPPING_POLICY", "body": neuf_pol}})
    print("shopPolicyUpdate :", r["data"]["shopPolicyUpdate"]["userErrors"] or "OK")


main()
