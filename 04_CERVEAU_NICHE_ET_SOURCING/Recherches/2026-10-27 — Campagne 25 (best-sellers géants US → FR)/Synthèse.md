# Campagne 25 : best-sellers des géants US (>1M visites) → grille Google FR

> Ouverte le 2026-10-27 sur la demande de Raji : « regarde les meilleurs sites avec plus d'un million de trafic par mois aux États-Unis et dans le monde, leurs collections jardinage, décoration d'intérieur et d'extérieur, leurs meilleures ventes, pour déterminer un produit à lancer en France avec des concurrents en France ».
> Choix validés à l'ouverture : vivier Shopify + géants retail, grille Google classique (tête ≥ 8 000, grappe ≥ 30 000, médiane Shopping ≥ 150 €, spécialiste Shopify en SERP), et la reco finale se compare au papier peint panoramique de la campagne 24.
> Classeur : `Recherche.xlsx` (format ECOM BOSS intact, colonnes R-V ajoutées). Données brutes : `_donnees/`.

## Verdict en une ligne

**Le vivier des géants ne produit aucune niche Google FR : 9 familles criblées, 9 mortes. La recommandation n°1 reste le papier peint panoramique sur mesure (campagne 24), inchangée.** Seule nouveauté réelle : le **tapis lavable** (modèle Ruggable) entre en veille comme candidate META.

## 1. Le vivier (TrendTrack, 27/10, 400 crédits)

`shops/query`, catégories déco/ameublement/luminaire/jardin, ≥ 1 M visites/mois :

- **50 boutiques marché principal US** (`shops_us_1M.json`) : IKEA 250 M, Sam's Club, QVC, Anthropologie 32,9 M, Pottery Barn 16,5 M, West Elm 13,2 M, Crate&Barrel 13,1 M, World Market 10,3 M… Les purs players notables : rugs.com 6,2 M, Displate 4,8 M (3 192 ads Meta), **Ruggable 4,4 M (812 ads Meta)**, RugsUSA 3,1 M, **Povison 7,1 M (2 812 ads Meta)** et Homary 2,9 M (meuble DTC chinois), Lamps Plus 2,9 M.
- **27 boutiques hors US** (`shops_world_1M.json`) : surtout des enseignes EU (home24, JYSK, Kave Home, Westwing, vidaXL, et côté FR idmarket, Centrakor, Mondial Tissus — des concurrents, pas un vivier). Trois anomalies à trafic invraisemblable (lustrenestpicks, mercalune, corakio) se sont révélées être des généralistes de drop allemands à fausse urgence permanente et un site de masques cosmétiques : écartés, et leur trafic TrendTrack n'est pas fiable.

**Structure du vivier US, la vraie leçon : à > 1 M de visites, le rayon déco n'a que quatre espèces — enseignes (inimitables), marques (Philips Hue, Yankee, Benjamin Moore), usines chinoises en direct (Povison, Homary, VEVOR), et TAPIS (3 sites > 3 M).**

## 2. Les meilleures ventes relevées

