#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplit l'entite juridique et les regles de service sur les pages legales et les policies.

Suite de `remplir_variables.py` (2026-09-09, trois variables). Ici entrent les valeurs
etablies le 2026-09-10 par l'extrait RNE de Raji (00_CERVEAU_MERE/01_Constantes_Operateur
paragraphe 1) et les regles de service arretees dans `GMC : fiche de saisie`.

Ce qui reste volontairement en place : `{DELAI_PREPARATION}`, `{DELAI_ACHEMINEMENT}`,
`{DELAI_TOTAL}`. Aucune commande n'a ete livree, donc aucun delai n'est constate, donc
rien ne s'ecrit (gate HALAL et cerveau 01 Merchant Center paragraphe 3).

Deux niveaux de remplacement, dans cet ordre :
  1. FRAGMENTS : des phrases entieres reecrites (bloc d'identite des mentions legales,
     capital social, personne morale, hebergement UE, article 8 des CGV, frais de retour,
     moyens de paiement, mediateur, annulation). Elles portent des jetons ou des
     affirmations fausses que la simple substitution ne corrige pas.
  2. VALEURS : la table jeton -> valeur.

Usage :
    python3 remplir_entite.py            # dry-run : compte les remplacements, ecrit rien
    python3 remplir_entite.py --ecrire   # sauvegarde puis ecrit dans Shopify
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BOUTIQUE = "vzfbgt-k0.myshopify.com"
SAUVEGARDE = Path(__file__).parent / "backup-pages-2026-09-10"

# --- identite litterale : une chaine par donnee, recopiee partout ---------------------
NOM_LONG = "Raji Rahoui, entrepreneur individuel (EI)"
NOM_COURT = "Raji Rahoui (EI)"
ADRESSE = "178 Chemin des Postes, 59120 Loos, France"
SIREN = "109 561 860"
SIRET = "109 561 860 00015"
TVA = "non applicable, article 293 B du CGI"
TEL_AFFICHE = "+33 7 81 23 36 28"
TEL_LIEN = "tel:+33781233628"
EMAIL = "contact@chateliers.com"
HORAIRES = "du lundi au vendredi, de 9 h à 18 h (heure de Paris)"
PAYS_LIVRES = "France métropolitaine"
HEURE_CUTOFF = "12 h"

VALEURS = {
    "{NOM_SOCIETE}": NOM_COURT,
    "{ADRESSE}": ADRESSE,
    "{SIRET}": SIRET,
    "{TVA}": TVA,
    "{TELEPHONE}": TEL_AFFICHE,
    "{DIRECTEUR_PUBLICATION}": "Raji Rahoui",
    "{WEBMASTER}": "Raji Rahoui",
    "{VILLE_RCS}": "Lille",
    "{HORAIRES_SAV}": HORAIRES,
    "{ADRESSE_RETOUR}": f"{NOM_LONG}, {ADRESSE}",
    "{FRAIS_RETOUR}": "pris en charge par Chateliers : le retour est gratuit, sans condition de montant",
    "{PAYS_LIVRES}": PAYS_LIVRES,
    "{HEURE_CUTOFF}": HEURE_CUTOFF,
    "{FRAIS_LIVRAISON}": (
        "La livraison standard est offerte en France métropolitaine, quel que soit le montant "
        "de la commande. Une option « Express » à 10,99 € TTC figure à l'étape de paiement."
    ),
}

