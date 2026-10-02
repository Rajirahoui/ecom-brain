---
type: journal
title: "Google Ads : journal de pilotage"
niche: arbre-a-chat
created: 2026-10-01
updated: 2026-10-02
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
| 02/10/2026 | Démarches du compte | validation de l'annonceur : détails de l'organisation **vérifiés** ; annonces politiques UE : confirmé ; vérification Dun & Bradstreet : **recommandée, non obligatoire** (la voie classique, déjà faite, suffit), non lancée | Admin, récapitulatif des règles ; aide Google Ads « Tasks required for Advertiser verification » |
| 02/10/2026 | Statut des 7 actions | Achat (principale) « Mauvaise configuration », info-bulle : aucune conversion sur 7 jours, jamais reçu de ping de balise. Ajout au panier « En attente de conversions ». Les 5 autres « Mauvaise configuration ». Lecture : sans campagne ni achat consenti, aucun statut ne peut passer au vert ; il ne prouve ni panne ni marche | Objectifs, Conversions, toutes les actions |
| 02/10/2026 | Pings reçus | Page vue et Fiche produit : dernier ping le 30/09 ; Ajout au panier : actif et optimisé. **L'Achat n'a jamais émis un seul ping** | Diagnostic, suivi avancé des conversions |
| 02/10/2026 | Commandes depuis la pose de l'app (17/09) | une seule : #1002 du 24/09, 49,90 €, sans parcours enregistré par Shopify. Lecture : cliente sans consentement, balise retenue, silence attendu. La preuve reste à faire par la commande test (spec § 6, point 4) | Admin API, `customerJourneySummary` |
| 02/10/2026 | Suivi avancé des conversions | **actif**, posé par l'app : 4 actions diagnostiquées, 1 excellente (Ajout au panier), Début de paiement sans donnée récente, Page vue et Fiche produit sans donnée client (normal à ces étapes). Ciblage par liste de clients désactivé | Diagnostic ; app Google & YouTube, paramètres |
| 02/10/2026 | Consentement côté Google Ads | données de balise sans signal marquées « non consenties » par défaut ; traitement restreint des données désactivé | Gestionnaire de données, paramètres de consentement |
| 02/10/2026 | Produits associés | Merchant Center et Business Manager. **GA4 et Search Console non associés** | Gestionnaire de données |
| 02/10/2026 | GA4 | **absent** : aucun compte Analytics sur le compte Google de l'app (écran « Commencer à mesurer »), aucune balise `G-` sur la page servie, aucun service Analytics dans l'app | analytics.google.com ; HTML de l'accueil ; app, Balises Google |
| 02/10/2026 | Balises de l'app | `AW-18457515678` vers Google Ads 1320372327 ; `GT-TX2CHMQS` vers Merchant Center 5853117380 ; achat câblé sur `AW-18457515678/YIlYCI_Y8_ocEJ6tneFE` et `MC-1X64B1CEF2` ; aucune balise ajoutée à la main | HTML de l'accueil, `webPixelsConfigList` ; app, Balises Google |
| 02/10/2026 | Politique de confidentialité | gabarit Shopify : ne nomme ni Google Ads, ni le suivi avancé (e-mail et téléphone hachés transmis à Google), ni Clarity. Écart avec le cerveau 01 § 6 tant que le suivi avancé reste actif | page servie `/policies/privacy-policy` |
| 02/10/2026 | Lecture côté Shopify | sans UTM, un clic Shopping et un clic organique arrivent tous deux de google.com : Shopify ne les distingue pas. Suffixe d'URL finale à poser à la création de la campagne (tâche 9) | aide Shopify et Google Ads |
| 02/10/2026 | Bandeau de cookies | aucune app tierce (pas de Consentic) : bandeau natif Shopify, région FR-HDF, boutons « Gérer vos préférences », « Accepter », « Refuser ». **Conservé par décision de Raji**, il remplace la procédure Consentic du cerveau 01 § 6 | page servie, `Shopify.customerPrivacy` ; décision de Raji |
| 02/10/2026 | Commande test | Shopify Payments en mode test, carte de test `4242`, herbe à chat 9,90 €, livraison offerte, commande **#1003** (marquée test), confirmation n° I01DQC7IR, après clic sur « Accepter » dans le thème en ligne `Offres 2026-09-30` | page de remerciement |
| 02/10/2026 | **Conversion Achat prouvée** | **un seul** événement `purchase` sur `YIlYCI_Y8_ocEJ6tneFE`, `value=9.9`, `currency_code=EUR`, `oid=13757519593855` (dédoublonnage par numéro de commande), `shopify_event_name=checkout_completed`. Ses 5 appels réseau sont le circuit normal d'un seul événement (même circuit que la page vue). Début de paiement et ajout des infos de paiement partis aussi, 9,90 € EUR | réseau de la page de remerciement, 52 requêtes Google lues |
| 02/10/2026 | Signaux Consent Mode v2 | après « Accepter » : `gcs=G111` et `gcd=13t3t3t2t5l1` sur le paiement (`13v3v3v2v5l1` sur le panier) : stockage pub, stockage mesure, données utilisateur et personnalisation **tous accordés**. Avant le choix, aucune requête Google sur la page de paiement | réseau, pages panier, paiement, remerciement |
| 02/10/2026 | Balise Merchant Center | `gtag/js?id=GT-TX2CHMQS` chargée sur le paiement, aucun envoi vers `MC-1X64B1CEF2` observé. Sans effet sur Google Ads ; à revoir si Merchant Center ne remonte aucune conversion des fiches gratuites | réseau de la page de remerciement |
| 02/10/2026 | Clarity avant consentement | sur la page de paiement, sans aucun choix : 6 envois `clarity.ms/collect`, aucun cookie Clarity (mode sans cookie). Google, lui, reste muet. Le pixel Clarity ne déclare aucune finalité de consentement | réseau ; `webPixelsConfigList` (`privacyPurposes` vide) |
| 02/10/2026 | Aperçu de thème | le Chrome de Raji était épinglé sur l'aperçu `Perf mobile 2026-09-22` (non publié) : bandeau absent sur `/cart` dans cet aperçu. Sortie par `?preview_theme_id=`. Ne pas publier ce thème sans re-tester le bandeau | `Shopify.theme` dans la page |
| 02/10/2026 | Commande test annulée | #1003 annulée par l'API sans remboursement (rien n'a été débité), stock remis à 3, aucun e-mail ; mode test coupé par Raji | Admin API `orderCancel` |
| 02/10/2026 | **GA4 créé** | compte Analytics 410540455, propriété 557161340 renommée « Chateliers », fuseau France, euro ; flux Web « Chateliers » `https://chateliers.com`, ID de mesure **`G-YCNWELWQ92`**, mesures améliorées actives ; conservation 14 mois (événements et utilisateurs) ; e-mails marketing Google tous décochés | analytics.google.com, Administration |
| 02/10/2026 | GA4 sur le site | `G-YCNWELWQ92` ajouté à la main dans l'app Google & YouTube (Balises Google, seule entrée GA4 de l'app) : destinataire des 7 événements, **achat compris**. Contrôle en direct : `page_view` et `view_item` partis vers `region1.google-analytics.com`, 9,90 € EUR, identifiant produit du flux, `gcs=G111` | page servie, `webPixelsConfigList` ; réseau de la fiche herbe à chat |
| 02/10/2026 | GA4 lié à Google Ads | association créée avec 132-037-2327 : publicité personnalisée activée (bornée par Consent Mode), taggage automatique, accès depuis Google Ads ; données sous 24 h. **Aucun événement clé GA4 à importer dans Google Ads** : l'achat y est déjà compté par la balise de l'app. Contrôle à J+1 qu'aucun achat GA4 n'est apparu dans les conversions | GA4, Associations à Google Ads |
| 02/10/2026 | Clarity | app conservée, décision de Raji (ne rien désactiver) : elle transmet le choix du bandeau, cookies `_clck` et `_clsk` après « Accepter ». Avant le choix et après « Refuser » : mode sans consentement de Microsoft, aucun cookie, 4 envois mesurés. Risque résiduel : la CNIL ne dispense pas l'enregistrement de session ; écrit dans la page de confidentialité | sonde profil neuf ; doc Microsoft (consent management) |
| 02/10/2026 | Durée des cookies Google | 13 mois comptés depuis la première visite, sur les balises « Chateliers » (`G-YCNWELWQ92`) et « Shopify Channel App » (`GT-TX2CHMQS`). Mesure après « Accepter » : `_ga_YCNWELWQ92` 395 j ; `_ga` et `_ga_1X64B1CEF2` encore 400 j (propagation, à remesurer) ; `_gcl_au` 90 j ; Clarity `_clck` 365 j, `_clsk` 1 j | Tag Manager ; sonde des cookies |
| 02/10/2026 | Lien « Gérer les cookies » | posé dans le pied de page du thème en ligne (colonnes ordinateur et mobile), rouvre les préférences du bandeau ; prouvé par vrai clic à 390 et 1280 px. Copie de test `201000354175` laissée en place | `lien_cookies.py`, `verif_lien_cookies.py` |
| 02/10/2026 | Page Confidentialité (RGPD) | rubrique « Cookies, mesure d'audience et publicité » publiée (ancre `#cookies`), date au 2 octobre 2026, texte validé par Raji. Coquille du gabarit restante : « France Aux fins » sans point (correction prête dans le script) | `politique_cookies.py` ; page servie |
| 02/10/2026 | Politique Shopify du bandeau et du paiement | **gestion automatique conservée, décision de Raji** : texte générique, ni Google ni Clarity nommés, e-mail recollé « adressecontact ». Écart résiduel assumé | admin, Politiques |
| 02/10/2026 | Non-régression consentement | harnais Google relancé après les changements : avant choix, après Accepter, après Refuser conformes | `verif_consent_google.py` |

## Pilotage

| Date | Jour | Fiche ou campagne | Chiffre déclencheur | Issue | Détail |
|---|---|---|---|---|---|
