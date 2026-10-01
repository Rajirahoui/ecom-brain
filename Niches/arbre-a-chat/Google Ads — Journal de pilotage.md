---
type: journal
title: "Google Ads : journal de pilotage"
niche: arbre-a-chat
created: 2026-10-01
updated: 2026-10-01
tags: [ecom, google-ads, pilotage, arbre-a-chat]
---

# Journal de pilotage Google Ads

Règles de décision : [[Google Ads — Structure compte]] § 5. Une ligne par décision : la date, le chiffre qui l'a déclenchée, l'issue retenue.

## Mise en place

| Date | Relevé | Valeur | Source |
|---|---|---|---|
| 01/10/2026 | Compte Google Ads | 132-037-2327, mode Expert, état actif | interface, vue d'ensemble |
| 01/10/2026 | Bon compte | la page du compte porte `AW-18457515678` et le libellé d'achat `YIlYCI_Y8_ocEJ6tneFE`, aucun autre identifiant de balise | HTML de la page Conversions |
| 01/10/2026 | Campagnes existantes | aucune (pas de Performance Max créée par l'app) | vue d'ensemble |
| 01/10/2026 | Actions de conversion | 7 actions de l'app Google & YouTube, créées le 17/09. Achat seule principale et seule incluse dans les objectifs du compte, valeur réelle de commande, comptage « toutes ». Les 6 autres secondaires | Objectifs, Conversions |
| 01/10/2026 | État des conversions | « Mauvaise configuration » sur l'Achat et 5 autres : aucune donnée jamais reçue. Ajout au panier « En attente de conversions ». Lecture : trafic très faible et balise retenue jusqu'au consentement | info-bulle du statut |
| 01/10/2026 | Application automatique des recommandations | désactivée (0 sur 7, 0 sur 14) | Recommandations |
| 01/10/2026 | Paramètres du compte | actif, fuseau Europe centrale (Paris), taggage automatique activé, aucun mot-clé exclu au niveau du compte | Admin |
| 01/10/2026 | Facturation | non configurée : l'écran d'inscription s'ouvre (France, EUR) | Facturation |
| 01/10/2026 | Merchant Center | 1 compte associé | Outils, produits associés |
| 01/10/2026 | Consent Mode v2 | prouvé sur le site : aucune requête Google ni cookie avant le choix, 11 requêtes `G111` avec `gcd` après Accepter, aucune après Refuser | `build-theme/verif_consent_google.py` |
| 01/10/2026 | Flux des 7 fiches | 7 sur 7 conformes ; les deux ensembles muraux publiés sur le canal Google le 01/10 ; premières images contrôlées (produit seul, aucune personne) | `build-theme/verif_flux_google_ads.py` |
| 01/10/2026 | Budget | 20 € par jour en moyenne, confirmé par Raji (pics jusqu'à deux fois le budget d'un jour acceptés, plafond mensuel 30,4 fois) | décision de Raji |
| 01/10/2026 | TVA | franchise en base confirmée par Raji ; la TVA de 20 % sur la pub ne se récupère pas : 20 € HT par jour = 24 € payés, seuils de la spec § 3 divisés par 1,2 | décision de Raji, aide Google Ads « Taxes dans votre pays » |
| 01/10/2026 | Enveloppe | 400 € HT de dépense, soit 480 € payés, pour débloquer le crédit de bienvenue A (400 €) | décision de Raji |
| 01/10/2026 | Facturation | configurée par Raji : profil Organisation « Raji Rahoui », Visa •••• 9227, post-paiement (paiements automatiques). Aucun mode de paiement secondaire (alerte Google). Paiement de vérification de 10 € en attente | Facturation, récapitulatif et paramètres |
| 01/10/2026 | Crédit de bienvenue | **aucune offre disponible** pour ce compte (Promotions, état OFFERED vide). Lecture : compte créé le 17/09 par l'app Shopify sans facturation à l'inscription. Conséquence : le test s'arrête à 400 € HT (480 € payés), environ 20 jours, sans prolongation | Facturation, Promotions |
| 01/10/2026 | Démarches du compte | 3 recommandées, à faire par Raji : annonces politiques UE (Non), source de financement (Raji Rahoui), validation de l'annonceur (détails de l'organisation) | Admin, récapitulatif des règles |
| 01/10/2026 | Merchant Center | compte « Chateliers » 5853117380 : 77 produits, 77 approuvés, 0 limité, 0 refusé, 0 en examen ; 24 clics gratuits sur 28 jours | Merchant Center, vue d'ensemble |
| 01/10/2026 | Offres des 7 fiches | toutes approuvées et diffusées sur Google, en stock, France, prix identiques à la boutique. Identifiants : parcours pin `shopify_ZZ_15867447705983_58302478745983` ; parcours 3 éléments `shopify_ZZ_15867447640447_58302478680447` ; ensemble noir `shopify_ZZ_15913806037375_58553762251135` ; ensemble bois clair `shopify_ZZ_15913805152639_58553757598079` ; Le Massif `shopify_ZZ_15867385610623_58302018912639` ; arbre 170 cm `shopify_ZZ_15867446821247_58302477205887` ; compact `shopify_ZZ_15867447017855_58302477664639` | Merchant Center, fiches produit |
| 01/10/2026 | Titres du flux | parcours pin « Parcours mural pour chat en pin massif » ; parcours 3 « Parcours mural pour chat en bois, 3 éléments » ; ensembles « Ensemble mural chat 5 pièces, bois foncé et noir / bois clair » ; Massif « Le Massif : arbre à chat, 144 à 180 cm » ; 170 cm « Arbre à chat 170 cm multi-niveaux, sisal » ; compact « Petit arbre à chat compact, 2 configurations » | Merchant Center, fiches produit |
| 01/10/2026 | Qualité de la boutique | « Bonne » ; images et frais de port « Exceptionnels » ; délai de livraison, fenêtre de retour et coût de retour **non renseignés** dans Merchant Center (services d'expédition et de retour sans délais ni politique) | Merchant Center, qualité de la boutique |
| 01/10/2026 | CPC du marché | outil de planification, 39 requêtes : Muraux 0,37 €, Arbres 0,41 € (moyenne des fourchettes) ; requêtes bon marché : petit arbre a chat 0,06 à 0,25 €, escalier mural chat 0,06 à 0,42 €, poteau griffoir chat 0,07 à 0,28 € | `build-theme/kp-2026-10-01.json` |

## Pilotage

| Date | Jour | Fiche ou campagne | Chiffre déclencheur | Issue | Détail |
|---|---|---|---|---|---|