# --- fragments : (motif regex, remplacement) appliques avant la table ------------------
FRAGMENTS = [
    # lien tel: doit rester un URI sans espaces
    (r'href="tel:\{TELEPHONE\}"', f'href="{TEL_LIEN}"'),
    # blocs d'identite « Chateliers, édité par » : forme longue
    (r"Chateliers,? édité par \{NOM_SOCIETE\}", f"Chateliers, édité par {NOM_LONG}"),
    # contact et policy Coordonnees : SIREN a cote du SIRET
    (r"SIRET : \{SIRET\}", f"SIREN : {SIREN} - SIRET : {SIRET}"),
    # mentions legales paragraphe 1 : proprietaire, capital, siret, tva, responsable
    (r"<p>Propriétaire : Chateliers, édité par Raji Rahoui, entrepreneur individuel \(EI\) - \{ADRESSE\} - \{TELEPHONE\}</p>\s*"
     r"<p>Capital social : \[[^\]]*\]Numéro Siret : \{SIRET\}Numéro TVA : \{TVA\}</p>\s*"
     r"<p>Responsable publication : \{DIRECTEUR_PUBLICATION\} [–-] contact@chateliers\.com\. Le responsable publication est une personne morale\.</p>",
     f"<p>Propriétaire : Chateliers, édité par {NOM_LONG} - {ADRESSE} - {TEL_AFFICHE}</p>"
     f"<p>SIREN : {SIREN} - SIRET : {SIRET} - Code APE : 47.91A - Immatriculation au Registre national des entreprises (RNE) le 10/09/2026 - TVA intracommunautaire : {TVA}</p>"
     f"<p>Responsable de la publication : Raji Rahoui - {EMAIL}. Le responsable de la publication est une personne physique.</p>"),
    # mentions legales paragraphe 4 : la phrase « hébergé dans l'UE » contredit l'hebergeur declare
    (r"\s*Le site chateliers\.com est hébergé chez un prestataire sur le territoire de l[’']Union [Ee]uropéenne "
     r"conformément aux dispositions du Règlement Général sur la Protection des Données \(RGPD : n° 2016-679\)", ""),
    # CGV article 4 : deux <h2> a jetons deviennent un bloc de coordonnees
    (r"<h2>\{NOM_SOCIETE\}</h2>\s*<h2>\{ADRESSE\}</h2>",
     f"<p>{NOM_LONG}<br>SIREN : {SIREN} - SIRET : {SIRET}<br>{ADRESSE}</p>"),
    # CGV article 5-1 : pas de chiffre invente
    (r"en quantités importantes et comportant plus de \{MAX_ARTICLES_PANIER\}\.",
     "en quantités importantes, manifestement destinées à la revente."),
    # CGV article 5-2 et 5-3 : un seul jeton servait deux sens
    (r"au Vendeur \{DELAI_ANNULATION_JOURS\} au moins avant la date prévue pour l'expédition de la commande",
     "au Vendeur avant l'expédition de la commande"),
    (r"dans un délai maximum de \{DELAI_ANNULATION_JOURS\} à compter", "dans un délai maximum de quatorze jours à compter"),
    (r"ou cas de force majeure \{DELAI_ANNULATION_JOURS\} au moins avant la date prévue pour la fourniture des Produits commandés",
     "ou cas de force majeure tant que la commande n'a pas été expédiée"),
    # CGV article 7 : aucun processeur n'est encore actif, on decrit ce que le checkout affiche
    (r"<p>Par cartes bancaires : Carte Bancaire, Visa, MasterCard, American Express, Maestro</p>\s*<p>\{AUTRES_PAIEMENTS\}</p>",
     "<p>Par carte bancaire ou par tout autre moyen de paiement proposé à l'étape de paiement de la commande.</p>"),
    # CGV article 8 : seul le marche France est ouvert au checkout
    (r"livrés en France métropolitaine et à l[’']international\.", "livrés en France métropolitaine."),
    # CGV article 10 : aligne sur la fiche produit et le JSON-LD (30 jours, retour gratuit)
    (r"seul le prix du ou des Produits achetés et les frais de livraison sont remboursés; les frais de retour restant à la charge du Client\.",
     "le prix du ou des Produits achetés et les frais de livraison sont remboursés ; les frais de retour sont pris en charge par le Vendeur."),
    (r"(<p>Conformément aux dispositions légales en vigueur, le Client dispose d'un délai de quatorze jours[^<]*</p>)(?!<p>Le Vendeur étend)",
     r"\1<p>Le Vendeur étend commercialement ce délai à trente jours à compter de la réception du Produit, aux mêmes conditions : satisfait ou remboursé, retour pris en charge par le Vendeur.</p>"),
    # CGV article 17 : pas de mediateur souscrit, on ne le nomme pas
    (r"<p>Médiateur du site chateliers\.com : \{MEDIATEUR\}\.</p>",
     "<p>Médiateur du site chateliers.com : désignation en cours ; ses coordonnées seront publiées ici dès l'adhésion effective. "
     "Vous pouvez également utiliser la plateforme européenne de règlement en ligne des litiges : "
     "<a href=\"https://ec.europa.eu/consumers/odr/\">https://ec.europa.eu/consumers/odr/</a>.</p>"),
    # retours : le delai de 30 jours affiche sur chaque fiche vit aussi ici
    (r"(<p>Conformément à la réglementation, vous disposez de quatorze \(14\) jours[^<]*</p>)(?!<p>Chateliers étend)",
     r"\1<p>Chateliers étend ce délai à trente (30) jours à compter de la réception : satisfait ou remboursé, aux mêmes conditions.</p>"),
    # livraison : le fuseau se dit par la ville, GMT+1 est faux en été
    (r"\(GMT\+1, heure de Paris\)", "(heure de Paris)"),
]

