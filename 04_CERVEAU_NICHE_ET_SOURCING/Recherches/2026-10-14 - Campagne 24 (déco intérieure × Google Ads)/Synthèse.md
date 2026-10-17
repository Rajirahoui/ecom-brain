# Campagne 24 : déco intérieure × Google Ads

> Ouverte le 2026-10-14 sur la demande de Raji : « une niche en décoration d'intérieur, celle qui fonctionne le plus en Google Ads, regarde sur TrendTrack ; des généralistes mais pas trop ; AOV 200 € en moyenne, bon sourcing ».
> Sonde validée par Raji (option « Go »), meuble exclu (mort au coefficient en c18), kill-list déco non rouverte : plante et fleurs artificielles, lampe Tiffany, cheminée éthanol.
> Classeur : `Recherche.xlsx` (format ECOM BOSS intact, colonnes R+ ajoutées). Données brutes : `_donnees/`.

> [!warning] Correction du 2026-10-15, sur relevé de Raji : le panier se lit sur le Google Shopping de la tête, pas sur le catalogue d'un concurrent
> Raji : « regarde Google Shopping pour voir les pubs de ce mot-clé et voir l'AOV, parce que l'étagère c'est entre 20 et 30 € ». Relevé fait (onglet Shopping, 15/10, `_donnees/google_shopping_prix_2026-10-15.json`), contrôle juste : `etagere murale` médiane **24,99 €**.
>
> | Tête | Q1 | Médiane Shopping | Q3 | G8 |
> |---|---|---|---|---|
> | `plafonnier` | 29,99 € | **44,99 €** | 81,56 € | **0 : mort comme tête** |
> | `applique murale` | 28,95 € | 49,90 € | 99,90 € | 0 |
> | `suspension luminaire` | 39,99 € | **99,99 €** | 179 € | 1 (juste) |
> | `papier peint panoramique` | 35 €/m² | **45 €/m²**, soit ~360 € le mur de 8 m² | 135 € | 3 |
>
> **Conséquences.** `plafonnier` ne peut pas porter l'entrée Ads : l'acheteur de cette requête voit Sklum, Atmosphera et Luminaire.fr entre 39 et 69 €, et 199 € y serait hors marché. Le luminaire ne garde qu'une porte, `suspension luminaire` (49 500, médiane 99,99 €), en Shopping, où l'on croise déjà au moins sept Shopify de drop entre 99 et 350 € (Naël Alami, Velluce, ambienthome, Neutralighting, Halory, Luminaires Tendance, Lumizan) : panier juste, concurrence dense. **La recommandation n°1 passe au papier peint panoramique** (voir `Niches sœurs du luminaire.md`), le seul des deux dont le prix du marché porte un panier de 200 € et plus.
>
> L'erreur était déjà écrite dans la grille (G8, et le précédent de la tour d'observation, morte à 88 € de médiane Shopping en c11) : j'ai lu le panier sur le catalogue de lumeers au lieu du rayon de la requête.

## Verdict en une ligne (14/10, corrigé ci-dessus)

**Luminaire design, entrée Ads sur `plafonnier`** (40 500/mois, SD 17, CPC 0,53 €). C'est la seule catégorie déco où des boutiques Shopify nichées tiennent la SERP devant les généralistes **et** achètent Google en France depuis plus de 9 mois, avec un panier médian de 200 € et un coefficient AliExpress au-dessus de ×4.

Ligne mise en veille le 21/08 (roi Atelier Loupiote à 300 535 visites, +942 %). **Fait nouveau qui la rouvre** : TrendTrack mesure Atelier Loupiote à **84 790 visites/mois** le 14/10, soit -72 %.

## 1. Ce que TrendTrack dit de la déco sur Google (France)

Bibliothèque Google Ads, API publique, 2 500 annonces actives FR, Shopping + Search, 90 jours de diffusion minimum, 8 catégories (789 déco, 799 luminaires, 803 tapis, 797 rideaux, 795 horloges, 801 ameublement, 127 peinture, 129 sculpture). 323 annonceurs.