- **Amazon US Best Sellers** (Chrome visible, l'interstitiel « Continue shopping » se clique) — déco : cadres photo, tapis de bain, **tapis lavables (4 entrées top 18)**, **rideaux occultants (3 entrées top 11)**, bougies/diffuseurs, inserts de coussin, **lampe chauffe-bougie** (#12, montée récente) ; luminaire : bougies LED, rubans Govee, solaire extérieur ; jardin : anti-nuisibles, déco Halloween, VEVOR — rien de premium.
- **RugsUSA** (`?sort_by=best-selling`) : jute et lavables 29-59 $ d'entrée. **Ruggable best-sellers** : housses lavables 119-1 399 $.
- Pottery Barn / West Elm / Crate&Barrel / CB2 / Anthropologie / Lamps Plus : **Akamai bloque curl ET headless ; en Chrome visible, l'IP française géo-redirige vers leurs sites UK.** Non relevés — le best-seller agrégé d'Amazon US couvre le signal.
- Homary / Povison : coquilles JS, produits non extraits ; sans importance, le meuble est kill-list.

## 3. Le crible FR (Ubersuggest locId 2250 + Google Shopping, 27/10)

| Famille | Tête FR | Volume | SD | Médiane Shopping | Colonne tueuse |
|---|---|---|---|---|---|
| Tapis lavable | `tapis lavable` | **4 400** | 11 | à relever | **V1** (< 8 000) |
| Rideau occultant | `rideau occultant` | 49 500 | **37** | **44,90 €** (127 prix) | **SD + SERP enseignes + G8** |
| Lampe chauffe-bougie | `lampe chauffe bougie` | **2 900** | 21 | à relever | **V1 + V7** (pic déc ×20) |
| Cadre photo | `cadre photo` | 49 500 | 34 | **10,50 €** (76 prix) | **G8** |
| Tapis de bain | `tapis de bain` | 18 100 | 27 | **12,60 €** (147 prix) | **G8** |
| Lampe solaire ext. | `lampe solaire exterieur` | 27 100 | 34 | à relever | **V7** (creux 37 % du pic) |
| Housse de coussin | `housse de coussin` | 9 900 | **43** | à relever | **SD** |
| Poster métal (Displate) | `tableau deco` | 9 900 (c24) | 41 (c24) | à relever | **V1 + SD** (précédent c24) |
| Meuble (Povison/Homary) | — | — | — | — | **kill-list c18** (coefficient) |

SERP `rideau occultant` (cache Ubersuggest 04/08) : **centrakor n°1 avec 12 946 clics, IKEA 2e, Leroy Merlin 3e** — zéro Shopify niché dans le top 3, le premium du rayon est le sur-mesure (un autre métier). Google Trends non relevé (soft-ban IP), séries Ubersuggest nommées comme proxy.

## 4. Gates

- **HALAL images à l'intake** : tapis et rideaux se photographient sans personne — propre ; mort sur d'autres colonnes de toute façon.
- Aucune ligne n'a atteint le sourcing : pas de relevé AliExpress ni de coefficient cette campagne.

## 5. Recommandation (comparaison demandée à l'ouverture)

1. **Papier peint panoramique sur mesure — reco n°1 maintenue** (campagne 24) : 49 500, SD 33, Shopping 45 €/m² (~360 € le mur), muralconcept n°1 de SERP avec 776 j de Google Ads, Beibehang ×5,3, 53 % nets, zéro contrainte électrique, images par nature halal. **Prochain geste : les 5 relevés restants de c24** — plancher 4murs/Leroy Merlin au m², délai Beibehang ≤ 30 j, échantillon, droits des visuels (jamais le catalogue fournisseur), fiabilité Beibehang.
2. **Lustre salon** reste n°2 (c24 v2), bloqué par CE + GPSR.
3. **Tapis lavable** en veille META : trois sites US > 3 M et 812 ads Meta chez Ruggable prouvent une niche d'interruption ; la tête Google FR (4 400) ne la porte pas. À instruire en grille cerveau 05 si une campagne Meta s'ouvre. Concurrents FR à identifier à ce moment-là, au navigateur.

## Outillage de la campagne

- TrendTrack API : 400 crédits (2 pages shops/query), solde 20 822 au 27/10 (reset 15/11, plan passé à 30 000/mois).
- Ubersuggest : 8 rapports (overview ×7, suggestions ×1, SERP cache ×1).
- MCP Playwright toujours en panne (extension introuvable) ; headless CDP bloqué par Akamai → **Chrome visible profil neuf** (port 9342), y compris pour Google Shopping (3 requêtes, zéro captcha) et l'interstitiel Amazon.
- Géo-redirections : les sites Williams-Sonoma servent leur version UK à une IP française — un relevé US exigerait un proxy US.
