---
type: recherche
date: 2026-10-27
source: SEMrush Keyword Magic Tool, base France, API interne ideas.GetKeywords, 100 premières lignes par graine (tri par volume)
tags: [idees-niche, semrush, google-ads, maison, vente-en-lot, panier-moyen]
---

# Grande recherche : produits maison achetés par plusieurs (2026-10-27)

Demande de Raji : chercher tous les produits de maison et de déco intérieure qui se vendent par plusieurs, pour faire monter le panier moyen. Hub : [[00_Cerveau NICHE]]. Suite de [[2026-10-27 — Idées petits produits déco vendus en lot (SEMrush FR)]].

## Méthode

- **180 graines** réparties par pièce : revêtements, cuisine, salle de bain, chambre, salon, luminaires, mobilier, entretien, sols, fenêtres. Chaque graine porte trois repères posés à la main : achat par plusieurs (L = par nature, P = possible, U = à l'unité), taille du colis (p, m, g) et catégorie.
- Pour chaque graine, SEMrush donne les **100 premières lignes** par volume. On retire les enseignes et les recherches d'information, puis on regroupe les variantes (accents, pluriels, ordre des mots).
- **Famille** = somme des 100 premières lignes une fois regroupées. C'est un indicateur de taille, pas un total : une grosse famille est tronquée.
- **Pub par client** = CPC pondéré × 200 (méthode de Bilal : 1 vente pour 200 clics). Le CPC est en dollars.
- `topics_enabled: true` renvoie 0 ligne pour certaines graines (`tabouret de bar`, `moulure murale`…). Elles ont été retirées avec `topics_enabled: false`.

Données : `_donnees-grande-recherche-maison-2026-10-27/` (`raw.json`, `synthese.csv`, `all.txt` trié par famille, scripts).

## Classement : achetés par plusieurs, clic bon marché, gros volume

| # | Produit | Pourquoi par plusieurs | Tête (vol./mois · CPC) | Famille | Pub par client | Colis |
|---|---|---|---|---|---|---|
| 1 | **Table de chevet** | une de chaque côté du lit | 90 500 · 0,28 $ ; « lot de 2 » 3 600 · 0,17 ; « suspendue » 6 600 | 170 530 | ~56 $ | moyen (suspendue : petit) |
| 2 | **Lampe de chevet** | par paire | 40 500 · 0,24 $ ; « tactile » 4 400 · 0,14 ; « sans fil » 3 600 | 80 370 | ~46 $ | petit |
| 3 | **Applique murale** | par paire (chambre, couloir) | 49 500 · 0,33 $ | 132 320 | ~66 $ | petit |
| 4 | **Rideau thermique / occultant** | par paire et par fenêtre | thermique 33 100 · 0,27 $ ; occultant 33 100 · 0,40 ; tringle sans percer 12 100 · 0,10 | 297 600 (famille rideau) | ~60 $ | petit, souple |
| 5 | **Tabouret de bar** | par 2 ou 4 | 49 500 · 0,37 $ | 92 970 | ~74 $ | moyen à gros |
| 6 | **Chaises de salle à manger** | par 4 ou 6 | 27 100 · 0,31 $ ; « lot de 4 » 2 900 · 0,22 ; « lot de 6 » 2 900 · 0,23 | 54 040 | ~62 $ | gros |
| 7 | **Lambris PVC** | au m² | 9 900 · **0,11 $** (le clic le moins cher de l'export) | 32 990 | ~22 $ | long |
| 8 | **Pierre de parement** | au m² | 8 100 · 0,25 $ (+ extérieur 8 100, intérieur 4 400) | 27 500 | ~46 $ | moyen, à vérifier |
| — | Carrelage adhésif (rappel) | packs de feuilles | crédence adhésive 9 900 · 0,18 $ | ~63 000 (export complet) | ~35 $ | petit |

**De saison (hiver), mais panier bas** : boudin de porte 9 900 · 0,17 $, bas de porte isolant 3 600, rideau thermique (déjà au n° 4).

## Écartés

- **Clic trop cher pour le panier** (pub par client de 100 $ et plus) : oreiller (40 500 · 0,65), bougie (40 500 · 0,57), cadre photo (40 500 · 0,81), poster (0,70), mug (0,65), serviette de bain (0,62), couteau japonais (0,63), taie d'oreiller en soie (14 800 · 0,58), détecteur de fumée (0,52), gazon synthétique (0,96).
- **Gros volume, mais acheté à l'unité** : fauteuil (90 500), poubelle (74 000), porte-manteau (40 500), pommeau de douche (33 100), miroir mural (14 800).
- **Volume trop faible** : poignée de meuble, miroir adhésif, parquet adhésif, film pour meuble, revêtement mural adhésif, sticker d'escalier.
- **Bruit** : `lino` (Lino Ventura), `corbeille` (corbeille iPhone, soutien-gorge).

## Lecture

- **La chambre ressort en bloc.** Table de chevet, lampe de chevet et applique murale s'achètent toutes par paire, avec des clics à 0,24-0,33 $. Une commande « paire de tables + paire de lampes » dépasse facilement 200 €.
- **Le rideau thermique a la saison pour lui** : l'hiver et les factures de chauffage arrivent fin octobre. La tringle sans perçage (12 100 · 0,10 $) se vend avec, ce qui fait monter le panier. Le risque : un produit courant, vendu pas cher sur Amazon.
- **Les enseignes pèsent 15 à 22 %** sur la table de chevet, le tabouret de bar et les chaises (IKEA, But, Maisons du Monde). Ce sont des marchés où les gens comparent avec la grande surface.
- Rien n'est encore vérifié côté concurrents en pub (Transparency), prix de marché, sourcing et poids.

## Correction de Raji (2026-10-27) : le CPC SEMrush n'élimine pas

Raji le rappelle : le CPC de SEMrush est une estimation, souvent fausse. Il sert d'indice, pas de critère d'élimination. Le vrai prix du clic se lit dans le Planificateur de mots clés de Google Ads (enchère haut de page, basse et haute), ou se mesure en test. Les produits écartés plus haut pour leur seul CPC (oreiller, bougie, cadre photo, mug, serviette de bain) restent donc à revérifier.

## Mode : accessoires sans taille, donc peu de SAV (2026-10-27)

48 graines de plus : `seeds-mode.tsv`, `raw-mode.json`, `all-mode.txt`. En mode, la taille est la première cause de retour, donc on cherche des accessoires sans taille. Les familles sont gonflées par les recherches de marque (Gucci, Lacoste, Hermès, Louis Vuitton, Casio, Garmin…), que le filtre n'enlève pas. Vendre ces marques serait de la contrefaçon. Seules les têtes génériques comptent.

| Produit | Tête générique (vol./mois · CPC SEMrush) | Taille ? | Par plusieurs ? |
|---|---|---|---|
| Sacoche homme | 60 500 · 0,25 $ | non | non (cadeau) |
| Montre homme | 90 500 · 0,34 $ (inclut les connectées) | bracelet réglable | non |
| Bracelet homme | 74 000 · 0,47 $ | réglable | lots, parures |
| Boucles d'oreilles | 49 500 · 0,44 $ | non | parures |
| Bracelet femme | 49 500 · 0,40 $ | réglable | lots |
| Casquette homme | 40 500 · 0,29 $ | réglable | non |
| Porte-cartes | 33 100 · 0,33 $ (homme 18 100) | non | coffret |
| Ceinture homme | 33 100 · 0,35 $ | se coupe (ceinture automatique) | non |
| Portefeuille homme | 27 100 · 0,38 $ | non | coffret |
| Bonnet | 27 100 · 0,42 $ (homme 14 800) | non | non |
| Chaussettes | 18 100 · 0,36 $ | larges (39-42, 43-46) | oui, par lots |
| Trousse de toilette homme | 18 100 · 0,36 $ | non | coffret |
| Bijoux acier inoxydable | 18 100 · 0,37 $ | non | parures, lots |
| Sac à main | 14 800 · 0,21 $ | non | non |
| Sac bandoulière homme | 12 100 · 0,26 $ | non | non |

Gate HALAL : aucune femme sur les images (les bijoux et les sacs femme se montrent posés à plat ou sur buste), aucun produit de marque, matière décrite vraie (similicuir et non « cuir »). Les bijoux en or pour homme passent au gate avant d'être retenus.

## Mobilier (2026-10-27)

52 graines de plus : `seeds-mobilier.tsv`, `raw-mobilier.json`. En mobilier, le prix unitaire (150 à 800 €) suffit à payer la pub, même avec un clic à 0,50 $. Le lot n'est donc plus nécessaire. La façon de vendre « par plusieurs » est l'**assortiment** : plusieurs meubles de la même finition, pour la même pièce.

| Produit | Tête (vol./mois · CPC SEMrush) | Variantes utiles | Remarque |
|---|---|---|---|
| Meuble TV | 135 000 · 0,28 $ | suspendu 27 100 · bois 14 800 | même pièce que la table basse d'Estrora |
| Meuble salle de bain | 135 000 · 0,34 $ | vasque 22 200 | céramique et plomberie : casse et SAV |
| Coiffeuse | 110 000 · 0,18 $ | coiffeuse meuble 22 200 · miroir coiffeuse 14 800 | « coiffeuse » désigne aussi le métier : la tête est ambiguë |
| Canapé convertible | 110 000 · 0,49 $ | d'angle convertible 49 500 | caplia.fr en pub (campagne 18) ; colis lourd |
| Commode | 60 500 · 0,21 $ | chambre 33 100 · 0,19 | |
| Table ronde extensible | 49 500 · 0,33 $ | à manger extensible 14 800 | colis lourd |
| Lit coffre | 49 500 | 160×200 49 500 · 0,52 | tailles de lit |
| Table basse ronde | 27 100 · 0,23 $ | bois 6 600 | |
| Meuble d'entrée | 27 100 · 0,23 $ | | |
| Colonne salle de bain | 22 200 · 0,16 $ | | |
| Tête de lit | 18 100 · 0,27 $ | 140 9 900 · 160 8 100 | tailles de lit |
| Miroir sur pied | 18 100 · 0,21 $ | | fragile |
| Paravent intérieur | 14 800 · 0,18 $ | | |
| Meuble à chaussures | 14 800 · 0,18 $ | | |
| Tables gigognes | 12 100 · 0,31 $ | table basse gigogne 9 900 | vendues par 2 ou 3 par nature |

Écartés pour l'ambiguïté : `bureau` (Bureau Vallée), `bibliothèque` (lieux), `bar`, `buffet` (restaurants), `console` (Search Console), `desserte` (dessert).

### Petit mobilier moins cher (30 à 150 €)

36 graines de plus : `seeds-petit-mobilier.tsv`, `raw-petit-mobilier.json`. Un meuble moins cher laisse moins de marge, donc le clic doit être plus bas. Avec l'équation de Bilal, un produit à 100 € laisse environ 45 € de marge : le clic doit rester sous ~0,22 €.

| Produit | Tête (vol./mois · CPC SEMrush) | Par plusieurs ? |
|---|---|---|
| Table de chevet + table de nuit | 90 500 · 0,28 $ + 27 100 · 0,28 $ ; « pas cher » 3 600 · 0,19 | oui, par paire |
| Porte-manteau | 40 500 · 0,24 $ (mural 22 200) | non |
| Escabeau | 27 100 · 0,21 $ (3 marches 12 100) | non, utilitaire |
| Meuble WC | 22 200 · 0,15 $ | non |
| Console d'entrée | 22 200 · 0,26 $ | non |
| Tabouret | 22 200 | par 2 ou 4 |
| Desserte cuisine | 18 100 · 0,24 $ | non |
| Pouf salon | 18 100 · 0,25 $ | non |
| Paravent intérieur | 14 800 · 0,18 $ | non |
| Meuble à chaussures | 14 800 · 0,18 $ | non |
| Chiffonnier | 12 100 · 0,24 $ | non |
| Valet de chambre | 12 100 | non |
| Coffre de rangement | 9 900 · 0,22 $ | non |
| Meuble micro-ondes | 8 100 · 0,16 $ | non |

## Prochaines étapes

Sur choix de Raji, pour 1 à 3 produits : concurrents avec des pubs Shopping actives (une page Transparency, France, 30 jours), classement des ventes du meilleur, prix médian Shopping, puis prix fournisseur et poids.
