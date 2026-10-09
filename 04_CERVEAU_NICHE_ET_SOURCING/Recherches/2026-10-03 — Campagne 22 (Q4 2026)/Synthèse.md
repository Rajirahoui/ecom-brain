---
type: recherche
title: Recherche produit 2026-10-03 : campagne 22, produits à lancer pour le Q4 2026
cerveau: NICHE
date: 2026-10-03
updated: 2026-10-03
tags: [recherche-produit, campagne, q4, saisonnalite, plancher-detail, satellite]
verdict: 42 lignes criblées, aucune niche neuve retenue, trois satellites lançables sur chateliers.com
---

# 🔍 Campagne 22 : produits à lancer pour le Q4 2026

> [!danger] Verdict de campagne : **aucune niche neuve, ni en A1 ni en A2**
> 42 lignes criblées, 2 lignes de référence. Les 31 têtes de niche neuve sont toutes mortes, y compris au payant pour les saisonnières. Côté store en ligne, trois satellites passent : les jouets pour chat, le coffret cadeau et la carte cadeau. Tout le chiffre daté est dans `Recherche.xlsx`, 44 lignes × 33 colonnes, zéro case vide.

## 0. Cadre de la campagne

**Demande de Raji, 2026-10-03** : « fais une recherche des produits à lancer pour le Q4 ».

**Fenêtre réelle** : Black Friday le 27/11, Noël le 25/12. Un store neuf doit être en ligne fin octobre. Une livraison annoncée après le 15/12 tue la ligne pour ce Q4.

**Deux voies, tenues séparées dans tout le rendu** :

| Voie | Ce qu'elle cherche | Grille appliquée |
|---|---|---|
| **A1** | une niche neuve à base annuelle solide, amplifiée en novembre et décembre (profil arrêté le 17/08, campagne 5) | grille Google complète, tous les vetos |
| **A2** | un pic franc de Q4 sur plateau bas | V7 par construction : morte pour l'organique, étiquetée « payant seulement », instruite quand même jusqu'au plancher et au coefficient |
| **B** | un satellite Q4 pour le store en ligne `chateliers.com` | seuil d'un nœud de collection (1 000 par mois, grille § 3, G5), plancher de détail, coefficient, délai, gate HALAL |

**Seuils relus dans la grille avant le premier relevé** : tête ≥ 8 000 et grappe ≥ 30 000, intention Transactional ou Commercial, difficulté ≤ 35, un spécialiste indépendant dans le top 3 organique de la tête, panier constructible ≥ 100 €, plafond de ticket 350 à 400 €, coefficient ≥ ×2,5 sur le même tier, poids ≤ 15 kg, délai ≤ 30 j, deux colonnes jaunes valent mort.

## 1. Anti-doublon

Deux niches ouvertes, aucune rouverte : Arbre à chat (`statut: seo`, en ligne, Shopping actif depuis le 03/10) et Poêle inox (`statut: brief`). Elles figurent au classeur en lignes de référence, pas en candidates.

La liste des 160 niches déjà instruites (dossier de la campagne 21, `_donnees/killlist_niches_deja_testees.txt`) a été relue sous l'angle Q4. Une seule ligne y était morte sur la saisonnalité d'hiver après avoir passé la marge : `cheminee ethanol`. Elle est réinstruite ici. Les morts de la campagne 5 (puzzle personnalisé, mug, puzzle 3D, peinture par numéros, projecteur galaxie) ne sont pas refaits. Fontaine à eau, roue pour chat, maison de toilette et meuble litière restent écartés du vivier B.

## 2. Le vivier

