#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rubrique « Cookies, mesure d'audience et publicité » dans les deux documents
de confidentialite (2026-10-02, texte valide par Raji).

La page du pied de page (/pages/confidentialite) et la politique Shopify affichee
au paiement (/policies/privacy-policy) portent le meme gabarit, qui ne nommait ni
Google Ads, ni le suivi avance des conversions, ni GA4, ni Clarity. Le cerveau 01
(section 6) interdit le suivi avance sans cette information. Durees mesurees sur
le site le 02/10 apres « Accepter » (profil neuf), ou fixees le meme jour dans les
balises Google (13 mois, comptes depuis la premiere visite).

La rubrique se pose juste avant « Vos droits et vos choix », avec l'ancre #cookies
vers laquelle retombe le lien « Gérer les cookies » du pied de page quand le
bandeau n'est pas servi.

La politique du paiement portait en plus « l’adressecontact@chateliers.com »
(espace manquante) : corrigee au passage, la page du pied de page etait juste.

Usage :
    python3 politique_cookies.py            essai a blanc
    python3 politique_cookies.py --ecrire   ecrit les deux documents et les relit
    python3 politique_cookies.py --ecrire --page   la page du pied de page seule
        (la politique du paiement reste en gestion automatique Shopify, decision
        de Raji du 02/10 : l'API la refuse tant que l'automatique est actif)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

PAGE = "gid://shopify/Page/711758840191"
ANCRE = "<h2>Vos droits et vos choix</h2>"
DATE_AVANT = "Dernière mise à jour\xa0: 14 septembre 2026"
DATE_APRES = "Dernière mise à jour\xa0: 2 octobre 2026"

LIGNES = [
    '<h2 id="cookies">Cookies, mesure d\'audience et publicité</h2>',
    "<p>À votre première visite, un bandeau vous propose d'accepter ou de refuser les cookies qui ne sont "
    "pas indispensables. Refuser est aussi simple qu'accepter, et vous pouvez changer d'avis à tout moment "
    "avec le lien « Gérer les cookies » en bas de chaque page. Votre choix est conservé un an.</p>",
    "<p><strong>Toujours actifs.</strong> Shopify, notre plateforme de vente et de paiement, dépose les "
    "cookies nécessaires au panier, au paiement, à la langue, à la devise et à la mémorisation de votre "
    "choix (1 an au plus ; panier : 14 jours).</p>",
    "<p><strong>Avec votre accord seulement.</strong></p>",
    "<p><strong>Statistiques Shopify</strong> (1 an) : visites, pages vues, efficacité de nos actions "
    "marketing.</p>",
    "<p><strong>Google Analytics</strong>, Google Ireland Limited (13 mois au plus, comptés depuis votre "
    "première visite) : mesure d'audience ; données conservées 14 mois.</p>",
    "<p><strong>Google Ads</strong>, Google Ireland Limited (90 jours) : mesurer les ventes issues de nos "
    "annonces, et vous montrer nos annonces sur Google après une visite (publicité personnalisée).</p>",
    "<p><strong>Google Merchant Center</strong>, Google Ireland Limited (13 mois au plus) : mesurer les "
    "visites et les ventes venues de nos fiches produits sur Google.</p>",
    "<p><strong>Microsoft Clarity</strong>, Microsoft Ireland Operations Limited (13 mois au plus) : "
    "comprendre l'usage du site (clics, défilement, pages parcourues) pour l'améliorer ; enregistrements "
    "conservés 30 jours, cartes de chaleur 13 mois.</p>",
    "<p><strong>Suivi avancé des conversions.</strong> Si vous avez accepté et que vous passez commande, "
    "votre e-mail et votre téléphone sont chiffrés dans votre navigateur (hachage SHA-256) avant d'être "
    "transmis à Google, qui s'en sert pour rattacher l'achat à un clic sur l'une de nos annonces.</p>",
    "<p><strong>Avant votre choix ou si vous refusez.</strong> Aucun cookie de mesure ou de publicité "
    "n'est déposé, et Google ne reçoit aucune donnée de navigation. Microsoft Clarity fonctionne dans un "
    "mode limité prévu par Microsoft pour l'Europe : aucun cookie, des données réduites. Votre commande, "
    "elle, est toujours enregistrée pour être traitée.</p>",
    "<p><strong>Transferts hors de l'Union européenne.</strong> Google et Microsoft peuvent traiter ces "
    "données aux États-Unis. Ces transferts sont encadrés par le Data Privacy Framework UE-États-Unis, "
    "auquel les deux sociétés adhèrent, et par les clauses contractuelles types de la Commission "
    "européenne.</p>",
    '<p>Questions et exercice de vos droits : <a href="mailto:contact@chateliers.com">'
    "contact@chateliers.com</a>.</p>",
]
SECTION = "\n  ".join(LIGNES) + "\n  "


