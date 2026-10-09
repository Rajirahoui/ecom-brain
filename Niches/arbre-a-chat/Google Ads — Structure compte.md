---
type: spec
title: "Google Ads : structure du compte et première campagne Shopping"
niche: arbre-a-chat
etape: 9 (lancement, acquisition Google payante)
created: 2026-09-30
updated: 2026-10-04
tags: [ecom, google-ads, shopping, lancement, arbre-a-chat]
---

# Spec : la première campagne Google Ads de Chateliers

Première dépense publicitaire de l'usine. Une campagne **Shopping standard en CPC manuel**, sept fiches, 20 € par jour, 400 € sortis de la poche de Raji. Tout ce qui suit a été arbitré avec Raji les 29 et 30/09/2026 à partir de cinq analyses menées le 29/09 : la méthode du cerveau INTENTION, le savoir des formations (wiki et transcripts bruts), l'économie unitaire lue en direct dans Shopify, le marché (Ubersuggest, TrendTrack, idealo, Search Console) et l'état de la régie en 2026.

Ce fichier est la sortie prévue par `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google` § 10. Il porte les règles de décision **écrites avant la première dépense**. Le pilotage jour par jour vivra dans `Google Ads — Journal de pilotage`, ouvert dès la mise en place (relevés du compte), puis daté à J0 le jour de l'activation.

---

## 1. Ce que le test doit dire

Ce n'est pas un test de rentabilité, c'est un **test au point mort** : la marge nette visée par le vault (45 % après acquisition) n'est tenable par aucun produit à 1 % de conversion. On achète des lignes de données, à perte bornée d'avance.

Quatre questions, dans cet ordre :

1. **Le marché clique-t-il à nos prix ?** Sur Shopping le prix s'affiche à côté des concurrents. Taux de clic par produit, lu contre le repère de 1 %.
2. **Quels produits convertissent**, et à quel coût par vente.
3. **Quelles requêtes** amènent les ventes (rapport des termes de recherche).
4. **Quel CPC réel** le marché impose sur nos fiches.

Si les arbres ne prennent pas de clics, la réponse porte sur le prix, pas sur la campagne. C'est prévu : c'est la raison pour laquelle les muraux, mieux placés, passent en priorité.

## 2. Décisions arbitrées

| # | Décision | Motif |
|---|---|---|
| 1 | **Shopping standard**, pas Search, pas Performance Max | Toutes les sources convergent. Décision de canal du 24/08 (« Shopping + SEO, pas Search générique »). PMax sans historique apprend sur du bruit et retire la main sur les produits et les requêtes |
| 2 | **CPC manuel**, enchère par produit | La granularité : une enchère par fiche est la seule façon de rendre la segmentation effective (`Pilotage_Encheres_et_Coupe` § 2) |
| 3 | **20 € par jour**, une seule campagne | Règle des 50 clics par jour × CPC de 0,45 € ≈ 22 €. Plancher des formations 15 € |
| 4 | **Enveloppe : 400 € de dépense HT affichée par Google Ads, soit 480 € réellement payés** (TVA de 20 % non récupérable en franchise), offre de crédit Google A (400 € HT dépensés = 400 € offerts) si le compte y est éligible | Choix de Raji du 29/09, précisé le 01/10 après la découverte de la TVA sur la pub. Avec le crédit : 40 jours de test pour 480 € sortis de poche. Sans crédit : 20 jours et arrêt à 400 € HT |
| 5 | **Sept fiches** : quatre muraux, trois arbres. Tout le reste du catalogue exclu | Choix de Raji du 29/09, fiches regardées une par une |
| 6 | **Les sol-plafond (252 cm vert et brun, 256 cm beige) et le 184 cm hors lancement** | Même objet vendu par le fabricant sur Amazon FR à 106,99 € et 139,99 € (sol-plafond), 109,99 € (184 cm) : 80 à 100 € sous nos prix du 01/10. Repris en phase 2 si les arbres convertissent à notre prix. Choix de Raji du 30/09 |
| 7 | **Lancement sans SHIP GATE 5/5**, risque assumé | Décision de Raji du 29/09, voir § 9 |
| 8 | **Pilotage dans la session Google de Raji** : extension Playwright de son Chrome habituel, Chrome debug sur profil dédié en secours | Je règle, Raji valide avant chaque enregistrement. La campagne se crée **en pause**, Raji l'active. Chrome refuse le port de debug sur le profil par défaut : le debug imposerait de se reconnecter à Google dans un profil neuf, l'extension non |
| 9 | La campagne se monte **dans Google Ads**, pas dans l'app Shopify | L'app Google & YouTube ne sait créer que du Performance Max |

