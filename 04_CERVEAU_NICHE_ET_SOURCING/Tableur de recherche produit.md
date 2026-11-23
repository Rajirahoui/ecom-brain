---
type: methode
title: Tableur de recherche produit — la couche d'intake, et ce qu'elle ne décide pas
cerveau: NICHE
updated: 2026-08-15
tags: [validation, intake, recherche-produit, outil]
---

# 📗 Tableur de recherche produit

> [!abstract] Ce qu'il est, ce qu'il n'est pas
> Le tableur déposé par Raji le 2026-08-15 — conservé intact en `04_CERVEAU_NICHE_ET_SOURCING/Recherches/_Template ECOM BOSS (original de Raji, intact).xlsx` — est une **couche d'intake** : le format de saisie de la phase où l'on brasse vingt à trente idées et où la grille coûterait trois heures par candidate.
> **Il ne remplace pas la grille.** Il n'a ni les sept vetos, ni le gate HALAL, et il ne rend aucun verdict daté. Il dégrossit ; la [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention|grille Google / SEO]] tranche les survivants.
> **Hub du cerveau** : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]].

---

## 1. Les quatre onglets

| Onglet | Ce qu'il porte | Qui le remplit |
|---|---|---|
| **📖 Instructions** | les critères de l'auteur du tableur, ses pièges, son code couleur | personne — c'est de la documentation |
| **🔍 Recherche Produit** | une ligne par produit, rangée par mois de découverte ; marge € et marge % auto-calculées | l'intake, phase large |
| **⭐ Top 5 à lancer** | la shortlist, avec l'ordre de lancement | après l'intake, avant la grille |
| **📊 Dashboard** | compteurs auto : produits évalués, marge moyenne, répartition par statut | personne — il se recalcule |

## 2. Où atterrit chaque critère du tableur

Le tableur porte cinq critères. Aucun ne se perd, aucun ne décide seul.

| Critère du tableur | Où il atterrit dans la grille |
|---|---|
| Volume ≥ 8 000/mois sur le mot-clé principal | **G1** — le seuil est **relevé à 15 000/mois** depuis le 2026-08-15 (formation La Meute) ; l'outil ne change pas : le tableur dit Semrush, le vault relève sur **Ubersuggest**, autorisé et opérationnel depuis le 2026-08-15 |
| Marge nette ≥ 100 € | **périmé** — remplacé le 2026-08-15 par un **taux** : 45 à 65 % de marge nette du PV HT, panier 100-300 € TTC, prix posé 5 % sous la médiane |
| Concurrence Google Ads faible ou moyenne | **G7** (économie du clic) et **G3** (difficulté) |
| Saisonnalité, lancer 4-6 semaines avant le pic | **G6** (stabilité) et le veto **V7** (saisonnière sur le canal Google) |
| Note d'opportunité ≥ 7/10 | **nulle part** — voir § 3 |

> [!warning] Le piège de la colonne marge, à connaître avant la première saisie
> L'onglet Instructions annonce « marge nette minimum 100 € », mais la colonne `MARGE €` calcule `P. VENTE − P. ACHAT` : c'est une marge **brute**, lue avant port sortant, emballage, frais de paiement et provision retours. Ce que Raji a arbitré le 2026-08-15, c'est la **nette** — donc après ces quatre postes. Un produit qui affiche 100 € dans la colonne du tableur n'atteint pas la visée : il faut viser sensiblement plus haut au prix de vente. Le seuil de rejet sous 80 € du tableur est lui aussi un seuil brut, propre à son usage de tri, et il ne remonte pas dans la grille. Détail du raisonnement et de l'écart : [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont|épreuve économique amont]] § 5.

## 3. Les deux choses qu'on ne reprend pas, et pourquoi

**La colonne « Note /10 ».** C'est une appréciation sans grille sous-jacente. L'anti-pattern n° 1 du hub interdit une décision qui ne s'adosse pas à une grille, et c'est exactement le défaut que la réconciliation du 2026-08-15 avait corrigé en remplaçant des notes « à dire d'expert » par des seuils mesurés. La colonne peut servir de tri de confort à l'intérieur du tableur ; elle ne décide rien, elle n'entre dans aucune fiche de validation, et un verdict ne la cite jamais.

