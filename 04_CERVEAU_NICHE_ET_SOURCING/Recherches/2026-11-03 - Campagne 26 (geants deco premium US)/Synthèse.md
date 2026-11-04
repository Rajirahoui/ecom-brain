# Campagne 26 : géants déco premium US, grille Google FR

> Ouverte le 2026-11-03 sur la demande de Raji : « une recherche produit pour la décoration d'intérieur, tu peux même reprendre les produits qu'on a déjà analysés mais avec tout ce qu'on sait maintenant, regarde sur les sites comme An[thropologie] ».
> Choix validés à l'ouverture : vivier = les géants déco premium US que la campagne 25 n'avait PAS pu lire (Anthropologie, Pottery Barn, West Elm, Crate&Barrel, CB2, Lamps Plus), canal = grille Google inchangée (tête ≥ 15 000, pas Informational, médiane Shopping ≥ 150 €, spécialiste Shopify en SERP).
> Classeur : `Recherche.xlsx` (format ECOM BOSS intact, colonnes R à AB ajoutées, 13 lignes, 0 case vide). Données brutes : `_donnees/`.

## Verdict en une ligne

**Le verrou technique de la campagne 25 est levé et le vivier premium a parlé : la lumière et le tapis sont les deux seules familles déco à panier élevé chez les géants US, et en France une seule des deux survit à la grille. La reco n°1 reste le papier peint panoramique, mais elle perd de la marge de manoeuvre : le plancher enseigne est enfin mesuré, et il est à 9,42-26,32 €/m² chez 4murs.**

## 1. Ce qui a débloqué le relevé (le point technique de c25)

La campagne 25 avait noté : « Pottery Barn / West Elm / Crate&Barrel / CB2 / Anthropologie / Lamps Plus : Akamai bloque curl ET headless ; en Chrome visible, l'IP française géo-redirige vers leurs sites UK. Non relevés ».

Ce qui marche, trouvé ce jour : **`firecrawl scrape --country US`, sans mode furtif**. Le rendu se fait depuis une IP US, donc ni géo-redirection ni blocage sur Anthropologie, CB2 et Crate&Barrel. Résultat : 7 pages de classements lues, 535 produits extraits avec leur prix.

Deux limites restent :

- **Pottery Barn et West Elm refusent encore** (groupe Williams-Sonoma) : ils servent leur propre page « Sorry, due to website restrictions we are unable to display the requested page », 189 et 312 octets. Non relevés, assumé.
- **Le mode furtif est refusé par la politique d'outil** (contournement de contrôle anti-robot). Tout ce qui passe par là est hors de portée, et c'est très bien : il n'y en a pas eu besoin.
- **TrendTrack ne sert à rien sur ces boutiques** : `/v1/shops/<uuid>/products` rend 0 produit pour Anthropologie. L'indexation produit de TrendTrack ne couvre que Shopify, et aucun de ces géants n'y est. C'est l'explication des fichiers `bs_*.json` vides de la campagne 25.

## 2. Ce que les géants premium vendent vraiment

Classements complets et par famille : `Best-sellers des geants premium US.md`. Le résumé qui décide :

| Rayon lu | Produits | Médiane | Lecture |
|---|---|---|---|
| CB2 lumière | 88 | **399 $** | la famille premium par excellence, de 89,95 à 1 499 $ |
| Crate&Barrel lumière | 81 | **399 $** | même étage, même amplitude |
| CB2 tapis | 26 | **739 $** | le plus gros panier du crible, 499 à 1 899 $ |
| CB2 tous rayons | 100 | 374 $ | tiré par le meuble (46 lignes, médiane 1 699 $) |
| Crate&Barrel tous rayons | 88 | 1 329 $ | 58 lignes de meuble sur 88 |
| Crate&Barrel accessoires déco | 85 | **59,95 $** | bougeoirs 19,95 $, vases 54,95 $, textile 69,95 $ |
| Anthropologie top rated | 67 | **58 $** | art de la table 17 $, textile 98 $, meuble 2 098 $ |

**La structure du rayon déco premium US, en une phrase : trois étages, et un seul est droppable.** Le meuble porte le chiffre (kill-list c18, mort au coefficient). Les accessoires font le volume en unités mais plafonnent à 60 $. Entre les deux, **la lumière et le tapis** sont les seules familles à la fois chères et légères. Le tapis ne l'est qu'en apparence : un 170x240 en laine dépasse 15 kg.