## 3. Les sept fiches

Marge nette = encaissé − coût fournisseur − frais de paiement mesurés (1,5 % + 0,25 €) − provision retours estimée (5 % du coût plus un port retour forfaitaire : 15 € mural, 30 € arbre). **Encaissé = prix − la plus forte remise de commande que la rotation du jour peut accorder à cette seule fiche** (10 € dès 120 €, 20 € dès 200 €, 35 € dès 300 €, `build-theme/offres.py`) : le plafond de CPC reste sûr quel que soit le jour. TVA : franchise en base, confirmée par Raji le 01/10 (aucune TVA sur les ventes, la commande #1002 le montre). Conséquence côté publicité : **la TVA de 20 % sur la dépense Google Ads ne se récupère pas**, chaque euro de pub coûte 1,20 €. Les seuils ci-dessous sont donc exprimés en **dépense HT, celle qu'affiche Google Ads** : plafond de CPC = marge × 1 % ÷ 1,2 ; coupe = 2 × marge ÷ 1,2 ; ROAS de point mort = encaissé ÷ marge × 1,2 (valeur de commande reçue par Google rapportée à la dépense HT qui consomme toute la marge). Arrondis prudents : plafond et coupe vers le bas, ROAS vers le haut. Coûts = `unitCost` Shopify relevé le 29/09. Prix relevés le 01/10 à 14 h, après l'annulation de la hausse du matin : ceux du 29/09, sauf les deux ensembles muraux passés de 149 € à 153 €. Calcul et tests : `build-theme/google_ads_catalogue.py`.

| Groupe | Fiche | Prix | Remise max | Coût | **Marge nette** | ROAS point mort (HT) | CPC plafond (HT) | Coupe (dépense HT) |
|---|---|---|---|---|---|---|---|---|
| Muraux | [Parcours mural pin 5 éléments](https://chateliers.com/products/parcours-mural-5-elements) | 149,00 | 10 | 31,30 | **103,05** | 1,62 | 0,85 | 171 € |
| Muraux | [Parcours mural 3 éléments](https://chateliers.com/products/parcours-mural-3-elements) | 119,00 | 0 | 32,11 | **82,50** | 1,74 | 0,68 | 137 € |
| Muraux | [Ensemble mural 5 pièces, noir](https://chateliers.com/products/ensemble-mural-chat-5-pieces-noir) | 153,00 | 10 | 67,69 | **68,78** | 2,50 | 0,57 | 114 € |
| Muraux | [Ensemble mural 5 pièces, bois clair](https://chateliers.com/products/ensemble-mural-chat-5-pieces-bois-clair) | 153,00 | 10 | 67,69 | **68,78** | 2,50 | 0,57 | 114 € |
| Arbres | [Le Massif](https://chateliers.com/products/le-massif) | 229,00 | 20 | 97,33 | **101,92** | 2,47 | 0,84 | 169 € |
| Arbres | [Arbre 170 cm multi-niveaux](https://chateliers.com/products/arbre-a-chat-170-cm-multi-niveaux) | 199,00 | 10 | 65,60 | **115,54** | 1,97 | 0,96 | 192 € |
| Arbres | [Petit arbre compact](https://chateliers.com/products/arbre-a-chat-compact-2-configurations) | 129,00 | 10 | 40,84 | **72,58** | 1,97 | 0,60 | 120 € |

- **CPC plafond** = marge × 1 % ÷ 1,2 : le clic HT le plus cher qui laisse la vente à zéro si une visite sur cent achète, TVA de la pub comprise. On n'enchérit jamais au-dessus.
- Les marges sont calculées sur **le produit seul**, remise de commande du pire jour déduite. La remise automatique (2e article à −50 %) et le jouet ajouté à la main dans les formules pack (1,92 €) ne sont pas dedans.
- Aucun jumeau Amazon identifié pour ces sept fiches. Pour Le Massif, le jumeau n'a pas été trouvé, sans preuve qu'il n'existe pas (`Sourcing — tableau produits` l. 283). Le parcours 3 éléments est assemblé par nous.

### Identifiants

| Fiche | Produit Shopify | Variante | SKU |
|---|---|---|---|
| Parcours pin 5 éléments | 15867447705983 | 58302478745983 | CHAT-M2-PARCOURS5 |
| Parcours 3 éléments | 15867447640447 | 58302478680447 | CHAT-M1-PARCOURS3 |
| Ensemble noir | 15913806037375 | 58553762251135 | CHAT-M4-MURAL5-NOIR |
| Ensemble bois clair | 15913805152639 | 58553757598079 | CHAT-M4-MURAL5-CLAIR |
| Le Massif | 15867385610623 | 58302018912639 | CHAT-MASSIF-01 |
| Arbre 170 cm | 15867446821247 | 58302477205887 | CHAT-A2-170 |
| Compact | 15867447017855 | 58302477664639 | CHAT-A4-COMPACT |

L'identifiant d'offre Merchant Center (forme `shopify_<pays>_<produit>_<variante>`) se relève dans Merchant Center avant de construire les groupes de produits. On ne le devine pas.

### Exclus, et pourquoi

| Fiches | Motif |
|---|---|
| Griffoirs, hamac, planches, cactus, poteaux, herbe, jouet | marge de 7 à 46 € : le CPC du marché (0,29 à 0,89 €) mange la vente |
| Nid fermé 99 € | +11 € seulement à 51 € de coût d'acquisition |
| Sol-plafond 5 niveaux | 2 unités en stock |
| 184 cm, sol-plafond 252 et 256 cm | jumeau fabricant sur Amazon FR, 80 à 100 € moins cher (décision 6) |

## 4. Réglages de la campagne

| Réglage | Valeur | Source |
|---|---|---|
| Nom | `Shopping FR · Test 1 · Muraux et Arbres` | |
| Objectif | Ventes | La Meute leçon 8, Yassfox 2025 |
| Type | Shopping standard (refuser la bascule PMax proposée) | idem, `support.google.com/google-ads/answer/3455481` |
| Compte Merchant Center | `MC-1X64B1CEF2`, pays de vente France | tag relevé sur chateliers.com le 29/09 |
| Conversion d'optimisation | **Achat seule** en conversion principale | § 6 |
| Enchère | CPC manuel, sans CPC optimisé (supprimé en Shopping depuis 2023) | décision 2 |
| Budget | 20 € par jour | décision 3 |
| Priorité | Faible | une seule campagne Shopping |
| Réseaux | Réseau de Recherche seul, **partenaires décochés** | données propres pour le test 1 |
| Produits locaux | désactivé | pure vente en ligne |
| Zones | France, option **Présence** | seul pays déclaré dans les politiques depuis le 14/09 |
| Langue | français | |
| Calendrier | début à l'activation par Raji, sans date de fin ni plages horaires | |
| Annonces à caractère politique (UE) | Non | |

### Enchères de départ

- **Départ : le CPC moyen de l'outil de planification du moteur**, soit (bas + haut) / 2 sur les requêtes du groupe, jamais la borne basse (sinon aucune diffusion). Relevé à faire dans le compte avant de poser l'enchère, daté ici.
- Requêtes de mesure. Muraux : `arbre a chat mural`, `parcours mural chat`, `etagere murale chat`, `arbre a chat mur`. Arbres : `arbre a chat`, `grand arbre a chat`, `petit arbre a chat`, `arbre a chat maine coon`, `arbre a chat solide`.
- **Repère sans relevé : 0,45 € partout.** Ubersuggest au 29/09 : 0,34 à 0,47 € sur le mural, 0,39 à 0,78 € sur les arbres (un seul CPC par requête, sans fourchette).
- Borne : l'enchère de départ se ramène sous le **CPC plafond** du § 3 si le relevé le dépasse.

| Relevé de l'outil de planification (à remplir le jour J) | Bas | Haut | Moyenne retenue |
|---|---|---|---|
| Muraux (relevé du 01/10) | 0,095 | 0,65 | **0,37** |
| Arbres (relevé du 01/10) | 0,096 | 0,73 | **0,41** |

Relevé brut, 39 requêtes, France, réseau Google, sept. 2025 à août 2026 : `build-theme/kp-2026-10-01.json`. Enchères de départ qui en découlent, toutes sous leur plafond : **0,37 €** sur les quatre muraux, **0,41 €** sur Le Massif, l'arbre 170 cm et le compact. Sous réserve de la réanalyse demandée par Raji le 01/10, avant la création de la campagne.

### Groupes de produits

```
Tous les produits
├── ID parcours pin 5 éléments        départ · plafond 0,85
├── ID parcours 3 éléments            départ · plafond 0,68
├── ID ensemble noir                  départ · plafond 0,57
├── ID ensemble bois clair            départ · plafond 0,57
├── ID Le Massif                      départ · plafond 0,84
├── ID arbre 170 cm                   départ · plafond 0,96
├── ID compact                        départ · plafond 0,60
└── Tout le reste                     EXCLU
```

Subdivision par identifiant d'article, un nœud par fiche : c'est ce qui permet d'enchérir, de couper ou d'isoler une fiche sans toucher aux autres.

### Mots-clés exclus au jour 1

Seulement les évidents. Correspondance large négative par mot seul sauf mention. Les marques spécialistes (petrebels, lucybalu, rhr, katzimini, feandrea, trixie, zolux, songmics…) **ne sont pas exclues au jour 1** : elles se tranchent à J7 sur le rapport des termes de recherche.

| Famille | Termes |
|---|---|
| Fabrication | fabriquer, fabrication, construire, construction, "fait maison", "soi meme", tuto, tutoriel, diy, patron, palette, bricolage, macrame |
| Gratuité, occasion | gratuit, gratuitement, occasion, leboncoin, vinted, "seconde main", reconditionne |
| Autres animaux | chien, chiens, lapin, rongeur, hamster, furet, oiseau, perroquet |
| Informationnel | notice, "mode d emploi", "c est quoi", pourquoi, coloriage, "mot fleche" |
| Enseignes discount | gifi, action, lidl, aldi, "b&m", bm, noz, stokomani, centrakor, "foir fouille" |
| Places de marché | amazon, aliexpress, temu, cdiscount, wish, shein |
| Hors catalogue | carton, exterieur, xxl, geant, "sur mesure", litiere, radiateur, velux, voiture, noel, sapin, sticker |
| Prix | "pas cher", "pas chere", destockage, discount |
| Hors zone | belgique, suisse, canada, quebec |

Motif des enseignes discount : la Search Console (01-27/09) montre que ceux qui tapent `arbre a chat gifi` ou `lidl` cherchent un produit à 29 €. Motif des places de marché : `Structures_Campagnes_Google` § 3, l'internaute veut la place de marché. Les formations conseillent de laisser vivre ces variantes quelques jours ; le vault tranche contre, parce que notre écart de prix avec Amazon est le risque principal de ce test.

## 5. Règles de décision, écrites avant la première dépense

Toutes les valeurs sont des **valeurs de passage** au sens du vault : elles se remplacent par nos propres chiffres dès que ce test aura tourné.

### La fenêtre d'observation

- **J0** = jour d'activation par Raji. Il s'écrit au journal avec la date de fin.
- **J0 à J7 : on ne touche à rien.** Ni budget, ni exclusion de produit, ni annonce. Une seule intervention ouverte : si une fiche n'a **aucune impression à J3**, son enchère monte de **0,10 €** (sans dépasser son plafond).
- **Fin de fenêtre : 400 € HT dépensés**, soit 480 € payés (≈ J20 à 20 € HT par jour, 24 € payés). Si le crédit Google est versé, prolongation jusqu'à 800 € de dépense totale (≈ J40), sans rien sortir de plus.
- Toute modification structurelle (budget, mode d'enchère, ciblage) rouvre la fenêtre et se redate au journal.

### Les trois verrous avant de couper une fiche

Les trois doivent être ouverts (`Pilotage_Encheres_et_Coupe` § 4, règle arbitrée le 23/08) :

1. 7 jours de diffusion au moins.
2. 100 clics au moins sur la fiche.
3. **Dépense ≥ 2× sa marge nette, zéro vente** (colonne « Coupe » du § 3, déjà convertie en dépense HT affichée : 2 × marge ÷ 1,2).

Avant toute lecture : trier les fiches par clics décroissants. Une fiche sous 100 clics ne se juge pas.

### Les issues

| Situation lue sur une fiche | Issue |
|---|---|
| Les trois verrous ouverts, zéro vente, page vérifiée conforme | **Couper** : la fiche sort du groupe (nœud exclu) |
| Vend, mais ROAS sous son point mort | **Baisser l'enchère de 0,05 € et prolonger**, nouvelle date de fin au journal |
| Vend au-dessus du point mort, dépense peu | **Monter l'enchère de 0,05 €**, sans dépasser le plafond |
| Fenêtre pas close, rendement sous le point mort | **Laisser tourner**, c'était prévu au budget |
| 3 ventes au moins et ROAS ≥ 1,5× son point mort | **Isoler** : campagne dédiée, et exclusion de la mère **le même jour**. Aucune hausse de budget avant cet isolement |

Règle globale : **400 € HT dépensés, zéro vente sur les sept fiches → arrêt de la campagne.** À ce stade (≈ 880 clics), le défaut se cherche dans l'offre, le prix ou la page, pas dans la campagne. L'écart s'impute par écrit, avant ou après le clic (`Structures_Campagnes_Google` § 8), et part aux cerveaux concernés.

### Ce qu'on ne fait pas pendant le test

- **Aucune modification des sept fiches** (première image, titre, prix) pendant la diffusion : un changement brusque côté Merchant Center est un motif de suspension (`Pilotage_Encheres_et_Coupe` § 5, règle trois).
- Aucune hausse de budget tant qu'aucune fiche n'est isolée.
- Aucune recommandation de la régie appliquée, et **l'application automatique des recommandations désactivée** dans le compte.
- Aucune campagne Performance Max en parallèle. Le Search mural tourne à côté du Shopping depuis la dérogation de Raji du 04/10/2026 (§ 8), avec son propre suffixe d'URL.

### Rythme de lecture

| Quand | Quoi |
|---|---|
| J1 à J3 | impressions par fiche. Zéro partout : enchère sous le marché, produit bloqué dans Merchant Center, ou compte bridé (validation annonceur) |
| J7 | première lecture : clics, coût, impressions, CTR (repère 1 %), CPC moyen, conversions, valeur de conversion. Rapport des termes : négatifs ajoutés, marques spécialistes tranchées |
| Puis chaque semaine | termes de recherche, verrous de coupe, entonnoir Shopify (repères : 8 à 10 % d'ajout au panier, 2 % de conversion) |
| Chaque décision | une ligne datée au journal : chiffre déclencheur, issue retenue |

## 6. Mesure

État relevé sur la page servie le 29/09 : l'app Google & YouTube a posé la balise `AW-18457515678` (et `GT-TX2CHMQS`) par les événements client Shopify, avec **sept** conversions câblées : `purchase`, `add_to_cart`, `begin_checkout`, `add_payment_info`, `view_item`, `page_view`, `search`. Bandeau de consentement : celui de Shopify (API Customer Privacy), retenu le 02/10 à la place de l'application Consentic prévue par le cerveau (décision de Raji).

Exigences, toutes vérifiées **avant** l'activation :

1. **Une seule conversion principale : l'Achat de l'app** (`AW-18457515678/YIlYCI_Y8_ocEJ6tneFE`). Les six autres passent en secondaire. Tout autre achat (import GA4, action créée à la main, remontée serveur « Checkout completed ») est soit dédupliqué par Google, soit passé en secondaire. Une vente comptée deux fois fausse toutes les décisions du § 5.
2. **Valeur = montant réel de la commande, en EUR.**
3. **Consent Mode v2 prouvé sur le site**, pas supposé : avant tout choix, aucun cookie publicitaire (`_gcl_au`) et les requêtes Google portent l'état refusé ; après acceptation, l'état accordé. Refuser reste aussi simple qu'accepter (bouton visible, décision de Raji du 22/08).
4. **Une commande test réelle, observée au réseau.** Google Ads ne rapporte que les ventes issues d'une interaction avec une annonce : la commande #1002 (organique) n'y apparaîtra jamais, et un compteur de conversions à zéro ne prouve rien. La preuve est donc directe : pendant un achat réel (cookies acceptés), la requête de conversion Achat (`YIlYCI_Y8_ocEJ6tneFE`) part **une seule fois**, avec la valeur de la commande et la devise EUR. La commande est ensuite remboursée.
5. Lecture sur le chiffre d'affaires Shopify, pas sur le ROAS de la régie. Un nombre de ventes à virgule est une attribution fractionnaire, pas un doublon.

## 7. Préalables, dans l'ordre

| # | Préalable | Qui | Bloque quoi |
|---|---|---|---|
| 1 | Accès navigateur à la session Google de Raji : extension Playwright de son Chrome habituel (un clic sur l'icône au moment de la connexion), ou à défaut Raji clique et je guide | Raji | tout le reste |
| 2 | **Audit du compte Ads** : mode Expert (pas Intelligent), pays France, EUR, fuseau Paris ; aucune campagne existante (une PMax créée par l'app se met en pause) ; application automatique des recommandations désactivée | moi, Raji valide | la création de campagne |
| 3 | **Facturation** : carte bancaire physique, plus un prélèvement sur RIB si possible, validé par micro-virement | Raji | la diffusion |
| 4 | **Validation de l'annonceur** : extrait RNE et pièce d'identité, au nom exact de l'entité (Raji Rahoui EI, SIREN 109 561 860), identique au profil de paiement et au site | Raji | diffusion bridée tant qu'elle n'est pas faite |
| 5 | **Crédit nouvel annonceur** : vérifier dans Facturation, Promotions, si l'offre A (400 € / 400 €) est applicable à ce compte | moi | le calcul de l'enveloppe (§ 5) |
| 6 | Mesure : les cinq exigences du § 6 | moi | l'activation |
| 7 | **Merchant Center** : publier les deux ensembles muraux sur le canal Google & YouTube, contrôler les 75 offres (48 variantes de poteaux ajoutées le 27/09), confirmer les sept offres approuvées | moi | les groupes de produits |
| 8 | Attente d'approbation des deux ensembles (48 à 72 h au premier envoi), puis 24 h après liaison des comptes | | l'activation |
| 9 | Relevé du CPC dans l'outil de planification, reporté au § 4 | moi | les enchères |
| 10 | Campagne créée **en pause**, relue par Raji | moi, puis Raji | |
| 11 | `Google Ads — Journal de pilotage` daté à J0 : date de fin, enveloppe, crédit | moi | |
| 12 | **Activation** | Raji | |

## 8. Hors périmètre du test 1

| Sujet | Quand on y revient |
|---|---|
| Search sur le mural, en exact (`[parcours mural chat]`, `[arbre a chat mural]`, `[etagere murale chat]`) | **avancé au 04/10/2026 (J1) par décision de Raji** : le flux Shopping ne capte pas `arbre a chat mural`. Campagne `Search FR · Test 1 · Muraux`, 5 € par jour dans la même enveloppe de 400 € HT, trois groupes en exact : [[Annonces Google Ads]] |
| Search générique `arbre a chat` | prévu « non » (acheteurs au prix, chezchat a coupé après 19 mois). **Décision contraire de Raji le 04/10/2026** : ajouté en exact dans la campagne Search, avec `design`, `bois`, `grand`, pour lire si le marché clique à nos prix ; `xxl` et `geant` restent exclus. Détail : [[Annonces Google Ads]] |
| Search sur la marque | quand « chateliers » aura son propre volume |
| Performance Max | 15 conversions en 30 jours au minimum (plancher de la régie pour un ROAS cible), et un taux d'impression Search de 80 à 95 % selon le vault |
| 184 cm, sol-plafond 252 et 256 cm | phase 2, si les arbres convertissent à notre prix |
| Réécriture des titres de flux (le libellé recherché en tête : « Le Massif · arbre à chat ») | hors test, jamais pendant une diffusion |
| Prix barré du cactus base verte (= son coût d'achat, lisible dans le code public) | à corriger à part, avec l'accord de Raji |

## 9. Dérogation au SHIP GATE

> [!warning] Décision de Raji du 29/09/2026 : lancer sans SHIP GATE 5/5, risque assumé
> Le vault interdit toute acquisition payante avant le gate (`00_CERVEAU_MERE/05_SHIP GATE`). Raji lève cette condition pour ce test. Ce qui existe : store en ligne depuis la fin août, 26 fiches ACTIVE, Merchant Center à 27 offres approuvées sur 27 le 17/09, une commande réelle payée et expédiée (#1002 du 24/09), harnais de conformité verts sur le thème en ligne. Ce qui n'existe pas : un verdict écrit sur les cinq axes, et un délai de livraison constaté sur plus d'une commande. Le délai affiché (préparation 1 à 3 jours ouvrés, acheminement 3 à 17, total 4 à 20) vient des fenêtres fournisseur.
> **Le veto HALAL n'est pas levé.** Il s'applique aux sept fiches mises en avant : images du flux (aucune femme), prix, délai annoncé, et aucune promesse que la page ne tient pas.

## 10. Risques connus

| Risque | Ce qu'on en fait |
|---|---|
| **Prix** : nos arbres à 1,7 à 4 fois la médiane du marché (idealo au 29/09 : 42 / 58 / 96 € en premier quartile, médiane, troisième quartile) | c'est la question 1 du test ; les muraux passent en priorité |
| Compte neuf bridé (« Limited Ads Serving ») tant que la validation n'est pas faite | préalable 4 fait avant l'activation |
| Crédit Google non applicable (conditions : premier compte, au plus tard 14 jours après la première impression) | le test s'arrête alors à 400 € et 20 jours |
| Double comptage des achats (l'app crée ses conversions, et d'autres remontées existent) | § 6, exigence 1 |
| TVA sur la dépense publicitaire | franchise confirmée par Raji le 01/10 : la TVA de 20 % sur la pub ne se récupère pas ; elle est intégrée aux seuils du § 3 (÷ 1,2). Si l'entreprise sort un jour de la franchise, tout le § 3 se recalcule |
| Stock réel du fournisseur | les quantités Shopify viennent de DSERS ; une rupture fournisseur sur une fiche en campagne se traite en l'excluant du groupe |

## Sources

- Méthode : `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google`, `Pilotage_Encheres_et_Coupe`, `Merchant_Center_et_Flux_Produit`.
- Formations : `raw/transcripts/2026-08-14-la-meute-13-13-google-ads-*` (leçons 4 à 15), le live Yassfox du 05/02/26 (`…-17-live-yassfox-05-02-26`, **pas encore ingéré au wiki**), `raw/transcripts/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites`, `wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement`.
- Économie : Admin API Shopify lue le 29/09 (prix, `unitCost`, commande #1002, frais de paiement), [[Sourcing — tableau produits]].
- Marché : [[SEO — Carte mots-clés]], Ubersuggest FR du 29/09, TrendTrack (annonceurs Google FR) du 29/09, idealo.fr du 29/09, Search Console 01-27/09.
- Régie 2026 (relevé du 29/09) : Shopping standard `support.google.com/google-ads/answer/3455481`, ROAS cible `answer/6309035`, conversions de l'app `answer/13494537`, validation annonceur `support.google.com/adspolicy/answer/15588490`, crédit France `google.com/intl/fr_fr/ads/coupons/terms/cyoi/`.
- Racine : [[BRIEF NICHE]].