**L'exemple d'offre du tableur** — « -50 % + 1 acheté 1 offert » — ne passe pas le gate HALAL tel quel. Un prix barré n'est licite que s'il correspond à un prix réellement pratiqué avant, ce qui se planifie dans la structure de prix et ne s'invente pas le jour de la promotion. Le tableur le donne comme illustration de remplissage ; il ne vaut pas modèle d'offre.

## 4. Ce qu'il apporte que la grille n'avait pas

Un format ligne-à-ligne pour la phase amont. Jusqu'ici le cerveau savait trancher une candidate en trois heures, et n'avait rien pour en brasser trente en une matinée. Le tableur occupe cette place-là, et seulement celle-là : il produit une **shortlist argumentée**, jamais un verdict.

## 5. Règles de saisie

- **Aucun chiffre inventé.** Une colonne dont la donnée n'est pas relevée reste **vide** — un tableur invite à remplir ses cases, c'est son principal danger. `VOLUME` reste vide tant qu'aucun outil de volume n'est autorisé.
- **Tout nombre relevé porte son outil et sa date**, dans la colonne `COMMENTAIRE` s'il n'a pas de colonne propre.
- **`STATUT`** suit le code du tableur : `À évaluer` · `Validé` · `Rejeté` · `Lancé`. `Validé` ne se met qu'après un verdict de la grille, pas après une impression de l'intake.
- Une candidate écartée **garde sa ligne et sa raison** : c'est la règle anti-doublon de l'étage 0, et elle vaut ici comme ailleurs.

## 6. Definition of done de l'intake

- [ ] Vingt à trente candidates saisies, une ligne chacune.
- [ ] Chaque candidate passée à l'anti-doublon (étage 0) et au gate HALAL amont (étage 1) **avant** toute recherche de volume.
- [ ] Colonnes non relevées laissées vides — aucune estimation de tête.
- [ ] Cinq candidates reportées dans l'onglet « Top 5 à lancer », chacune avec son motif de sélection écrit.
- [ ] La shortlist remontée à Raji avant d'engager les heures d'instruction.


---

## 7. Où vivent les recherches — l'organisation, décidée le 2026-08-15

Une recherche produit n'est pas un fichier, c'est une **campagne datée**. Elle vit dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/` :

```
Recherches/
├── _Gabarit — Recherche produit.xlsx        ← vierge, on le copie, on ne le remplit jamais
├── _Template ECOM BOSS (original de Raji, intact).xlsx
└── AAAA-MM-JJ — <nom du vivier>/
    ├── Recherche.xlsx                        ← le détail, une ligne par candidate
    └── Synthèse.md                           ← ce qu'on lit en premier
