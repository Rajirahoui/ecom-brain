---
type: livrable
niche: "Arbre à chat"
date: 2026-09-10
cerveau: INTENTION
tags: [ecom, gmc, merchant-center, arbre-a-chat, conformite]
---

# GMC : fiche de saisie du store Chateliers

> **Ce que c'est.** Les chaînes exactes à recopier dans Google Merchant Center et dans les réglages Shopify, telles qu'elles sont publiées sur chateliers.com depuis le 10/09/2026. Règle d'identité littérale (cerveau 01, `Merchant_Center_et_Flux_Produit` § 3 et § 4) : une valeur différente entre deux endroits vaut une valeur absente.
> **Source des valeurs** : `00_CERVEAU_MERE/01_Constantes_Operateur` § 1 (entité, extrait RNE du 10/09/2026) et le [[BRIEF NICHE]] § 0 et § 4 (retour 30 jours).
> **Script qui les a écrites** : `build-theme/remplir_entite.py` (sauvegarde dans `build-theme/backup-pages-2026-09-10/`).

## 1. Identité (Merchant Center → Informations sur l'entreprise)

| Champ GMC | Valeur à taper, au caractère près |
|---|---|
| Nom de l'entreprise (affiché aux acheteurs) | `Chateliers` |
| Site web | `https://chateliers.com` |
| Adresse | `178 Chemin des Postes` · `59120` · `Loos` · `France` |
| Téléphone de l'entreprise | `+33 7 81 23 36 28` |
| Service client : téléphone | `+33 7 81 23 36 28` |
| Service client : e-mail | `contact@chateliers.com` |
| Service client : URL | `https://chateliers.com/pages/contact` |
| Entité juridique (vérification d'identité) | `Raji Rahoui`, entrepreneur individuel, SIREN `109 561 860`, SIRET `109 561 860 00015`, code APE `47.91A`, immatriculé au RNE le 10/09/2026 |
| TVA | `non applicable, article 293 B du CGI` **(hypothèse à confirmer par Raji : si option TVA, corriger d'abord les pages, puis GMC)** |

Où ces chaînes sont déjà publiées : pied de page (toutes les pages), `/pages/contact`, `/policies/contact-information`, `/pages/mentions-legales`, `/policies/legal-notice`, `/pages/cgv` art. 4, `/pages/cgu`, `/pages/suivi-de-commande`, JSON-LD `Organization` de l'accueil.

## 2. Horaires du service client

`du lundi au vendredi, de 9 h à 18 h (heure de Paris)` : pied de page, page contact, policy Coordonnées, page Aide, JSON-LD (`Mo-Fr 09:00-18:00`). **Décision par défaut du 10/09, à confirmer** : Google peut appeler ce numéro pendant ces heures.

## 3. Livraison (Merchant Center → Livraison et retours → Services de livraison)

> [!check] Bloc réécrit le 14/09 après la passe de conformité
> Ce qui a changé : le marché **Francophone est supprimé**, les zones **UE 22 € et International 29 € sont supprimées**, le service **Express 10,99 € est supprimé**, et les **trois délais sont écrits**. Détail et preuves : `Niches/arbre-a-chat/Audit GMC — 2026-09-14` § 7.

| Champ GMC | Valeur |
|---|---|
| Pays de livraison | `France`, et rien d'autre. Un seul marché, une seule zone. Vérifié au checkout le 14/09 : la Belgique et la Suisse ne reçoivent **aucun** tarif. |
| Service unique | nom `Livraison offerte`, frais `0,00 €`, tous les produits |
| Heure limite de commande | `12:00`, fuseau `Europe/Paris` (page Livraison : « du lundi au vendredi, 12 h (heure de Paris) ») |
| Délai de préparation | `1 à 3 jours ouvrés` |
| Délai d'acheminement | `3 à 17 jours ouvrés` |
| Délai total annoncé | `4 à 20 jours ouvrés` à compter du paiement |

> [!warning] Ce délai vient du fournisseur, pas d'un constat. Il est provisoire.
> **Décision de Raji du 14/09.** Aucune commande n'a été reçue, donc rien n'est constaté. La commande `#1001` du 10/09 était un test de Shopify Payments et ne sera pas honorée. Plutôt que de laisser la séquence GMC bloquée sans date de sortie, la décomposition est bâtie sur les **fenêtres de livraison relevées au sourcing** (2 à 9 j pour l'arbre 184 depuis la France, 2 à 7 j pour le compact, 6 à 11 j pour le parcours, jusqu'à 25 j pour les lignes chinoises acceptées le 30/08), élargie pour couvrir les références jamais ouvertes.
>
> **C'est un écart assumé avec `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit` § 3 et son anti-pattern n° 2**, qui exigent un délai issu d'une commande test reçue. Ce que l'écart préserve : la décomposition est réelle, le total nu a disparu, le plafond de 30 jours du gate HALAL est tenu (20 jours ouvrés valent environ 28 jours calendaires), et la fenêtre est large donc tenable. Ce qu'il ne préserve pas : personne n'a vu un colis arriver.
>
> **À refaire dès la première commande réelle livrée** : relever la date d'expédition et la date de réception, puis rejouer `build-theme/gmc_delais.py` avec les vraies valeurs, et recopier les mêmes nombres ici et dans GMC.

## 4. Retours (Merchant Center → Livraison et retours → Règles de retour)

| Champ GMC | Valeur |
|---|---|
| URL de la politique | `https://chateliers.com/pages/retours` |
| Délai de retour | `30` jours à compter de la réception (14 jours légaux, étendus commercialement à 30 : « satisfait ou remboursé ») |
| Frais de retour | `Gratuits` (pris en charge par Chateliers, sans condition de montant) |
| Méthode | retour par transporteur, après validation par e-mail à `contact@chateliers.com` |
| Adresse de retour | `Raji Rahoui, entrepreneur individuel (EI), 178 Chemin des Postes, 59120 Loos, France` |
| Délai de remboursement | `14` jours au plus après réception et inspection |

Cohérence vérifiée le 10/09 : fiche produit (accordéon « Retours, rétractation et contact »), JSON-LD `hasMerchantReturnPolicy` (`merchantReturnDays: 30`, `FreeReturn`), page Retours, policy Remboursement, CGV art. 10, page Aide (question « Et s'il ne l'adopte pas ? »). **Coût assumé par Raji** : le retour d'un colis de 22 kg est à sa charge.

## 5. Flux produit (préparé, pas branché)

- 30 produits (29 ACTIVE, 1 DRAFT `bundle-durabilite`). Aucun n'a de GTIN : `mm-google-shopping.custom_product = true` posé sur les 30 (équivaut à `identifier_exists: false`, pilote § 5 : on n'invente jamais un GTIN).
- `mm-google-shopping.condition = new` sur les 30.
- `mm-google-shopping.google_product_category` : `4997` Meubles pour chats (arbres, griffoirs, muraux, bundles), `500059` Accessoires pour meubles pour chats (poteau de rechange), `5001` Jouets pour chats (jouet à mâcher), `4` Accessoires pour chats (herbe séchée).
- Titres de flux : les métachamps `global.title_tag` existent sur la plupart des fiches (couche de traduction SEO, pilote § 5). À vérifier fiche par fiche au branchement.
- Poids : seul Le Massif porte un poids (22,2 kg), les 29 autres sont à 0 kg. Sans effet sur les frais (tarifs fixes), à remplir avant tout tarif au poids.
- Application de flux : non installée (`Google & YouTube` absent de la liste des apps). Le branchement suit la séquence du § 6.
- Catalogue au 14/09 au soir : **33 produits, 19 ACTIVE et 14 DRAFT**. `arbre-a-chat-multi-niveaux-double-niche` est passé en DRAFT le 14/09, son packshot et les images fournisseur ne montrant qu'une seule niche pour un produit vendu sur ce mot. Les trois métachamps ci dessus sont posés sur les 33, contrôle 12 du harnais.
- **Taxonomie Shopify posée le 14/09** sur les 19 ACTIVE, qui étaient toutes en `Uncategorized` ou vides. C'est le seul champ que lit le canal natif. Répartition : `Cat Trees & Towers` (6 arbres), `Cat Scratchers & Scratching Posts` (4 griffoirs), `Cat Perches & Shelves` (3 muraux), `Cat Furniture Accessories` (4 poteaux), `Catnip Toys` (herbe et jouet). **Les 13 bundles DRAFT n'en ont pas** : à poser s'ils passent ACTIVE.

> [!danger] Règle d'exclusion d'images, à appliquer au branchement du flux
> **Trente-sept visuels portent du texte gravé** et ne doivent jamais partir en `additional_image_link` : titre, cotes et légendes incrustés, produit parfois sous 40 % du cadre. Ils restent sur les fiches, où ils vendent, mais le flux les refuserait.
>
> **Première famille, 19 images, les fiches techniques** : noms en `-cotes`, `-hauteur`, `-synthese`, `-poids`. Vérifié à l'œil le 14/09 sur `ch-p1-vert-05-cotes` et `chatelier-massif-11-synthese` : titre en Young Serif et chiffres incrustés, produit sur moins de 40 % du cadre.
>
> **Seconde famille, 18 images, les scènes titrées**, relevée par la sweep du 14/09 : noms en `-salon`, `-ou-le-poser`, `-ou-la-poser`, `-ou-ca-se-pose`, `-mur-habite`, `-cinq-minutes`, `-saupoudrer`, `-contenance`, `-taille`, `-offert`, `-emotion`. Vérifié à l'œil sur `02-salon.png` : « Il monte, le salon reste à vous. » gravé en haut à gauche, et sur `02-cinq-minutes.png` : « Cinq minutes. » plus deux légendes.
>
> **Le détecteur** : `python3 build-theme/verif_gmc.py` ne les couvre pas, c'est une règle de branchement du flux, pas un contrôle de page. La liste se régénère avec les deux motifs ci dessus.
>
> **Un cas à refaire, pas seulement à exclure** : `ch-j1-offert.webp` sur la fiche du jouet montre le jouet posé dans le carton d'un arbre avant fermeture. La promesse qu'elle illustre a été retirée le 14/09, le colis partant directement du fournisseur. L'image devrait suivre.
>
> Les images principales sont toutes des `01-packshot` propres (produit seul, fond neutre, 1254 × 1254 px), sauf `hamac-mural` dont l'image principale s'appelle `1_12b97126...` : à vérifier visuellement avant la première soumission.

## 6. Séquence (rappel, cerveau 01 § 2, inchangée)

1. ~~Pages légales complètes~~ : faites le 10/09 **sauf les trois délais**.
2. Activer Shopify Payments et l'e-mail expéditeur (voir § 7).
3. Première commande reçue → délais constatés → page Livraison complète → noindex levé.
4. 14 jours d'incubation SEO à compter des pages complètes.
5. Compte GMC avec les valeurs du § 1, domaine revendiqué, livraison et retours identiques au site (§ 3 et § 4).
6. Flux (app tierce, titre SEO), approbation 48 à 72 h au premier envoi, contrôle des refus.
7. Fiches gratuites activées. Compte Ads 48 h après approbation, liaison en dernier.

## 7. Ce qui reste à la main de Raji (aucune mutation API ne le couvre)

| Geste | Où | Valeur |
|---|---|---|
| **E-mail expéditeur des notifications clients** | Paramètres → Notifications → E-mail de l'expéditeur | `contact@chateliers.com`. **Toujours `vini542378@gmail.com` au 14/09** : les e-mails de commande partent d'une adresse qui n'est ni la marque ni un domaine vérifié. C'est le geste manuel le plus visible pour un examinateur GMC. |
| **Téléphone de la boutique** | Paramètres → Général → Coordonnées de la boutique | `+33 7 81 23 36 28`. Champ **vide** au 14/09 alors que le site l'affiche partout. |
| **Nom légal de l'entreprise** | Paramètres → Général | `Raji Rahoui`. Champ **vide** au 14/09. |
| Poids des produits | Admin, fiche par fiche | 19 fiches sur 20 sont à 0 kg. Sans effet tant que les tarifs sont fixes, bloquant dès un tarif au poids. |
| Médiateur de la consommation | adhésion à souscrire (art. L612-1) | les CGV disent « désignation en cours » et renvoient à la plateforme européenne ODR. **Laissé tel quel sur décision du 14/09** : à régler avant les premières vraies ventes, pas avant le flux. |

Réglés depuis, plus rien à faire dessus : Shopify Payments est actif (commande `#1001` passée le 10/09) · l'Express et les zones UE et International sont supprimés par `gmc_marches.py` · la TVA en franchise 293 B est **confirmée par Raji le 14/09**, la mention publiée partout est juste.

## 8. Contrôle

`python3 build-theme/verif_pages_legales.py` : noindex uniquement sur Livraison et shipping-policy, aucun jeton sur les pages indexées, coordonnées présentes deux fois (corps + pied de page) sur contact, mentions, suivi et les deux policies, JSON-LD Organization avec téléphone, adresse et horaires, hub `informations-legales` dépublié.