CONTACT_COLLE = "à l’adressecontact@chateliers.com"
CONTACT_JUSTE = "à l’adresse contact@chateliers.com"


POINT_MANQUANT = "France Aux fins de la législation"
POINT_JUSTE = "France. Aux fins de la législation"


def corriger_contact(html):
    """Deux coquilles du gabarit Shopify dans le paragraphe Contact : l'espace de
    « l’adressecontact@… » (chaine interdite par interdits.py, politique du
    paiement seulement) et le point apres « France » (les deux documents).
    Rend (html, nombre de corrections)."""
    n = html.count(CONTACT_COLLE) + html.count(POINT_MANQUANT)
    return html.replace(CONTACT_COLLE, CONTACT_JUSTE).replace(POINT_MANQUANT, POINT_JUSTE), n


def inserer(html):
    """Rend (html, statut) : « pose » ou « deja ». ValueError si l'ancre « Vos droits »
    n'est pas unique, si une autre rubrique #cookies existe, ou si la date manque."""
    if 'id="cookies"' in html:
        if html.count(SECTION) == 1 and DATE_APRES in html:
            return html, "deja"
        raise ValueError("une rubrique #cookies differente existe deja")
    if html.count(ANCRE) != 1:
        raise ValueError(f"{html.count(ANCRE)} ancre(s) « Vos droits et vos choix », 1 attendue")
    if html.count(DATE_AVANT) + html.count(DATE_APRES) != 1:
        raise ValueError("ligne « Dernière mise à jour » du 14/09 ou du 02/10 introuvable")
    neuf = html.replace(ANCRE, SECTION + ANCRE).replace(DATE_AVANT, DATE_APRES)
    return neuf, "pose"


LIRE = """query($p: ID!) { page(id: $p) { body } shop { shopPolicies { type body } } }"""
MAJ_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { id } userErrors { field message } } }"""
MAJ_POLITIQUE = """mutation($p: ShopPolicyInput!) {
  shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"""


def lire_docs(gql):
    d = gql(LIRE, {"p": PAGE})["data"]
    pol = next(p["body"] for p in d["shop"]["shopPolicies"] if p["type"] == "PRIVACY_POLICY")
    return {"page /pages/confidentialite": d["page"]["body"], "politique /policies/privacy-policy": pol}


def conforme(relu):
    return relu.count('id="cookies"') == 1 and "Microsoft Clarity" in relu and DATE_APRES in relu


def main():
    from garde_gmc import chaines_fautives
    from shopify import gql

    ecrire = "--ecrire" in sys.argv
    docs = lire_docs(gql)
    if "--page" in sys.argv:
        docs = {nom: html for nom, html in docs.items() if nom.startswith("page")}
    neufs = {}
    for nom, html in docs.items():
        html_corrige, n = corriger_contact(html)
        if n:
            print(f"{nom} : {n} coquille(s) du paragraphe Contact corrigee(s)")
        neuf, statut = inserer(html_corrige)
        if n and statut == "deja":
            statut = "pose"
        fautes = chaines_fautives(neuf)
        if fautes:
            raise SystemExit(f"ARRET garde ({nom}) : {fautes}")
        print(f"{nom} : {statut}")
        if statut == "pose":
            neufs[nom] = neuf
    if not neufs:
        print("Rien a ecrire.")
        return
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    for nom, neuf in neufs.items():
        if nom.startswith("page"):
            r = gql(MAJ_PAGE, {"id": PAGE, "page": {"body": neuf}})["data"]["pageUpdate"]
        else:
            r = gql(MAJ_POLITIQUE, {"p": {"type": "PRIVACY_POLICY", "body": neuf}})["data"]["shopPolicyUpdate"]
        if r["userErrors"]:
            raise SystemExit(f"ARRET ({nom}) : {r['userErrors']}")
    relus = lire_docs(gql)
    ok = all(conforme(relus[nom]) for nom in neufs)
    for nom in neufs:
        exact = relus[nom] == neufs[nom]
        print(f"{nom} : relu {'identique' if exact else 'normalise par Shopify'}, "
              f"{'conforme' if conforme(relus[nom]) else 'ECHEC'}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
