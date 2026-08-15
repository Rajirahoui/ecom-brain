# Recalibrage de la grille 04 et recherche de 5 niches — design

**Statut :** arbitré par Raji le 2026-08-15, en chat. Ce document fige les décisions, il ne les rouvre pas.

## 1. Ce qui déclenche ce travail

Raji a déposé `Copie de Template-Recherche-Produit-ECOM-BOSS.xlsx` à la racine du vault et demandé qu'il serve à la recherche produit, en abaissant le plancher de volume à 8 000. Le tableur porte ses propres critères, et trois d'entre eux contredisent ou complètent la grille du cerveau 04 telle qu'elle a été arbitrée la veille.

Le tableur, dans son onglet Instructions, exige : marge nette ≥ 100 € (rejet sous 80 €), volume Semrush ≥ 8 000/mois sur le mot-clé principal, concurrence Google Ads faible ou moyenne, saisonnalité anticipée de 4-6 semaines, note d'opportunité ≥ 7/10. Il raisonne **produit** (une ligne = un produit) et **Google Ads payant** (« un seul produit à la fois »).

## 2. Les quatre décisions de Raji (2026-08-15)

### D1 — Plancher de volume : 8 000/mois FR sur le **mot-clé principal**, mesuré sur Ubersuggest

Remplace le plancher de 30 000/mois sur la **grappe cumulée nette** (arbitrage B1 du 2026-08-15, même journée).

Trois choses changent en même temps et il faut les nommer séparément : le **nombre** (30 000 → 8 000), le **périmètre** (grappe cumulée → mot-clé de tête), et rien d'autre — l'**outil reste Ubersuggest**, contre le Semrush du tableur, parce que le corpus mesure Semrush à un tiers en dessous de Google Keyword Planner (3 600 contre 5 400 sur le même mot-clé) là où Ubersuggest tombe à égalité exacte. Reprendre le seuil du tableur sans reprendre son outil est délibéré.

**Ce que la baisse coûte réellement, chiffré.** Une grappe fait couramment trois à six fois le volume de sa tête. 8 000 de tête correspond donc à un ordre de 25 000 à 50 000 de grappe brute, soit 17 000 à 35 000 net de marques. L'ancien plancher de 30 000 net tombe dans cette fourchette : le critère n'est pas effondré, il est déplacé sur une mesure plus simple à relever et moins manipulable — une grappe se gonfle en y versant des variantes, une tête ne se gonfle pas.

**Conséquence non négociable : l'échelle de G1 se rebâtit.** Les bandes actuelles (0 : quasi nul → V1 · 1 : < 10 000 cumulés · 2 : 10 000 à 30 000 · 3 : au-delà) sont indexées sur la grappe. Les laisser telles quelles ferait noter 3 à presque tout ce qui passe la porte des 8 000 de tête, ce qui vide le critère de son pouvoir discriminant. Les bandes se réindexent sur la tête. La grappe ne disparaît pas : elle devient une **lecture secondaire** — la consistance de la traîne — qui module la note sans être la porte.

### D2 — Marge nette visée : 100 € par unité

C'est l'entrée bloquante que l'étage 3c attendait depuis sa création le matin même. L'épreuve économique amont cesse de s'arrêter sur « en attente du seuil ».

**Le piège que le tableur porte, et qu'on ne reprend pas.** Son onglet Instructions annonce « marge nette minimum 100 € », mais sa colonne calcule `P. VENTE − P. ACHAT` : c'est une marge **brute**, lue avant port sortant, emballage, frais de paiement et provision retours. Les deux ne sont ni égales ni dérivables l'une de l'autre. La décision de Raji porte sur la **nette**, donc après ces quatre postes — ce qui pousse le prix de vente sensiblement plus haut que le tableur ne le laisse croire. Le seuil de rejet sous 80 € du tableur reste un seuil **brut**, propre au tableur ; il ne remonte pas dans la grille.

### D3 — Profondeur catalogue : ≥ 15 références sourçables, variantes comprises

Nouveau critère, absent de la grille comme du tableur. Une niche ne s'ouvre pas si elle ne porte pas au moins quinze références chez un fournisseur tenant les 30 jours. Motif : le modèle est **une niche = une marque = un store**, et une boutique à trois références n'est pas un store, c'est une page produit avec un menu. Google Ads peut ne pousser qu'un produit héros — le catalogue derrière doit exister quand même.