- Le tri « plus longue diffusion » remonte surtout de vieux comptes Search européens (ambientedirect 308, gonser 175, lampesdirect 76, rugvista 54) : utile pour la carte, pas pour trouver un Shopify niché.
- Croisement côté boutiques : `shops/query`, catégories déco, marché principal FR, pixel Google Ads, 15 000 à 600 000 visites. 282 boutiques, 150 lues.
- **Le luminaire est la catégorie qui concentre les Shopify nichés à pixel Google** : neutralighting 79 229 visites, lumeers 65 666, lumeo-creative 41 170, lustria 36 445, atelier-loupiote 84 790.
- Tapis : rugvista (1 308 annonces Meta, Search ancien), teppana (panier 69 €), ruggable (69-89 €). Panier trop bas ou acteurs européens installés.

### Annonces Google actives en France (API `google-ads/query`, 14/10)

| Boutique | Annonces FR | Réseaux | Durée médiane | Annonceur déclaré |
|---|---|---|---|---|
| lumeo-creative.com | 86 | Search 28, Shopping 4, YouTube 4 | **268 j** (max 696) | LUMEO COM FZCO (Dubaï) |
| lumeers.com | 36 | Search 19, Shopping 4, YouTube 6 | **267 j** (max 1 544) | Axiom Company |
| neutralighting.fr | 33 | Search 21, Shopping 6 | 7 j (max 448) | LEMAI HK HOLDINGS |
| lustria.fr | 13 | Search 6, Shopping 4 | 50 j (max 268) | STANFIELD |
| atelier-loupiote.fr | 7 | Shopping 3, Search 4 | 338 j | Atelier Loupiote |
| lelumineux.fr | 0 | | | SEO pur |

Lecture : deux dropshippers étrangers laissent tourner leurs campagnes FR 9 mois en médiane. Selon la règle de `nature-des-campagnes-google`, une campagne qu'on garde un an est une campagne qui paie. Le type brandé ou générique des créas n'a pas été lu (à faire avant lancement).

## 2. Les têtes FR (Ubersuggest, locId 2250, 14/10)

| Tête | Volume | SD | Intention | CPC | Creux / pic 12 mois | Verdict |
|---|---|---|---|---|---|---|
| `plafonnier` | 40 500 | 17 | Transactional | 0,53 € | 33 100 / 60 500 | **tête retenue** |
| `applique murale` | 60 500 | 31 | Transactional | 0,68 € | 49 500 / 110 000 | réserve, même niche |
| `suspension luminaire` | 49 500 | 38 | Transactional | 0,57 € | 40 500 / 60 500 | SD au-dessus de la butée 35 : collection, pas tête |
| `lampadaire` | 49 500 | 22 | Transactional | 0,44 € | 27 100 / 74 000 | mort : SERP aux enseignes, gabarit long |
| `lustre` | 40 500 | 41 | Informational | 0,37 € | | mort : intention |
| `miroir mural` | 18 100 | 22 | Transactional | 0,31 € | 12 100 / 27 100 | pressentie, non instruite |
| `tapis berbere` | 12 100 | 23 | Transactional | 0,59 € | | mort : V1 |
| `decoration murale metal` | 480 | 10 | Transactional | 0,38 € | | mort : V1 |

Google Trends non relevé (risque de soft-ban, voir mémoire) : la série Ubersuggest sert de proxy et est nommée comme telle. Plafonnier : creux à 55 % du pic, courbe plate.

## 3. Qui tient la page : « des généralistes, mais pas trop »

**`plafonnier`** (SERP en cache Ubersuggest du 31/08) : 1 lelumineux.fr (Shopify, autorité 26, 12 819 clics estimés) · 2 Leroy Merlin · 3 lustria.fr (Shopify, autorité 30) · 7 luminaire.fr · 8 Conforama · 10 Westwing · 17 IKEA.