Signal secondaire utile : **Crate&Barrel place deux jetés en fausse fourrure à 179,95 $ dans son top 25**, et Anthropologie un à 98 $. Cela confirme la niche plaid déjà ouverte (Douce Veillée), ça n'ouvre rien de nouveau.

## 3. Le crible FR (Ubersuggest locId 2250 et Google Shopping, 03/11)

| Tête testée | Volume | SD | Intention | Creux/pic | Médiane Shopping | Colonne tueuse |
|---|---|---|---|---|---|---|
| `miroir mural` | 18 100 | 22 | Transactional | 45 % | **71,47 €** (142 prix) | **G8** |
| `grand miroir` | 27 100 | 21 | **Informational** | 45 % | non relevée | **intention** |
| `miroir sur pied` | 22 200 | 23 | **Informational** | 55 % | non relevée | **intention** |
| `miroir rond` | 12 100 | 18 | Transactional | 55 % | non relevée | **V1** |
| `tapis laine` | 5 400 | 22 | Transactional | 30 % | non relevée | **V1 + poids + V7** |
| `lampe a poser` | 14 800 | 27 | Transactional | 30 % | non relevée | **V1 + V7** |
| `suspension design` | 2 400 | 15 | Informational | 55 % | non relevée | **V1 + intention** |
| `verriere interieure` | 1 300 | 14 | Transactional | 55 % | non relevée | **V1** |

Google Trends non relevé (soft-ban IP toujours en vigueur) : les séries Ubersuggest servent de proxy et sont nommées comme telles.

### Le miroir méritait le détour, et il meurt quand même

C'était la seule ligne « pressentie, non instruite » laissée ouverte par la campagne 24, et le profil de SERP est exactement celui que Raji demande depuis le début : **IKEA 1er (6 941 clics), atmosphera 2e, puis souffleinterieur.com 3e, un Shopify à autorité 17**. Des généralistes, mais pas trop.

Deux relevés la tuent le même jour :

1. **Médiane Google Shopping 71,47 €** sur 142 prix (Q1 39,99, Q3 139,99). L'acheteur de `miroir mural` voit un rayon à 71 €, un miroir à 199 € y est hors marché. Même mur que `plafonnier` (44,99 €) et `etagere murale` (24,99 €).
2. **Le spécialiste de SERP n'est pas copiable** : souffleinterieur est un showroom d'ameublement à Yerres, médiane de catalogue 757 €, canapés à 5 490 €, et ses 65 miroirs vont de 140 à 890 €. Ce n'est pas un dropshippeur niché, c'est un magasin.

Les trois variantes à plus gros volume de la famille (`grand miroir` 27 100, `miroir sur pied` 22 200) sont Informational, donc rejetées quel que soit le volume.

## 4. Le relevé qui change la reco n°1 : le plancher enseigne du papier peint

C'était la réserve n°1 laissée ouverte par la campagne 10, répétée en tête des « ce qui reste à relever » de la campagne 24, jamais faite. Elle est faite.

**4murs est sur Shopify** : `/collections/papiers-peints-panoramiques/products.json` rend 250 références, prix et dimensions dans le handle, zéro crédit.

| Format 4murs | Références | Exemple | €/m² médian |
|---|---|---|---|
| Panoramique L | 133 | 159x280 cm, soit 4,45 m² à 44,95 € | **9,42 €/m²** |
| Panoramique XL | 111 | 265x270 cm, soit 7,16 m² à 69,95 € | **20,86 €/m²** |
| Panoramique XXL | 5 | 500x270 cm, soit 13,50 m² à 329 € | **26,32 €/m²** |
| Panoramique XXXL | 1 | 600x270 cm, soit 16,20 m² à 429 € | 26,48 €/m² |

Contre-vérification Leroy Merlin, trois fiches lues :

- Calanques 425x250 cm (10,63 m²) vendu 89,99 € : **8,47 €/m²**
- Chevaux Sanders&Sanders 360x254 cm (9,14 m²) vendu 104,95 € : **11,48 €/m²**
- Monde 200x310 cm (6,20 m²) vendu 289 € : **46,60 €/m²**, la queue haute des décors signés