```

**Un dossier par campagne, pas par niche.** Une campagne produit des candidates dont la plupart meurent ; ce qui a de la valeur, c'est le vivier **et son verdict**, y compris les rejets et leur motif — c'est ce qui empêche de réinstruire deux fois la même niche. Une niche qui survit à la campagne sort ensuite vers `Niches/<niche>/`, comme le veut la constitution du vault.

**Le gabarit porte trois onglets**, dans l'ordre où on s'en sert :
1. **⚖️ Critères en vigueur** — les seuils du moment, écrits dans le fichier lui-même. Une campagne relue dans six mois doit dire contre quoi elle a été jugée.
2. **🔍 Candidates** — une ligne par niche, 21 colonnes. Les cellules **jaunes** se saisissent, les **grises** se calculent (prix de vente cible, PV HT, prix d'achat maximum, marge nette en euros et en %, coefficient).
3. **⭐ Synthèse** — le classement, une phrase par niche, et la section « ce qui reste à vérifier ».

**La Synthèse.md porte une ligne « Rentabilité » dans le tableau des retenus** (« Les trois retenus »), obligatoire depuis le 2026-11-22, avec la même écriture que la colonne du tableur (§ 9) pour que Cortex la colore : `✓` en vert, `✗` en rouge. Canal Google : le CAC prévu aux deux bornes contre le CAC max, par exemple `✓ Rentable à 2 % (CAC 20 € à 2 %, 80 € à 0,5 % ; CAC max 25 €)`. Canal Meta : le ROAS de point mort contre le seuil de 2 (décision de Raji du 2026-11-22), par exemple `✓ Rentable (ROAS point mort 1,43 ≤ 2)` ou `✗ Pas rentable (ROAS point mort 2,5 > 2)`. Une donnée manquante s'écrit `à calculer : <ce qui manque>`, jamais un chiffre supposé. La ligne se place juste sous « Coefficient » ; le chapeau « Verdict en une ligne » reprend le ✓ ou le ✗ du premier retenu.

**`candidats.json`, le fichier lu par Cortex** : chaque dossier de campagne porte aussi `candidats.json`, écrit par `_Scripts/candidats_json.py` (jamais à la main) depuis `_donnees/rows.json` et `_donnees/fiches.json`, puis contrôlé par `verifier` : un chiffre sans outil ni date est refusé. Contrat et schéma : en-tête du script ; marche à suivre : [[04_CERVEAU_NICHE_ET_SOURCING/Recette recherche produit (Assistant)]].

**Règle de saisie, la même que partout** : une colonne dont la donnée n'est pas relevée reste **vide**. Un tableur invite à remplir ses cases, c'est son principal danger.

> [!check] Trois décisions de Raji du 2026-08-16 — la forme du tableau change
> **Une ligne = une niche, jamais un produit.** Quatre lignes oreiller/coussin, c'est UN site avec des collections, pas quatre niches. La ligne porte le **mot-clé de niche** (colonne mot-clé), le produit héros en titre, et le reste du catalogue — avec ses liens fournisseur — dans le commentaire. Le compte des « 40 » se fait en niches distinctes.
> **Tout obligatoire.** Une niche n'entre au tableau qu'**instruite à 100 %** — toutes les colonnes relevées, y compris lien fournisseur, poids, plancher détail, Trends. Pas de ligne « à relever ». Conséquence assumée : 2-3 niches par session, pas 10. Une candidate pressentie mais non instruite vit dans le ledger de session, pas dans le tableau.
> **Problème-solution en option ++.** Viser des niches **émotionnelles** même en recherche intentionnelle Google : plus le problème est gros, plus la solution se vend. Deux colonnes au tableau : « PROBLÈME RÉSOLU » (une phrase — qui souffre de quoi) et « CHARGE ÉMOTIONNELLE /3 » (0 = plaisir/confort · 1 = inconfort · 2 = problème réel · 3 = douleur/honte/peur quotidienne). Ce n'est **pas un veto** — une niche à 0 peut passer si tout le reste est vert — mais le tri des candidates se fait dessus, et le vivier se construit en priorité dans les marchés à douleur (santé homme, sommeil, dos/posture, bébé, animaux). Convergence : c'est la même intuition que le veto V6 (charge émotionnelle) de la grille — V6 exige des traces *mesurées*, la colonne /3 est le pré-tri d'intake.

## 8. Campagnes menées — à lire avant d'ouvrir la suivante (anti-doublon)

| Campagne | Vivier construit sur | Instruites | Retenues | Ce qu'elle a démontré |
|---|---|---|---|---|
| `2026-08-15 — Équipement de marque grand public` | le **prix** (panier assez haut pour porter 100 € nets) | 5 | 0 | Un seuil de marge en euros par unité force un panier élevé, et tout panier élevé FR est déjà tenu — contrat exclusif, certification, vente directe du fabricant, importateur unique. Le filtre de vivier était le fautif, pas les instructions. |
| `2026-08-15 — Catégories sans hiérarchie de marque` | l'**absence de marque dominante** | 5 | 0 | Le correctif marche (test de marque passé, 22 % d'écart entre revendeurs) mais un second mur suit : sur une catégorie importée **en conteneur** par la distribution FR, le prix AliExpress **à l'unité** dépasse le plancher de détail français. D'où le **test du plancher de détail**, désormais en tête d'entonnoir. |

| `2026-09-14 — Campagne 18 (meuble et aménagement intérieur)` | l'**archétype problème → solution** sur le meuble, périmètre élargi à l'aménagement | 28 | **0** | Le meuble ne meurt pas au plancher de détail — sur ce rayon ce sont des boutiques nichées qui fixent le prix. Il meurt sur le **coefficient** : le prix d'achat AliExpress est du même ordre que le prix de vente français, parce que le coût d'un objet volumineux est dominé par le transport (lit gigogne ×1,05, lit coffre ×1,90, bureau d'angle ×3,37 — aucun n'atteint ×4). Et le sur-mesure se retourne : les niches qui échappent au plancher (lit escamotable, volet roulant solaire) meurent parce que la **catégorie est absente d'AliExpress**. Ce que personne n'importe en conteneur, personne ne le fabrique pour la vente à l'unité. |

| `2026-09-16 — Campagne 19 (objet compact à forte densité de valeur)` | l'**inverse du meuble** : un objet léger et cher, dont le prix ne soit pas fait de port | 19 | **0** | Le compact renverse le problème du meuble sans le résoudre : **lourd → pas d'arbitrage, léger → pas de panier**. `traceur gps` (27 100, SD 21, un spécialiste à DA 21 en 3ᵉ position devant Amazon) meurt à 92,99 € de médiane, sept euros sous le plancher ; `pistolet de massage` à 59,99 €. La seule ligne à passer la marge au seuil écrit, `cheminee ethanol` (achat HOMCOM 80,16 € contre 98,10 € d'achat max, 18 % sous la limite), tombe sur V7 : 3 600 en juin contre 74 000 en novembre. **Le seuil de marge a été arbitré ce jour-là** : la règle écrite (45-65 % net, coefficient ×2,5 à ×5,5) l'emporte sur le ×4 de la campagne 17. Et le verrou mesuré sur les deux campagnes est ailleurs : **36 têtes sur 115 meurent uniquement sur le plancher de volume de 15 000, dont 18 à difficulté ≤ 25 en intention transactionnelle.** |

**Table à jour au 2026-11-23** (sortie de `python3 _Scripts/candidats_json.py lister`, à recoller à chaque nouvelle campagne ; la table du dessus garde le détail des enseignements, celle-ci compte les 29 dossiers lus ; `?` = canal non renseigné) :

| Campagne | Canal | Candidats | Retenus | Écartés |
|---|---|---|---|---|
| Campagne 3 | google | 30 | 0 | 27 |
| 2026-08-15 — Catégories sans hiérarchie de marque | ? | 0 | 0 | 0 |
| 2026-08-15 — Équipement de marque grand public | google | 8 | 0 | 7 |
| Campagne 4 | google | 30 | 0 | 25 |
| Campagne 5 | google | 18 | 0 | 17 |
| Campagne 6 | google | 97 | 0 | 87 |
| Campagne 7 | google | 70 | 1 | 59 |
| Campagne 10 | google | 0 | 0 | 0 |
| Campagne 11 | google | 34 | 0 | 22 |
| Campagne 8 | google | 10 | 2 | 8 |
| Campagne 9 | google | 31 | 0 | 18 |
| Campagne 12 | ? | 0 | 0 | 0 |
| Campagne 13 | ? | 0 | 0 | 0 |
| Campagne 14 | google | 23 | 0 | 21 |
| Campagne 15 | google | 21 | 0 | 0 |
| Campagne 16 | google | 34 | 0 | 23 |
| Campagne 17 | ? | 0 | 0 | 0 |
| Campagne 18 | google | 28 | 0 | 28 |
| Campagne 19 | google | 19 | 0 | 19 |
| Campagne 20 | ? | 0 | 0 | 0 |
| Campagne 21 | google | 24 | 0 | 24 |
| Campagne 22 | google | 44 | 0 | 32 |
| Campagne 23 | double | 0 | 0 | 0 |
| 2026-10-11 — Doudou-nounours et plaid | ? | 0 | 0 | 0 |
| Campagne 24 | google | 8 | 1 | 4 |
| Campagne 25 | google | 10 | 1 | 9 |
| Campagne 26 | google | 13 | 2 | 11 |
| Campagne 27 | meta | 12 | 2 | 9 |
| Campagne 28 | meta | 16 | 4 | 5 |

**Douze niches sont donc déjà mortes avec leur motif** : adoucisseur d'eau, sondeur pêche, télescope, détecteur de métaux, imprimante 3D, cave à vin, ruche, bureau assis-debout, poulailler, rangement d'atelier, aquariophilie, traitement de l'air. On n'y retourne pas sans donnée nouvelle. Motifs ligne à ligne dans le `Recherche.xlsx` de chaque campagne.

**Ce que les deux campagnes disent ensemble sur la construction du vivier** : filtrer sur le prix sélectionne les catégories que les marques tiennent ; filtrer sur l'absence de marque sélectionne les catégories que la grande distribution importe en masse. La troisième voie n'a pas encore été essayée — les catégories que **personne n'importe en conteneur** : sur-mesure, configurable, vendu à la dimension ou au cahier des charges, accessoire de niche à faible volume unitaire.

---

## 9. Les colonnes de rentabilité, obligatoires depuis le 2026-11-22

> [!check] Décision de Raji du 2026-11-22
> Tout tableau de campagne porte, à droite, un bloc **calculé** qui rend le verdict économique en une lecture. Le client et lui ne lisent pas un calcul : ils lisent **une cellule verte ou rouge**. `_Scripts/build_recherche.py` l'ajoute d'office, selon la clé `"canal"` du JSON (`google` ou `meta`).

**Saisies (cellules jaunes, vides tant que non relevées, jamais un 0 inventé)** : `CPC (UBERSUGGEST)` (canal Google, relevé dans le même appel que le volume, outil et date au commentaire) et `FRAIS VARIABLES HT` (port sortant, emballage, frais de paiement, provision retours, en euros par unité). `P. VENTE` (colonne E) se lit **TTC**, `P. ACHAT` (colonne D) se lit **coût d'achat livré**.

**Canal Google** (méthode : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 3 et § 5 bis)

| Colonne (grise) | Formule | Source |
|---|---|---|
| PV HT | `P. VENTE ÷ 1,2` | TVA française |
| CONTRIBUTION | `PV HT − P. ACHAT − FRAIS VARIABLES` | § 2 |
| CAC MAX | `CONTRIBUTION − 45 % × PV HT` | § 5 bis (marge avant publicité moins 45 % du PV HT) |
| CAC PRÉVU à 0,5 % | `CPC ÷ 0,005` | § 2 et § 3, borne basse |
| CAC PRÉVU à 2 % | `CPC ÷ 0,02` | § 2 et § 3, borne haute |
| CONVERSION MINI | `CPC ÷ CAC MAX` | § 5 bis, à comparer au réel FR de 1 à 2,5 % |
| RENTABILITÉ | voir ci-dessous | § 3 et § 5 bis |

**Lecture de RENTABILITÉ**, dans cet ordre :
- `✓ Rentable aux deux bornes` : CAC prévu à 0,5 % ≤ CAC max (GO économique).
- `✓ Rentable à 2 %` : tient à 2 % mais pas à 0,5 % (Pari : le mot s'écrit dans la fiche).
- `✗ Conversion mini > 2,5 %` : la conversion exigée dépasse le réel FR, la niche n'est pas lançable en payant.
- `✗ Pas rentable` : échec aux deux bornes, ou CAC max nul ou négatif. Ce n'est pas un Stop : c'est l'étape leviers du § 3 de l'épreuve, qui rejoue le calcul en entier sur le panier obtenu. Une donnée approximative ne tue pas seule.
- Case vide : le CPC, le prix d'achat ou les frais manquent. Rien ne se suppose.

La marge nette visée est tenue à son plancher de 45 % (§ 5 de l'épreuve : 45 à 65 %). Un verdict vert à 45 % ne dit pas que 65 % est atteint.

**Canal Meta** (méthode : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges` (6) et (7), et la grille impulsion). Pas de CPC de mot-clé : le coût se lit en CPM et en taux d'accroche, que le tableur ne relève pas.

| Colonne (grise) | Formule | Source |
|---|---|---|
| PV HT, CONTRIBUTION, CAC MAX | identiques au canal Google | idem |
| ROAS DE POINT MORT | `PV HT ÷ CONTRIBUTION` | fiches calcul marges (7) |
| RENTABILITÉ | `✓ Rentable (ROAS point mort ≤ 2)` si ROAS de point mort ≤ 2, sinon `✗ Pas rentable (ROAS point mort > 2)` (contribution nulle ou négative : ✗) ; case vide si une entrée manque | décision de Raji du 2026-11-22 |

**Seuil Meta** : ROAS de point mort ≤ 2, décision de Raji du 2026-11-22. Il est codé dans `_Scripts/build_recherche.py` (`SEUIL_ROAS_META`). Le vault n'avait aucun seuil avant cette date ; le reporter aussi dans `05_CERVEAU_META_ADS/Strategies_Achat_Media/Regles_Scaling_et_Budgets` (champ `roas_min` du plan de lancement) reste à faire par le cerveau Meta.

**Couleur** : vert pour `✓`, rouge pour `✗` (mise en forme conditionnelle sur la colonne RENTABILITÉ). `