- C'est exactement le profil demandé : les généralistes sont là, mais derrière deux Shopify nichés.
- **lelumineux.fr ne répond plus le 14/10** (échec TLS au curl et `ERR_SSL_VERSION_OR_CIPHER_MISMATCH` dans Chromium, domaine toujours pointé chez Shopify). Si la boutique est fermée, la première place SEO se libère. À reconfirmer sur une SERP fraîche.

**`applique murale`** (cache 30/07) : 1 luminaire.fr (autorité 50, 21 971 clics) · 2 lustria.fr · 3 IKEA · 7 lampe.fr · 9 Leroy Merlin · 10 La Redoute. Plus fermée en 1, ouverte en 2.

**`lampadaire`** (cache 07/08) : atmosphera, IKEA, La Redoute, Conforama, Leroy Merlin, Maisons du Monde. Fermée.

## 4. Panier : 200 € est le prix normal du rayon

`/products.json` trié par ventes, 60 premiers produits :

- lumeers.com : **médiane 199,50 €** (plafonnier papillons en verre 261 €, applique 169 €, suspension 233 €, suspension QIYIMEI 299 €).
- neutralighting.fr : médiane 275,50 € (plafonniers 185 €, appliques 120 à 285 €).
- lumeo-creative.com : médiane 89 € (catalogue d'abat-jour, 50 à 250 €).
- lustria.fr : médiane 74,90 € (tirée par les ampoules et accessoires).
- atelier-loupiote.fr : suspensions 169 à 219 €, ventilateurs de plafond 299 à 399 €.

## 5. Sourcing : le coefficient tient, et c'est la seule déco où il tient

lumeers recopie mot pour mot les fiches AliExpress (`Brand Name: QIYIMEI`, `IWP`, `LOMYE`, `Saiyo SY1806`, nom de fichier image = titre Ali). Recherche AliExpress au tri par ventes, 14/10 :

| Produit | Prix AliExpress | Ventes | Prix lumeers | Coefficient |
|---|---|---|---|---|
| Plafonnier / lustre LED marque QIYIMEI (`1005006353318315`) | 57,99 € | 199 | 299 € (suspension QIYIMEI 90 cm 48 W) | ×4,9, même marque, modèle exact à confirmer |
| Plafonnier LED QIYIMEI (`1005001939184345`) | 49,69 € | 124 | | |
| Suspension LED papillon (`1005009116378709`) | 31,59 € | 800+ | 233 € (suspension papillons en verre) | ×7,0, tier non confirmé (verre contre acrylique) |
| Lustre papillon volant LED (`1005008554761179`) | 32,79 € | 700+ | | |

Précédent cohérent : c6 avait mesuré ×4,05 sur suspension rotin + 2 abat-jour à 179 €. Le luminaire échappe au mur du meuble (×1 à ×2,5) parce qu'il est léger et que sa valeur perçue est esthétique.

Calcul indicatif, offre à 199 € TTC : 165,83 € HT, achat 57,99 €, marge avant pub **107,84 €, soit 65 % du HT**. À 1,5 % de conversion et 0,53 € de CPC, le coût d'acquisition est de 35 € : il reste ~73 € nets, soit **~44 %**, à la limite basse du seuil 45-65 % de `Epreuve_Economique_Amont` § 5. Le panier composé (2 appliques, plafonnier + applique assortie) fait passer la ligne.

**Non relevé** : médiane Google Shopping FR sur `plafonnier design` (le coefficient du vault se calcule contre elle, pas contre lumeers), délai affiché vers la France, poids et gabarit des colis.

## 6. Gates

- **V6 (charge émotionnelle) : 2/3, passe.** Écart de prix acquis (×10 sur le même objet, relevé c6). Parole : 11 avis FR distincts du 23/09 au 12/10 chez Atelier Loupiote racontent l'effet, pas l'objet. Trois retenus :
  - 2026-10-12 « Des pièces qui embellissent la pièce. J'adore. » https://fr.trustpilot.com/reviews/6acd019916edfb84eb197085
  - 2026-09-23 « une superbe lampe qui fait un rendu magnifique dans notre salon [...] nous en avons commandé deux autres pour notre entrée. Nous n'avons que des compliments. » https://fr.trustpilot.com/reviews/6ab405a5a662d42e4b5a2fc1
  - 2026-09-28 « Le rendu est superbe et l'effet design est proche de l'effet Waouh ! » https://fr.trustpilot.com/reviews/6aba9b350e85e61e036c3cee
  - Appartenance : non relevée.
- **HALAL images : propre.** Un luminaire se photographie sans personne.
- **Électrique : marquage CE (basse tension, CEM) et opérateur responsable dans l'UE (règlement GPSR 2023/988) obligatoires.** Un avis lustria du 02/10 : « les luminaires vendus ne sont pas aux normes CE ». Bloquant tant que le fournisseur ne fournit pas la déclaration UE de conformité.

## 7. Le vrai piège de la niche, lu dans les avis

Les dropshippers qui gagnent sur Google brûlent la confiance : **lumeers 2,6/5 sur 1 038 avis, neutralighting 2,1/5, lustria 3,6/5**, Atelier Loupiote 3,8/5 (délais et SAV en panne cet été). Motifs qui reviennent, tous datés de l'été 2026 :

- « J'ai retrouvé exactement le même plafonnier à 38 euros ailleurs alors que je l'ai payé 179 ici. » (lustria, 05/09)
- « le lustre est livré avec un câble électrique qui n'est même pas dénudé » (lustria, 26/09)
- « fiche produit annonçait une livraison gratuite sous 4 à 8 jours » puis expédition de Chine (lumeers, 18/09)
- « Le soi-disant cristal est du plastique. » (lustria, 12/10)

Chacun de ces motifs est **interdit par le gate HALAL** (description vraie, délai annoncé et respecté, transparence sur l'expédition). Le marché est donc ouvert par le haut : la demande est prouvée, et les acteurs qui la captent la trahissent.

**Positionnement qui en découle** : luminaire design « tel que décrit ». Matière réelle écrite (verre ou acrylique, jamais « cristal » pour du plastique), délai réel annoncé, câblage prêt à poser, déclaration CE disponible, échantillon reçu et photographié avant toute mise en ligne. Ne pas vendre un produit qu'un client retrouve à l'identique à 38 € en deux clics : choisir des modèles du tier haut AliExpress (verre soufflé, laiton, pierre), pas les best-sellers à 20 €.

## 8. Ce qui reste à relever avant le BRIEF

1. Médiane Google Shopping FR `plafonnier design` et `suspension design` (coefficient du vault).
2. Délai affiché et poids sur 5 fiches AliExpress du tier visé (Chrome visible, la fiche passe le reCAPTCHA).
3. Lire les créas Google de lumeo-creative et lumeers : générique ou brandé.
4. SERP fraîche `plafonnier` : lelumineux.fr fermé ou non.
5. Déclaration CE + opérateur UE : demander aux 3 fournisseurs retenus avant la commande d'échantillons.
6. Anti-doublon : niche absente du DASHBOARD, présente dans les réserves c6/c8 (veille du 21/08), rouverte ici sur donnée nouvelle.

## Outillage de la campagne

- 2 500 annonces Google (2 500 crédits) + 150 boutiques (600 crédits) + 6 domaines (182 crédits). Solde API 485 crédits le 14/10, reset le 15/10.
- MCP Playwright en panne (extension introuvable) : Playwright Python en venv scratchpad sur le Chromium 1234 en cache.
- Trustpilot refuse le curl (page de 991 octets) : Chromium visible, lecture de `__NEXT_DATA__`.