**TrendTrack, API publique, 508 crédits** (6 071 au départ, 5 563 à l'arrivée, relevés sur `/v1/usage`).

| Requête `POST /v1/shops/query` | Catégories | Résultat |
|---|---|---|
| B, boutiques chat | 1040 (Cats) | 137 boutiques FR, 40 lues |
| A, chauffage | 785 (Fireplaces & Stoves), 786 (Heaters) | 52 boutiques FR, 40 lues |
| A, fêtes et cadeaux | 765, 644, 641, 638, 643 | 504 boutiques FR, 40 lues |

Filtres communs : `mainMarketCountries: ["FR"]`, trafic borné haut pour sortir les enseignes, tri par trafic. Le champ lu est `googleAds.liveAds`, jamais `advertising.activeAds` qui est Meta.

**Changement d'API à connaître** : `minBestSellerPrice` et `maxBestSellerPrice` sont désormais refusés (`unsupported_filter`). Le filtre de prix qui construisait les viviers des campagnes 19 à 21 n'existe plus.

**Best-sellers réels, sans crédit** : classement `/collections/all?sort_by=best-selling` croisé avec `/products.json` sur onze boutiques chat françaises, plus le catalogue en ligne de `chateliers.com` (27 produits) pour lire ce qui manque.

**Ce que le vivier a rendu** :

- Chauffage : artfire.fr (cheminées), maison-polar.com (gilet chauffant 99,90 à 109,90 €), therm-ic.com (marque), norliva.fr (brasero), zibroonline.com (poêle à pétrole).
- Fêtes et cadeaux : du personnalisé à la demande, de l'alimentaire et du bijou. Rien qui se source en drop AliExpress.
- Chat : fontaines, jouets, couchages, niches d'extérieur, litières automatiques, sacs de transport, cartes cadeaux.

**Têtes hors vivier TrendTrack, dites comme telles** : le rayon saisonnier (sapin, guirlande, couverture et plaid chauffants) et les têtes A1 de décoration et de cadeau homme ne sortent pas d'une boutique lue. Elles viennent du rayon de saison et des grappes Ubersuggest. Le Baromètre des ventes d'Amazon FR, qui devait les fonder, a rendu une grille vide au navigateur sur trois rayons.

## 3. Gate à l'intake, posé avant tout relevé

- **Imagerie** : chauffage, luminaire et jouets pour chat sont propres ; les hommes réels sont autorisés depuis le 29/08.
- **Peignoir** : le best-seller du spécialiste de la SERP est un peignoir femme, signal relevé au classement de ses ventes.
- **Sapin de Noël** : objet propre à une fête religieuse, que le gate ne prévoit pas ; la question revient à Raji, elle n'est pas tranchée ici.
- **Lampe Tiffany** : écrire « style Tiffany », jamais « véritable » ; la grappe porte `lampe tiffany véritable` 480 et `authentique` 210.
- **Objets électriques** (veste à batterie, balle pour chat, couverture) : marquage à prouver sur document avant sourcing, décision du 27/08.
- **Vêtement religieux** : aucun au vivier.

## 4. Les têtes qui ont passé volume, intention et difficulté

Relevé Ubersuggest, France, `locId 2250`, mots-clés sans accent, ce jour. Creux et pic lus sur les douze premiers mois de la série (voir § 8 pour le treizième point).

| Tête | Voie | Volume | SD | Intention | CPC | Creux / pic | Ampl. Q4 | Verdict |
|---|---|---|---|---|---|---|---|---|
| `lampe tiffany` | A1 | 14 800 | 20 | Transactional | 0,37 € | 8 100 / 22 200, soit 36,5 | ×1,66 | morte au plancher |
| `lampadaire` | A1 | 49 500 | 22 | Transactional | 0,56 € | 27 100 / 74 000, soit 36,6 | ×1,49 | morte à la SERP |
| `cocotte en fonte` | A1 / A2 | 40 500 | 25 | Transactional | 0,43 € | 14 800 / 110 000, soit 13,5 | ×3,22 | marques installées |
| `cheminee ethanol` | A2 | 22 200 | 14 | Transactional | 0,94 € | 3 600 / 74 000, soit 4,9 | ×4,49 | fabricant en direct |
| `sapin de noel artificiel` | A2 | 22 200 | 19 | Transactional | 0,45 € | 880 / 110 000, soit 0,8 | ×11,25 | SERP verrouillée |
| `peignoir homme` | A2 | 22 200 | 18 | Transactional | 1,61 € | 8 100 / 74 000, soit 10,9 | ×4,68 | panier sous 100 € |
| `couverture chauffante` | A2 | 27 100 | 28 | Transactional | 0,66 € | 2 900 / 74 000, soit 3,9 | ×4,55 | marque en direct |
| `guirlande lumineuse` | A2 | 27 100 | 30 | Transactional | 0,56 € | 14 800 / 74 000, soit 20,0 | ×3,98 | rayon d'enseigne |
| `poele a petrole` | A2 | 33 100 | 28 | Transactional | 0,21 € | 2 900 / 90 500, soit 3,2 | ×2,82 | marques installées |
| `cheminee electrique` | A2 | 18 100 | 30 | Transactional | 0,56 € | 5 400 / 40 500, soit 13,3 | ×2,74 | fabricant en direct, poids |
| `veste chauffante` | A2 | 12 100 | 28 | Transactional | 0,69 € | 590 / 49 500, soit 1,2 | ×5,94 | plancher sous le prix d'achat |
| `plaid chauffant` | A2 | 9 900 | 19 | Transactional | 0,54 € | 720 / 40 500, soit 1,8 | ×6,42 | panier sous 100 € |
| `robe de chambre homme` | A2 | 9 900 | 25 | Transactional | 0,89 € | 2 900 / 33 100, soit 8,8 | ×4,49 | panier sous 100 € |

Dix-sept autres têtes de niche neuve meurent avant, et `cheminee bio ethanol` (14 800, SD 13) n'est que la seconde graphie de la cheminée : difficulté au-dessus de 35 (`suspension luminaire` 39, `lampe de chevet` 38, `cadre photo numerique` 38, `horloge murale` 41, `chaussette neige` 37, `gants chauffants` 36), intention Informational (`brasero` 110 000, `globe terrestre` 27 100), tête sous 8 000 (`gilet chauffant`, `chaussettes chauffantes`, `boite a musique`, `horloge coucou`, `lampadaire arc`, `lampe turque`, `lampe de luminotherapie`), grappe sous 30 000 (`sac de voyage homme`, `rasoir de surete`). Le détail est au classeur, colonne tueuse nommée pour chacune.

**Lignes de référence, relevées ce jour pour situer le profil A1** :

| Tête | Volume | Creux / pic | Ampl. Q4 | Lecture |
|---|---|---|---|---|
| `arbre a chat` | 90 500 | 60 500 / 110 000, soit 55 | ×1,30 | profil A1 exact : 110 000 d'octobre à janvier |
| `poele inox` | 74 000 | 40 500 / 135 000, soit 30 | ×1,63 | pic en novembre, creux à cinq fois le plancher |

## 5. Ce qui a tué chacune

### `lampe tiffany` : la seule tête A1 neuve à passer tout le haut de grille

**SERP (cache du 10/08, 54 jours)** :

| Position | Domaine | Autorité | Clics | Nature |
|---|---|---|---|---|
| 1 et 3 | tiffany-home.fr | **10** | 3 733 + 417 | spécialiste indépendant |
| 4 | leboncoin.fr | 86 | 177 | occasion |
| 7 | lampestiffany.fr | 19 | 168 | spécialiste |
| 9 | boutica-design.fr | 25 | 83 | spécialiste |
| 15, 16, 18 | cdiscount, etsy, amazon | 91 à 93 | 7 chacun | places de marché, reléguées |

Un spécialiste d'autorité 10 tient la première place. Le bloc Shopping du 03/10 est éclaté entre 29 marchands sans roi, avec de petites boutiques nichées à 145 à 170 €. La courbe est une houle douce, pas un pic : creux 36,5 sous le plancher de 50, donc cas de réserve prévu par la règle du 15/08, pas V7 sec.

**Ce qui la tue : le test du plancher de détail** (`Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 5).

| | Prix | Source, 03/10 |
|---|---|---|
| Lampe de table AliExpress, la moins chère au titre exact | **58,99 €** | fiche `fr.aliexpress.com/item/1005008852942727.html`, 273 vendus |
| Plus basse offre française, leader de la SERP | **55,00 €** | Tiffany Home, bloc Shopping |
| Plus basse offre Amazon FR, lampe 8 pouces | **59,99 €** | page de recherche Amazon FR |
| Médiane Amazon FR des lampes 8 pouces | 79,99 € | 9 offres, sous le seuil de 10 : indicative |
| Médiane Shopping, toutes tailles | 149,50 € | 90 offres mêlées |

Coefficient ×1,29 sur le même tier. Le ×2,41 n'apparaît qu'en opposant la petite lampe chinoise à la médiane du rayon, ce qui est exactement le piège consigné le 16/09. Délai affiché : oct. 09 - 14.

### `cheminee ethanol` : le vendeur AliExpress est Aosom, qui vend la même pièce en France

Le haut de grille tient toujours. SERP (cache du 09/09) : artfire.fr autorité 18 en 1 avec 7 425 clics, chauffageandco.com autorité 16, purline.fr autorité 10, Leroy Merlin 23e à 8 clics. Bloc Shopping éclaté entre trente marchands, Direct cheminée et ChauffageAndCo en tête.

**Ce que le relevé du jour change par rapport à la campagne 19** :

| Relevé | Valeur |
|---|---|
| Vendeur de la fiche AliExpress à 80,46 € | **« Aosom ES (EU) Store »**, expédié d'Espagne, oct. 06 - 09 |
| Même marque sur Aosom.fr | HOMCOM sur pied 1,2 L à **101,90 €**, murale 2,8 L à 189,90 € |
| Même marque sur Maisons du Monde Marketplace | sur pied 1,2 L à **97,90 €**, murale 0,9 L à **119,90 €** |
| Murale 0,9 L à l'unité sur AliExpress | 185,17 €, au-dessus du prix français |
| Coefficient sur la même marque | **×1,16 à ×1,42** |
| Médiane Shopping, toutes gammes | 439 €, au-dessus du plafond de ticket de 400 € |

Le ×3,54 du 16/09 opposait le prix HOMCOM à une médiane de rayon. Aosom vend la gamme HOMCOM en direct sur Aosom.fr, sur les places de marché et sur AliExpress : motif de la table extensible, confirmé pièce par pièce. Que HOMCOM soit sa marque propre est déduit du pied de page « MH France - Aosom SARL » et du nom de sa boutique AliExpress. Hors HOMCOM, le tri par ventes ne montre que deux sans-marque à 261,99 et 290,69 €, trois ventes chacun, face à des nichés français à 299 à 659 €.

Morte en organique par V7, morte au payant par le fabricant en direct.

### `peignoir homme` : la SERP est ouverte, le panier n'existe pas

Un spécialiste Shopify d'autorité 15, lamaisondupeignoir.com, tient la 3e place organique derrière Carré Blanc (48) et Sensei (37). Trois murs : médiane Shopping 49,95 €, plancher à 10,99 € (Amazon FR) et 19,99 € (Decathlon), CPC à 1,61 € soit 2,7 fois le plafond de pré-filtre d'un panier de 100 €. Le payant, seule voie d'une A2, est fermé par le clic.

### Vêtement chauffant : Amazon FR est sous le prix AliExpress

`veste chauffante` (12 100) et `gants chauffants` (22 200, SD 36) ont le même plancher. Veste 21 zones à 26,99 € sur Amazon FR contre 42,59 € en annonce AliExpress : ×0,60. Gants USB à 12,99 € contre 22,59 € : ×0,55. La SERP de la veste, fraîche du 01/10, donne ses trois premières places à Decathlon, Amazon et ManoMano. Motif du poste à souder de la campagne 21.

### `sapin de noel artificiel` : le profil A2 le plus pur, la SERP la plus fermée

110 000 en novembre, 880 en avril. SERP du 02/10 : Amazon, Leroy Merlin, Castorama, Truffaut, Jardiland, Auchan, aucun indépendant (V2). Eminza tient 27 % du bloc Shopping. Homcom vend le 180 cm à 32,90 € en France contre 47,39 € sur AliExpress.

### Les autres

- `lampadaire` : le plus gros gisement (49 500, `lampadaire salon` 60 500 SD 18), top 3 tenu par atmosphera.com, IKEA et La Redoute.
- `cocotte en fonte` : novembre et décembre à 110 000, mais Staub et Le Creuset nommés dans la grappe.
- `couverture chauffante` : Beurer en direct à la 1re place organique, Action et Lidl dans la grappe.
- `plaid chauffant` : AliExpress achète lui-même 25 des 87 offres du bloc Shopping.

## 6. Voie B : les satellites Q4 de chateliers.com

**Ce que les onze boutiques chat vendent et que le catalogue n'a pas** : fontaines (écartées, plancher), jouets, couchages, niches d'extérieur, litières automatiques, sacs de transport, cartes cadeaux.

| Satellite | Volume du nœud | Ampl. Q4 | Plancher FR | Achat AliExpress | Coefficient | Verdict |
|---|---|---|---|---|---|---|
| **Jouets pour chat** (tunnel, balle) | 14 800, SD 27 | **×1,95**, pic en décembre | 4,31 à 7,99 € | 2,79 € et 6,29 € | **×6,1** sur la médiane | **lançable**, deux réserves écrites |
| **Coffret cadeau** (composition) | `cadeau pour chat` 1 600, SD 14 | non relevée | sans objet | aucun achat nouveau | sans objet | **lançable** |
| **Carte cadeau** | pas une tête | non mesurée | sans objet | aucun | sans objet | **lançable**, zéro sourcing |
| Panier et coussin | 12 100 + 5 400 | ×1,55 et ×1,66 | 6,69 € (zooplus) | 11,69 € | ×0,5 à ×1,1 | mort, plancher |
| Niche d'extérieur | 5 400 + 3 600 + 3 600 + 1 600 | ×1,63, pic oct-nov | 23,20 € tissu, 65,90 € bois | 27,64 € et 67,61 € | ×0,8 et ×0,93 | mort, plancher |
| Hamac de radiateur | 1 900 | ×2,39 | 9,69 € (zooplus) | 11,89 € | ×0,77 | mort, plancher |
| Sac de transport | 6 600 | ×1,08 | non relevé | non relevé | non relevé | hors cadre Q4 |
| Litière autonettoyante | 8 100, SD 51 | non relevée | non relevé | non relevé | non relevé | mort, difficulté et ticket |
| Tapis chauffant | 880 | non relevée | non relevé | non relevé | non relevé | mort, nœud sous 1 000 |
| Calendrier de l'avent | 2 400, Informational | non relevée | non relevé | non relevé | non relevé | mort, intention |

**Jouets pour chat, le détail** :

- Tunnel pliable : `fr.aliexpress.com/item/1005006666232660.html`, 6,29 €, plus de 5 000 vendus, 4,8 sur 921 avis, oct. 07 - 12.
- Balle interactive : `fr.aliexpress.com/item/1005013255359519.html`, 2,79 €, plus de 4 000 vendus, 4,9 sur 438 avis, oct. 07 - 12.
- Prix pratiqués par les boutiques chat sur la balle : 24,90 € (happyminet), 29,90 € (griffedamour), 34,90 € (pourtoimonchat).
- Réserve 1, règle du 27/08 : sous 40 € l'unité, le produit ne se teste pas seul en payant, il sert le panier et le coffret.
- Réserve 2, décision du 27/08 : la balle est électrique, marquage à prouver sur document ; le tunnel n'a pas d'électronique.

**Carte cadeau, la trouvaille du relevé** : elle est n° 1 des ventes en unités chez griffedamour.com, arbresauxchats.com et homycat.com, soit trois boutiques sur onze. C'est la seule ligne du Q4 sans date limite de commande. Limite de lecture : Shopify classe en unités, pas en chiffre d'affaires, et le rang est lu début octobre.

**Niche d'extérieur, pourquoi elle meurt malgré deux best-sellers chez catium** : AliExpress annonce lui-même 23 des 90 offres du bloc Shopping à partir de 6,19 €, et le modèle bois de marque PawHut est à 65,90 € chez Carrefour contre 67,61 € sur AliExpress.

## 7. Ce que la campagne démontre

**Le Q4 n'ouvre aucune porte que l'année ferme.** Les trois murs sont ceux des campagnes 6, 19 et 21, lus cette fois sur le rayon de saison.

- **AliExpress est annonceur dans le bloc Shopping français** : 25 offres sur 87 en plaid chauffant, 23 sur 90 en niche pour chat.
- **Aosom vend HOMCOM partout à la fois** : Aosom.fr, places de marché françaises, et sa propre boutique AliExpress expédiée d'Espagne.
- **Amazon FR et zooplus passent sous le prix d'achat à l'unité** sur le vêtement chauffant et l'accessoire chat.

**Le profil A1 existe, et le vault le possède déjà deux fois.** `arbre a chat` monte de 60 500 à 110 000 d'octobre à janvier ; `poele inox` culmine à 135 000 en novembre avec le seul coefficient du corpus au-dessus de ×2,5. Le premier levier Q4 est le catalogue en vente, le second est la niche au brief qui n'a pas de store.

**Un coefficient relevé contre une médiane de rayon ne vaut rien.** `cheminee ethanol` passait à ×3,54 le 16/09 et tombe à ×1,16 dès qu'on oppose la même marque à elle-même. `lampe tiffany` affiche ×2,41 contre la médiane et ×1,29 sur son tier.

## 8. Ce qui n'a pas pu être mesuré

- **Google Trends** : 429 au curl et dans un Chrome visible à profil neuf ce jour, contrôle `www.google.com` à 200 ; aucun chiffre Trends au classeur.
- **Treizième point de la série Ubersuggest** : il reprend à chaque fois le volume moyen affiché, pas un mois réel ; constat sur 24 séries, calculs faits sur douze mois.
- **Compteur du jour Ubersuggest** : `user_limits` rend le plafond de 100, pas le consommé ; 48 rapports dépensés ici, le reste du jour est inconnu.
- **Fraîcheur des SERP** : toutes en cache ; 1 à 2 jours pour veste et sapin, 24 à 66 jours pour les cinq autres, dont 54 pour `lampe tiffany`.
- **Relevé Shopping** : jusqu'à 90 offres sponsorisées et organiques mêlées, doublons et gammes non triés ; la médiane est indicative.
- **Prix d'achat lus sur annonce** : veste, gilet, gants, plaid et hamac sont lus sur les annonces Shopping d'AliExpress, pas sur sa liste triée.
- **Lampe Tiffany 30 cm** : prix AliExpress au titre exact non obtenu, la requête a rendu des articles sans rapport ; tailles des lampes comparées non lues.
- **Poids réels** : aucun lu sur fiche ; ceux du classeur sont marqués déduits.
- **Délais** : relevés sur quatre fiches seulement (cheminée, lampe, tunnel, balle) ; les lignes mortes plus tôt n'ont pas été ouvertes.
- **Prix français du tunnel pour chat** : non relevé, le bloc Shopping lu portait sur `jouet chat interactif`.
- **Baromètre des ventes Amazon FR** : grille vide au navigateur sur trois rayons.
- **Recherche interne d'Aosom.fr** : non pilotée ; la vente directe est prouvée par le bloc Shopping et par sa page d'accueil.
- **Type de campagne Google par annonceur, traces V6, annonceurs sur adstransparency** : non relevés, sans effet sur des verdicts acquis en amont.

## 9. Outillage

- Vivier : API TrendTrack, trois `shops/query` à 160 crédits, trois sondes de comptage et quatre fiches de spécialistes à 4 crédits, facettes gratuites.
- Best-sellers : routes Shopify publiques sur quatorze boutiques, zéro crédit ; tiffany-home.fr n'est pas sous Shopify (404).
- Volumes, séries, SERP : MCP Ubersuggest, 24 `keyword_overview`, 17 `match_keywords` (trois graines par appel au plus), 7 `serp_analysis` passés un par un.
- Plancher, Amazon FR, AliExpress : Chrome visible à profil neuf, piloté par le websocket de `_Scripts/cdp_headless.py`, sondes gardées en scratchpad.
- AliExpress : contrôle banal `planche a decouper bambou` passé avant tout relevé, 12 fiches rendues ; aucune page de captcha de la session.
- Lecture de la liste AliExpress : le texte des cartes ne sort plus en `innerText` ; prix et ventes se lisent dans l'URL de la fiche (`pdp_npi`, `order`).

## 10. Suite

Aucune niche neuve à ouvrir pour ce Q4.

- **Sur le store en ligne** : fiche tunnel, puis balle une fois le marquage prouvé, carte cadeau, coffret composé du catalogue.
- **À relever avant d'écrire une fiche** : prix français du tunnel, document de conformité de la balle, délai constaté sur une commande.
- **Hors périmètre de cette campagne, signalé** : `poele inox` porte la fenêtre Q4 la plus forte du vault et reste sans store.

Voir `00_Cerveau NICHE` pour le hub, `Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` pour le test du plancher, `Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention` pour la grille, `Niches/arbre-a-chat/Best-sellers des concurrents FR` pour le relevé d'août.