Q_PAGES = "{ pages(first:50) { nodes { id handle body } } }"
Q_POLICIES = "{ shop { shopPolicies { id type body } } }"
M_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { handle } userErrors { field message } } }"""
M_POLICY = """mutation($p: ShopPolicyInput!) {
  shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"""

JETON = re.compile(r"\{[A-Z][A-Z0-9_]{2,}\}|\[[A-ZÀ-Ü][^\]]{3,80}\]")
ATTENDUS_RESTANTS = {"{DELAI_PREPARATION}", "{DELAI_ACHEMINEMENT}", "{DELAI_TOTAL}"}


def transformer(texte):
    n = 0
    for motif, rempl in FRAGMENTS:
        texte, k = re.subn(motif, rempl, texte)
        n += k
    for jeton, valeur in VALEURS.items():
        n += texte.count(jeton)
        texte = texte.replace(jeton, valeur)
    return texte, n


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == BOUTIQUE, shop
    pages = gql(Q_PAGES)["data"]["pages"]["nodes"]
    policies = gql(Q_POLICIES)["data"]["shop"]["shopPolicies"]
    if ecrire:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1))
        (SAUVEGARDE / "policies.json").write_text(json.dumps(policies, ensure_ascii=False, indent=1))
    total, inattendus = 0, []
    for p in pages:
        corps, n = transformer(p["body"] or "")
        restes = sorted(set(JETON.findall(corps)) - ATTENDUS_RESTANTS)
        if restes:
            inattendus.append((p["handle"], restes))
        if not n:
            continue
        total += n
        print(f"  page   {p['handle']:<24} {n:>3} remplacement(s)   restent : {sorted(set(JETON.findall(corps)))}")
        if ecrire:
            r = gql(M_PAGE, {"id": p["id"], "page": {"body": corps}})
            err = r["data"]["pageUpdate"]["userErrors"]
            assert not err, err
    for pol in policies:
        corps, n = transformer(pol["body"] or "")
        restes = sorted(set(JETON.findall(corps)) - ATTENDUS_RESTANTS)
        if restes:
            inattendus.append((pol["type"], restes))
        if not n:
            continue
        total += n
        print(f"  policy {pol['type']:<24} {n:>3} remplacement(s)   restent : {sorted(set(JETON.findall(corps)))}")
        if ecrire:
            r = gql(M_POLICY, {"p": {"type": pol["type"], "body": corps}})
            err = r["data"]["shopPolicyUpdate"]["userErrors"]
            assert not err, err
    print(f"{total} remplacements {'ecrits' if ecrire else 'a ecrire (dry-run)'}")
    if inattendus:
        print("JETONS INATTENDUS (hors delais) :")
        for h, r in inattendus:
            print(f"  {h} : {r}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