Les variantes comptent, ce qui est un assouplissement délibéré : trois tailles d'un même sac font trois références au sens de ce critère. Ce qui ne compte pas : une référence qu'aucun fournisseur identifié ne tient, ou qui viendrait d'un fournisseur au délai supérieur à 30 jours.

Exemples de niches donnés par Raji : sac-cabine, porte-bébé. Ils fixent le grain — une catégorie de produit, pas un produit unique, pas un univers entier.

### D4 — Cinq niches, cinq stores ; une seule construite d'abord

Raji veut cinq niches, chacune destinée à son propre store. La recherche porte donc sur cinq niches distinctes, pas sur cinq produits d'un même catalogue.

**Séquencement retenu, et il est de l'agent, non de Raji** : on cherche et qualifie les cinq, on n'en construit **qu'une**. Les quatre autres restent qualifiées au registre, prêtes à partir. Motif : le pipeline n'a jamais tourné une seule fois de bout en bout, et cinq marques, cinq designs, cinq copies et cinq builds menés en parallèle multiplieraient par cinq une méthode non éprouvée. Raji n'a pas contredit ce séquencement en donnant son go ; il reste révocable d'un mot de sa part.

## 3. Le rôle du tableur, tranché

Le tableur est une **couche d'intake**, pas un remplacement de la grille.

| | Tableur | Grille du cerveau 04 |
|---|---|---|
| Sert à | dégrossir 20-30 idées vite, cinq colonnes | trancher les survivants |
| Porte | marge, volume, concurrence Ads, saisonnalité, note | 7 vetos, 8 critères pondérés, gate HALAL |
| Rend | une shortlist | un verdict daté et motivé |

Deux choses du tableur ne remontent pas dans la grille. Sa colonne **« Note /10 »** est un jugement d'expert sans grille sous-jacente — l'anti-pattern n° 1 du hub l'interdit comme critère de décision ; elle reste un tri de confort dans le tableur et ne décide rien. Son **exemple d'offre** (« -50 % + 1 acheté 1 offert ») ne passe pas le gate HALAL tel quel : un prix barré exige un prix de référence réellement pratiqué avant.

Ce que le tableur apporte et que la grille n'avait pas : un format de saisie ligne-à-ligne pour la phase où l'on brasse des dizaines d'idées, avant que la grille ne coûte ses trois heures par candidat.

## 4. Périmètre

**Dans le périmètre.** Les quatre décisions ci-dessus écrites dans les fichiers du cerveau 04 et au DASHBOARD ; le tableur rangé dans le cerveau 04 avec sa note d'articulation ; la recherche des cinq niches jusqu'au verdict de l'étage 3c inclus.

**Hors périmètre.** La construction du store (marque, design, copy, build) — elle commence après, sur la seule niche retenue. La recalibration des autres valeurs de passage (40 %, 1,5 %, bornes 0,5-2 %, coefficient). Les cerveaux 02, 03 et 05.

## 5. Le blocage connu, et ce qu'on fait sans lui

Le MCP `ubersuggest` **n'est pas autorisé** : le serveur est déclaré, l'OAuth n'a jamais été validé, et la session ne peut pas le faire à la place de Raji. Aucun autre outil de volume n'est disponible — Semrush n'est pas déclaré, il n'y a pas de DataForSEO, et Google Trends ne rend que du relatif.

Conséquence acceptée : la recherche se mène sur les axes qui ne demandent aucune autorisation — le relevé de prix 3b.0 sur la page de résultats, la profondeur catalogue chez les fournisseurs, la lecture des signaux concurrents dans la bibliothèque publicitaire — et l'axe volume se relève **d'un bloc** sur les cinq candidates dès que Raji aura tapé `/mcp`. Aucune niche n'est déclarée validée tant que son volume manque : elle reste au statut `volume en attente`.

## 6. Ce qui rendrait ce travail faux

- Si les cinq candidates échouent toutes au croisement marge nette 100 € et catalogue ≥ 15 références, la conclusion n'est pas « chercher plus » mais **remonter à Raji** : deux seuils simultanés peuvent vider l'espace, et c'est une information, pas un échec de recherche.
- Si le relevé de prix rend systématiquement des paniers sous 100 €, le plancher de panier et la marge nette visée sont incompatibles sur le marché FR, et c'est un arbitrage à rouvrir.