**Ce que ça change.** La campagne 24 posait un prix de vente de 42 à 48 €/m² en s'appuyant sur une médiane Google Shopping de 45 €/m². Le chiffre reste vrai, mais il mesure le rayon des imprimeurs sur mesure, pas le prix que paie un client qui veut juste un mur panoramique : celui-là a un décor standard de 8 m² à 70 € chez 4murs.

Le calcul au plancher est sans appel. À 26 €/m² (le format XXL de 4murs, celui qui correspond à un vrai mur), un mur de 8 m² se vend 208 € TTC, soit 173 € HT ; achat Beibehang 73,52 € ; marge avant pub 100 € ; moins 65 € d'acquisition au CPC de 0,98 €, il reste **35 € nets, soit 20 %**. Mort.

La niche ne vit donc **que** si elle tient 42 à 48 €/m², c'est à dire si elle vend ce que 4murs ne fait pas : la dimension exacte du mur, l'image choisie par le client, et les grands formats. C'est défendable (muralconcept le fait à 48 €/m² avec 25 368 visites par mois et 776 jours de Google Ads, Photowall à 54 €/m²), mais la fenêtre est plus étroite que ce qu'écrivait la campagne 24, et le prix de vente n'est plus une variable d'ajustement : **sous 42 €/m², la ligne passe sous 45 % nets et meurt.**

## 5. Recommandation

1. **Papier peint panoramique sur mesure, reco n°1 maintenue, sous condition de prix.** Tête 49 500 SD 33 transactionnelle, muralconcept 1er organique avec 776 jours de diffusion, coefficient x5,3, aucune contrainte électrique, images halal par nature. Condition nouvelle : prix plancher interne à 42 €/m², positionnement sur mesure assumé face au décor standard d'enseigne. Prochains gestes, inchangés depuis c24 : délai Beibehang ≤ 30 jours, échantillon commandé et photographié, visuels propres (jamais le catalogue du fournisseur), fiabilité du fournisseur.
2. **Lustre salon, reco n°2, toujours bloquée par la conformité.** Le vivier US la renforce (la lumière est LA famille premium des géants, 169 best-sellers à 399 $ de médiane chez CB2 et Crate&Barrel) mais le veto ne bouge pas : marquage CE et opérateur UE au titre du GPSR non fournis. Tant que les trois vendeurs retenus ne produisent pas la déclaration UE de conformité, la ligne ne passe pas.
3. **Pas de troisième niche déco.** 11 familles criblées sur ce vivier, 11 mortes. Le prochain vivier se cherche hors déco, ou en grille Meta (cerveau 05) sur le tapis lavable mis en veille en campagne 25.

### Ledger des pressenties non instruites

- **Linge de lit premium** (parure, quilt) : famille forte chez Anthropologie (quilt 178 $, parure 58 $, médiane textile 98 $), tête FR non relevée. À ouvrir seulement si une campagne textile démarre.
- **Applique tableau et liseuse murale** : présentes chez CB2 (picture light 199 $) et Crate&Barrel (applique 179 $), volumes FR jamais relevés, a priori sous le plancher.
- **Tapis lavable** : toujours en veille META depuis la campagne 25, inchangé.

## Outillage de la campagne

- **Firecrawl** : 11 scrapes et 3 maps, `--country US` pour les géants, `--country FR` pour 4murs et Leroy Merlin. Solde 955 crédits sur 1 000 en début de campagne, concurrence 2 jobs.
- **TrendTrack** : 1 appel `shops/query` (4 crédits, raté : `searchType: "domain"` a rendu google.com) et 1 appel `products` à 0 crédit. Solde 29 072 sur 30 000, période jusqu'au 15/11. Les UUID des 77 géants viennent des fichiers de la campagne 25, donc sans recoût.
- **Ubersuggest** : 9 rapports (8 overview, 1 SERP en cache du 06/08). Quota jour 100, 11 utilisés.
- **Google Shopping** : 1 requête `udm=28` en Chrome visible profil neuf port 9342, aucun captcha. Script réutilisable : `_Scripts` n'a pas été modifié, le relevé vit dans le scratchpad de session.
- **MCP Playwright toujours en panne** : « Playwright Extension not found ». Le client CDP stdlib de `_Scripts/cdp_headless.py` a servi de base, en Chrome visible.
- **Shopify `/products.json`** : 4murs (250 panoramiques) et souffleinterieur (250 produits, 65 miroirs), zéro crédit, zéro quota. C'est la route la moins chère du vault pour un plancher de prix, quand l'enseigne est sur Shopify.
