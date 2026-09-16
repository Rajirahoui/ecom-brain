---
type: livrable
title: SEO — Carte mots-clés (luminaires / Estrora)
niche: luminaires
cerveau: INTENTION
etape: 7a
outil: Ubersuggest MCP
locId: 2250
releve: [2026-09-08, 2026-09-10]
updated: 2026-09-14
tags: [seo, mots-cles, luminaires, estrora, mapping]
---

# 🗝️ SEO — Carte mots-clés · luminaires / Estrora

> [!abstract] Provenance et périmètre
> **Deux relevés, tous deux Ubersuggest MCP, France (`locId 2250`), langue `fr`.** Un volume sans date est une opinion — ceux-ci en ont une.
> - **2026-09-08** — relevé initial : les six têtes, `applique murale`, `plafonnier`, `suspension luminaire`, la grappe `luminaire design`.
> - **2026-09-10** — complément : la grappe **`lampadaire`** (trou du §8) et la grappe **`abat-jour`**, jamais mesurée alors que trois produits sur sept en sont. Sections **4.6**, **4.7** et **2 bis**. Les lignes antérieures ne sont pas retouchées.
> **Outil unique** : Ubersuggest, jamais mélangé à un autre dans le même tableau (anti-pattern 12 de la méthode).
> **Méthode appliquée** : `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO.md`.
> **Entrée dégradée, à noter** : `Niches/luminaires/BRIEF NICHE.md` n'existe pas encore. Les seeds viennent donc du mining verbatims du 07/09 et du catalogue, pas du champ `vocabulaire` du BRIEF. À rejouer une fois le BRIEF écrit.

---

## 0. Verdict sur le mot-clé principal demandé

**Demande de Raji : `luminaire design` en mot-clé principal.** Mesuré, il ne tient pas ce rôle.

| Mesure | Valeur | Lecture |
|---|---|---|
| Volume | **2 900**/mois | 25 fois moins que `applique murale` |
| Indice de difficulté | **40** | le plus élevé des six têtes mesurées |
| Grappe complète `luminaire design` | **~11 500**/mois | somme des ~200 variantes relevées |
| Intention | Transactional | bonne, c'est le seul point favorable |

**Il échoue aux deux planchers du vault :**

- plancher mot-clé principal **15 000/mois** — `🗂️ DASHBOARD.md` ligne 70 → 2 900 mesuré
- plancher grappe cumulée **30 000/mois** — `📜 Journal sessions.md` ligne 198 (critère B1) → ~11 500 mesuré

> [!warning] Décision appliquée dans ce document
> `luminaire design` est **conservé** — mais comme **terme de positionnement de l'accueil**, pas comme moteur de trafic. Il colle au registre premium/architectural d'Estrora (`Niches/luminaires/_index.md`) et se met dans le `<title>` de la home. Le trafic, lui, vient des collections par **type de produit**. Les deux ne s'opposent pas : c'est la même architecture dans les deux cas.

## 1. Les têtes mesurées — le vrai marché

| Mot-clé | Volume/mois | SD | CPC | Intention | Pic nov. |
|---|---:|---:|---:|---|---:|
| **applique murale** | 74 000 | **31** | 0,84 € | Transactional | 110 000 |
| luminaire | 60 500 | 36 | 1,40 € | Transactional | 90 500 |
| suspension luminaire | 49 500 | 39 | 0,63 € | Transactional | 60 500 |
| **lampadaire** | 49 500 | **22** | 0,56 € | Transactional | 74 000 |
| **plafonnier** | 40 500 | **23** | 0,66 € | Transactional | 60 500 |
| **abat jour** | 49 500 | **27** | 0,45 € | Transactional | *(relevé 10/09)* |
| ~~luminaire design~~ | 2 900 | 40 | 1,18 € | Transactional | 3 600 |

> [!warning] `abat jour` ajouté le 2026-09-10 — une tête de plus, et elle était absente
> 49 500 recherches/mois, SD **27** : le même volume que `suspension luminaire` pour une difficulté de 12 points plus basse. Elle n'avait jamais été mesurée alors qu'**Atelier 27, Nébuleuse 32 et Nuage** sont des abat-jour. Sa SERP change toutefois complètement la lecture — voir **§2 bis**.

**Cumul des quatre types retenus : 213 500 recherches/mois.** Contre ~11 500 pour toute la grappe `design`. Le rapport est de 1 à 18.

**Saisonnalité identique sur les six** : creux en juin, pic en **novembre**, environ +50 %. Relevé le 2026-09-08 : le pic de novembre 2026 est dans 2 mois. Le SEO ne sort pas en 2 mois — la cible réaliste est **novembre 2027**.

## 2. Ce que dit la SERP de `luminaire design`

Lue le 2026-09-08. C'est elle qui tranche, pas l'indice (méthode §2).

| Pos | Domaine | DA | Clics/mois |
|---:|---|---:|---:|
| 1 | nedgis.com | 44 | **1 081** |
| 2 | voltex.fr | 43 | 50 |
| 3 | comptoirdeslustres.com | 31 | 0 |
| 4 | light11.fr | **26** | 0 |
| 5 | espace-lumiere.fr | 33 | 74 |
| 6-8 | *local_pack* — espace-lumiere, etlalumiere, eclairage-design | — | — |
| 9-10 | *compare_sites* · *popular_products* | — | — |
| 11 | maisonsarahlavoine.com | 51 | 72 |
| 15 | luminairedesign.fr | **12** | 61 |
| 16 | lemaitredeslampes.fr | **19** | 61 |

**Trois lectures, et elles ne vont pas dans le même sens.**

1. **L'autorité ne ferme pas cette SERP.** DA 12, 19 et 26 sont dans le top 16. Aucune marketplace, ni Amazon, ni Leroy Merlin. Habitat n'est que 14ᵉ. Le terrain est techniquement ouvert.
2. **Mais trois places sur dix sont un `local_pack`.** Google lit `luminaire design` partiellement comme une **intention locale** — trouver une boutique. Estrora n'a pas de point de vente : ce tiers de la page lui est structurellement fermé.
3. **Et la première place prend tout.** 1 081 clics sur ~1 530 mesurables, soit **70 %**. Les positions 2 à 16 se partagent des miettes de 50 à 74 clics.

> [!note] Plafond réaliste, écrit en toutes lettres
> Estrora en position 3 à 5 sur `luminaire design` récolterait de l'ordre de **50 à 75 clics/mois**. Ce n'est pas une prévision, c'est ce que les occupants actuels de ces positions récoltent aujourd'hui. Cela ne justifie pas d'en faire la tête d'affiche du site.


## 2 bis. Ce que dit la SERP de `abat jour`

Lue le **2026-09-10**, `locId 2250`. Elle ressemble beaucoup plus à celle de `luminaire design` qu'à celle d'une collection ordinaire.

| Pos | Domaine | DA | Clics/mois |
|---:|---|---:|---:|
| 1 | ikea.com | 93 | **12 875** |
| 2 | fabuleuse-factory.com | **27** | 1 136 |
| 3 | lampe-avenue.fr | **23** | 1 986 |
| 4-6 | *local_pack* — abat-jour-deco, lesjuponnes | — | — |
| 7 | leroymerlin.fr | 82 | 739 |
| 8 | *people_also_ask* | — | — |
| 9 | abat-jour-deco.com | **18** | 413 |
| 10 | fr.wikipedia.org | 95 | 198 |
| 11-13 | *local_pack* — abatjour.com, lepetitabat-jour, abat-jour-agostini | — | — |
| 14 | conforama.fr | 81 | 136 |
| 16 | creative-cables.fr | **27** | 148 |

**Trois lectures.**

1. **Ikea prend 72 %** des clics mesurables (12 875 sur ~17 900). Le volume de 49 500 est donc largement capté avant même la position 2.
2. **Cinq places sur quinze sont un `local_pack`** — des artisans qui refont un abat-jour sur mesure. Google lit une partie de `abat jour` comme une intention de **service local**, pas d'achat en ligne. Estrora n'a pas d'atelier : ce tiers de page lui est fermé, exactement comme sur `luminaire design`.
3. **Mais les petits domaines tiennent le reste.** DA 18, 23 et 27 sont dans le top 16, et le 3ᵉ (lampe-avenue.fr, DA 23) fait 1 986 clics — plus que le 2ᵉ. Le terrain derrière Ikea est ouvert.

> [!note] Plafond réaliste
> Positions 2 à 5 sur `abat jour` : de l'ordre de **1 100 à 2 000 clics/mois**. C'est nettement mieux que `luminaire design` (50 à 75), et cela justifie la collection. Mais le chiffre de 49 500 ne doit pas être lu comme un potentiel : les trois quarts partent chez Ikea et les artisans locaux.

### Test de cannibalisation `abat jour` ↔ `suspension luminaire`

Fait le 2026-09-10, comme l'exige la méthode §5 avant d'ouvrir une page.

| Mesure | Valeur |
|---|---|
| Domaines organiques communs | ikea · leroymerlin · conforama · youtube |
| Recouvrement | **~28 %** |
| Seuil du vault | 40 % |
| Verdict | ✅ deux pages distinctes |

Et les quatre communs sont des **généralistes présents sur tout le rayon** — même réserve qu'au §1 de `SEO — Collections à créer.md` : leur présence des deux côtés ne dit rien de l'architecture d'Estrora. Un abat-jour vendu seul et une suspension complète ne s'achètent pas l'un pour l'autre.

## 3. Architecture retenue

```
ACCUEIL                    luminaire design  (positionnement, pas moteur)
   │
   ├── COLLECTION  applique murale        74 000  SD 31
   │      ├── applique murale salon         14 700  SD 16
   │      ├── applique murale exterieur     14 800  SD 35
   │      ├── applique murale bois           8 000  SD 16
   │      ├── applique murale salle de bain  5 400  SD 16
   │      ├── applique murale laiton         1 600  SD 14   ← matière de marque
   │      └── … (voir §4)
   │
   ├── COLLECTION  plafonnier              40 500  SD 23
   │      ├── plafonnier salle de bain      22 000  SD 16
   │      ├── plafonnier a led              18 100  SD 18
   │      ├── plafonnier cuisine             6 600  SD 16
   │      └── …
   │
   ├── COLLECTION  lampadaire              49 500  SD 22
   │      ├── lampadaire salon              60 500  SD 18   ← plus gros que sa mère
   │      ├── lampadaire sur pied           33 100  SD 24
   │      ├── abat jour lampadaire          14 800  SD 15
   │      ├── lampadaire design              5 400  SD 16
   │      └── lampadaire laiton              1 300  SD 13   ← matière de marque
   │
   ├── COLLECTION  suspension luminaire    49 500  SD 39
   │      ├── suspension luminaire design    2 900  SD 30
   │      └── suspension luminaire salon     1 900  SD 23
   │
   └── COLLECTION  abat-jour               49 500  SD 27   ← ouverte le 2026-09-10
          ├── abat jour suspension           5 400  SD 25
          ├── abat jour en métal + métal     2 180  SD 16-17
          ├── abat jour blanc                1 300  SD 19
          └── abat jour plafonnier           1 300  SD 21
```

**Pourquoi cet ordre.** Le méga-menu distribue la puissance dans l'ordre où il est rangé. `applique murale` d'abord pour le volume ; `plafonnier` et `lampadaire` ensuite parce que ce sont les deux SD les plus basses du lot (23 et 22) donc les premières positions atteignables ; `suspension luminaire` en dernier des quatre — c'est la SD la plus haute (39) pour un volume identique à `lampadaire`.

## 4. Tableau de mapping — le livrable

Toutes les lignes : FR, relevé 2026-09-08, Ubersuggest, `locId 2250`.

### 4.1 Accueil

| Mot-clé | Vol. | SD | Intention | Page | Rôle |
|---|---:|---:|---|---|---|
| luminaire design | 2 900 | 40 | Transactional | `/` | positionnement + trafic de marque |
| luminaire | 60 500 | 36 | Transactional | `/` | signal de thématique, non visé en premier |

`<title>` proposé : `Luminaires design [style] — Estrora`.

> [!note] Pavé SEO dépliable ajouté en bas d'accueil — 2026-09-10
> Modèle demandé par Raji, relevé sur `le-sac-chat.com` : un bouton ouvre un texte long. Rendu par `blocks/estrora-seo-univers.liquid`, en `<details>` natif — le texte est **toujours dans le DOM**, seulement replié, donc indexable ; et clavier, lecteur d'écran et Ctrl+F marchent sans JS.
> 599 mots, un `h2`, quatre `h3`, 11 `<strong>`, et cinq liens internes vers `applique-murale`, `suspension`, `abat-jour`, `luminaires` et le plan du site. **Aucun lien vers `plafonnier` ni `lampadaire`** : ces deux collections sont vides, et l'accueil ne pousse pas son autorité vers une page à zéro produit. Le mot `luminaire` porte la thématique, `design` le registre, le style qualifie. Style à figer au BRIEF §0 avant écriture.

### 4.2 Collection `applique murale` — la branche à ouvrir en premier

| Mot-clé | Vol. | SD | Intention | Page cible |
|---|---:|---:|---|---|
| **applique murale** | **74 000** | 31 | Transactional | collection mère |
| applique murale exterieur | 14 800 | 35 | Commercial | sous-collection |
| applique murale salon *(+ « pour salon »)* | **14 700** | 16 | Transactional | sous-collection |
| applique murale bois *(+ « en bois »)* | 8 000 | 16 | Transactional | sous-collection |
| applique murale salle de bain | 5 400 | 16 | Transactional | sous-collection |
| applique murale doree *(+ « doré »)* | 4 800 | 19 | Transactional | sous-collection |
| applique murale interieur | 4 400 | 28 | Transactional | sous-collection |
| applique murale sans fil | 4 400 | 21 | Transactional | sous-collection *(si sourcé)* |
| applique murale noire *(+ « noir »)* | 4 300 | 15 | Commercial | sous-collection |
| applique murale couloir *(+ « pour couloir »)* | 3 800 | 13 | Transactional | sous-collection |
| applique murale pour cuisine | 3 600 | 15 | Commercial | sous-collection |
| applique murale design | 3 600 | 34 | Transactional | sous-collection |
| applique murale rotin | 2 900 | 17 | Transactional | sous-collection |
| applique murale led | 2 900 | 19 | Transactional | sous-collection |
| applique murale vintage | 2 400 | **14** | Transactional | sous-collection |
| applique murale pour escalier | 1 900 | 16 | Transactional | sous-collection |
| applique murale avec interrupteur | 1 900 | 18 | Transactional | fiche produit / filtre |
| applique murale tete de lit | 1 900 | **14** | Commercial | sous-collection |
| applique murale industriel | 1 600 | 22 | Transactional | sous-collection |
| **applique murale laiton** | 1 600 | **14** | Transactional | sous-collection **prioritaire** |

### 4.3 Collection `plafonnier` — la SD la plus favorable

| Mot-clé | Vol. | SD | Intention | Page cible |
|---|---:|---:|---|---|
| **plafonnier** | **40 500** | 23 | Transactional | collection mère |
| plafonnier salle de bain *(+ « de salle de bain »)* | **22 000** | 16 | Transactional | sous-collection |
| plafonnier a led | 18 100 | 18 | Commercial | sous-collection |
| plafonnier cuisine | 6 600 | 16 | Transactional | sous-collection |
| plafonnier chambre | 5 400 | 17 | Transactional | sous-collection |
| spot plafonnier *(+ « plafonnier spot »)* | 5 300 | 19 | Transactional | sous-collection |
| plafonnier en bois | 3 600 | 18 | Commercial | sous-collection |
| plafonnier design | 2 900 | 19 | Transactional | sous-collection |
| plafonnier couloir | 1 900 | 16 | Transactional | sous-collection |
| plafonnier pour salle a manger | 1 900 | 15 | Transactional | sous-collection |
| plafonnier exterieur | 1 600 | 16 | Transactional | sous-collection |

### 4.4 Collection `suspension luminaire`

| Mot-clé | Vol. | SD | Intention | Page cible |
|---|---:|---:|---|---|
| **suspension luminaire** | **49 500** | 39 | Transactional | collection mère |
| suspension luminaire design | 2 900 | 30 | Transactional | sous-collection |
| suspension luminaire salon | 1 900 | 23 | Transactional | sous-collection |
| suspension luminaire cuisine | 1 900 | 36 | Transactional | sous-collection |

### 4.5 Grappe `luminaire design` — longue traîne, pas colonne vertébrale

Les seules lignes de la grappe qui valent une page, toutes à faible difficulté :

| Mot-clé | Vol. | SD | Page cible |
|---|---:|---:|---|
| suspension luminaire design | 2 900 | 30 | déjà en 4.4 |
| plafonnier luminaire design *(+ « luminaire design plafonnier »)* | 1 200 | 16 | fusionner avec `plafonnier design` |
| luminaire design italien | 590 | **14** | sous-collection de style |
| luminaire design salon | 170 | 20 | contenu, pas collection |
| luminaire design en bois | 170 | **14** | fusionner avec les branches bois |
| luminaire design scandinave | 90 | **14** | sous-collection de style |
| luminaire design contemporain | 90 | **14** | sous-collection de style |

### 4.6 Collection `lampadaire` — relevé du 2026-09-10, trou du §8 comblé

| Mot-clé | Vol. | SD | Intention | Page cible |
|---|---:|---:|---|---|
| **lampadaire** | **49 500** | 22 | Transactional | collection mère |
| **lampadaire salon** *(+ « pour salon »)* | **60 500** | **18** | Transactional | sous-collection **prioritaire** |
| lampadaire sur pied | 33 100 | 24 | Transactional | sous-collection |
| abat jour lampadaire | 14 800 | **15** | Transactional | **carrefour** — voir §4.7 |
| lampadaire design | 5 400 | 16 | Transactional | sous-collection |
| lampadaire laiton | 1 300 | **13** | Transactional | sous-collection **prioritaire** |
| lampadaire verre soufflé | 880 | **12** | Transactional | sous-collection |

> [!warning] `lampadaire salon` pèse plus lourd que sa propre mère
> 60 500 contre 49 500, à SD 18 contre 22. C'est le seul cas du relevé où la sous-collection bat la collection mère sur les deux axes. Si une seule page de cette branche s'ouvre, c'est celle-là — pas la mère.

**Ce que cette grappe ne résout pas.** La collection `lampadaire` d'Estrora est **vide** (0 produit, `Lampadaire — bientôt au catalogue`). Ces chiffres décrivent une opportunité de sourcing, pas une page à écrire. `lampadaire laiton` SD **13** et `lampadaire verre soufflé` SD **12** sont les deux difficultés les plus basses de tout le vault, et toutes deux tombent dans la palette de marque (ivoire / brun / laiton) — c'est un signal pour le cerveau `04`, pas pour le SEO.

### 4.7 Collection `abat-jour` — relevé du 2026-09-10, collection ouverte le jour même

| Mot-clé | Vol. | SD | Intention | Page cible |
|---|---:|---:|---|---|
| **abat jour** | **49 500** | 27 | Transactional | collection mère — voir §2 bis |
| abat jour suspension | 5 400 | 25 | Transactional | collection mère (H2) |
| suspension pour abat jour | 5 400 | **17** | Transactional | même page — variante d'ordre, §5 |
| abat jour papier | 1 900 | 17 | Transactional | **non visé** — voir encadré |
| abat jour en métal *(+ « abat jour metal » 880 SD 16)* | 1 300 | 17 | Transactional | fiche **Atelier 27** |
| abat jour blanc | 1 300 | 19 | Transactional | fiche **Nébuleuse 32** |
| abat jour plafonnier | 1 300 | 21 | Transactional | sous-collection *(si sourcé)* |
| abat jour metal noir | 320 | 21 | Commercial | variante Atelier 27 |
| abat jour nuage | 320 | — | Transactional | fiche **Nuage** |
| abat jour e27 | 210 | 20 | Transactional | H2 de la collection mère |
| **douille e27** *(relevé 2026-09-14)* | **5 400** | **15** | Transactional | H2 de la collection mère |
| abat jour metal industriel | 170 | **14** | Commercial | variante Atelier 27 |
| abat jour blanc cylindrique | 90 | **14** | Transactional | non visé, forme absente du catalogue |

> [!note] `douille e27` mesuré le 2026-09-14 — le mot portait du gras sans volume
> Le contrôle des `<strong>` de collection a trouvé un mot en gras qui n'était adossé à aucun relevé : `douille E27`, hérité de la première copy. Mesuré depuis : **5 400/mois, SD 15, Transactional**, France (`locId 2250`). Il pèse **vingt-cinq fois** `abat jour e27` (210) — c'est la formulation que l'acheteur tape quand il vérifie son culot avant de commander, et sa SD de 15 est la plus basse de tout ce tableau. Le `h2` « Vérifiez votre douille avant de commander » de la collection `abat-jour` le porte.
> Règle qui en découle : **un mot mis en gras sans volume relevé est une opinion**. Le contrôle se relance avec le script de vérification des collections.

> [!danger] `abat jour papier` — 1 900/mois, et interdit d'usage
> C'est la meilleure ligne libre de la grappe, et Nuage lui ressemble. **Elle ne peut pas être visée.** La fiche Nuage dit en toutes lettres que *la matière n'est pas publiée* : le fournisseur l'annonce de deux façons contradictoires, et sur un abat-jour qui entoure une source lumineuse, cela touche à la sécurité.
> J'avais écrit « abat-jour en papier à déplier » dans la description de Nuage en rédigeant la passe SEO. **Retiré le 2026-09-10.** Un mot-clé ne justifie pas d'affirmer une matière qu'on ne connaît pas — gate HALAL, *description vraie (état, matière, origine)*.
> La ligne se rouvre le jour où un échantillon tranche, pas avant.

**Ce qui a été fait le 2026-09-10, sur ces chiffres :**

- Collection **`/collections/abat-jour`** créée, publiée, `Abat-jour de suspension — métal, blanc, douille E27 | Estrora`, quatre H2 (`abat-jour de suspension`, `abat-jour en métal`, `abat-jour blanc`, `douille E27`), les trois produits dedans. Ajoutée au menu principal et au pied.
- **Nébuleuse 32** : title passé de *« Abat-jour sculptural blanc 32 cm »* à **« Abat-jour blanc de suspension 32 cm »**. `sculptural` ne pèse rien ; `abat jour blanc` pèse 1 300.
- **Nuage** : title passé de *« Abat-jour à déplier, trois formats »* à **« Abat-jour de suspension à déplier, 3 formats »**.
- **Atelier 27** : title **inchangé**. *« Abat-jour en métal Ø 27 cm, neuf coloris »* tombait déjà juste sur `abat jour en métal` — écrit avant le relevé, confirmé par lui.

## 5. Cannibalisation — les graphies à ne PAS séparer

Anti-pattern 13 de la méthode : accent, pluriel et variante d'ordre ne font **qu'un seul mot-clé**. Une page chacune diviserait l'autorité pour rien.

| Ces variantes | Une seule page |
|---|---|
| `applique murale salon` · `applique murale pour salon` | ✅ une |
| `plafonnier salle de bain` · `plafonnier de salle de bain` | ✅ une |
| `applique murale noir` · `applique murale noire` | ✅ une |
| `applique murale doré` · `applique murale dorée` | ✅ une |
| `applique murale bois` · `applique murale en bois` | ✅ une |
| `spot plafonnier` · `plafonnier spot` | ✅ une |
| `suspension luminaire design` · `luminaire design suspension` | ✅ une |
| `plafonnier luminaire design` · `luminaire design plafonnier` | ✅ une |
| `abat jour suspension` · `suspension pour abat jour` | ✅ une *(5 400 chacune, relevé 10/09)* |
| `abat jour en métal` · `abat jour metal` | ✅ une *(1 300 + 880 = 2 180)* |
| `lampadaire salon` · `lampadaire pour salon` | ✅ une |

> [!warning] Piège d'outil, déjà consigné au vault
> Ubersuggest **compte les graphies séparément**. `arbre a chat` = 90 500 contre `arbre à chat` = 18 100 (mesure du vault, 22/08). Tous les relevés de ce document sont faits **sans accent** quand la variante existe, et les deux graphies sont additionnées avant de décider d'une page. Le moteur, lui, sert les mêmes résultats — c'est l'outil qui sépare, pas Google.

## 6. Pièges écartés, et pourquoi

**Le gros volume qui n'est pas notre produit.** La grappe `plafonnier` traîne un parasite massif :

| Mot-clé | Vol. | Pourquoi il sort |
|---|---:|---|
| ventilation plafonnier | 27 100 | ventilateur de plafond, pas un luminaire |
| plafonnier ventilateur | 22 200 | idem |
| ventilateur plafonnier | 9 900 | idem |
| ventilo plafonnier | 6 600 | idem |

**65 800 recherches/mois** qui ressemblent à de la grappe `plafonnier` et n'en sont pas. Les compter ferait passer la niche pour deux fois plus grosse qu'elle n'est. Écartés — sauf si Estrora ouvre un rayon ventilateurs, ce qui n'est pas au catalogue.

**Les requêtes de marque concurrente.** `applique murale leroy merlin` 6 600 · `suspension luminaire ikea` 5 400 · `plafonnier leroy merlin` 5 400 · `plafonnier ikea` 4 400 · `applique murale ikea` 4 400 · `ikea suspension luminaire` 4 400 · `ikea applique murale` 3 600 · `applique murale maisons du monde` 1 600. Intention **navigationnelle** : la personne cherche cette enseigne. Non visées. Une page « alternative à X » serait licite mais encadrée — publicité comparative objective et vérifiable, jamais dénigrante (méthode §2). Hors sujet tant que le catalogue n'existe pas.

**La pièce détachée.** `verre pour applique murale` 2 400 SD 14 : la personne a déjà l'applique et cherche un verre de remplacement. Ce n'est pas une vente de luminaire.

## 7. Ordre de bataille

Volume atteignable d'abord, pas volume brut. Les six premières pages, dans l'ordre :

1. **`plafonnier salle de bain`** — 22 000, SD 16. Le meilleur couple de tout le relevé.
2. **`plafonnier a led`** — 18 100, SD 18.
3. **`applique murale salon`** — 14 700, SD 16.
4. **`applique murale bois`** — 8 000, SD 16. Aligné sur la direction artistique matière.
5. **`plafonnier cuisine`** — 6 600, SD 16.
6. **`applique murale laiton`** — 1 600, SD **14**, CPC 1,24 €. Petit volume, mais **le laiton est dans la palette de marque d'Estrora** (ivoire / brun / laiton) et le CPC élevé signale un acheteur qui paie.

Les collections mères (`applique murale`, `plafonnier`, `lampadaire`, `suspension luminaire`) se construisent en même temps mais ne se visent pas en position : elles reçoivent le maillage des sous-collections et montent avec elles.

## 8. Ce qui n'est pas mesuré — à faire

- [x] **Grappe `lampadaire`** — relevée le **2026-09-10**, §4.6. `lampadaire salon` 60 500 SD 18 dépasse la mère. Collection toujours vide : passe la main au sourcing.
- [x] **Grappe `abat-jour`** — relevée le **2026-09-10**, §4.7 et §2 bis. Collection ouverte le jour même.
- [ ] **Grappe `lampe a poser`** — jamais mesurée, cinquième type de produit probable.
- [ ] **Test de recouvrement de SERP** entre chaque sous-collection et sa mère. La méthode §5 le rend obligatoire avant d'ouvrir une page. Seuil du vault : au-delà de ~40 % de recouvrement, la mère couvre nativement et la sous-collection divise l'autorité. Outil : `1or2pages.com`.
- [ ] **SERP de `applique murale` et de `plafonnier`** — les deux collections mères. Non lues à ce jour.
- [ ] **Grappe `abat jour papier`** — 1 900 SD 17, bloquée par la matière non tranchée de Nuage (§4.7). À rouvrir après échantillon.
- [ ] **Rejouer les seeds depuis le BRIEF** une fois `Niches/luminaires/BRIEF NICHE.md` écrit. Le vocabulaire client prime sur l'expansion d'outil (anti-pattern 4).
- [ ] **Google Keyword Planner en contre-mesure** sur les 6 pages de l'ordre de bataille. Gratuit, données à la source, et le vault mesure Ubersuggest à égalité exacte avec lui sur un cas (5 400 vs 5 400).

## 9. Rappel de gate

Aucune de ces pages ne se publie hors des règles transverses. En particulier, sur les titles et les collections :

- **Zéro chiffre inventé** — pas de « 4,8/5 sur 2 000 avis » tant qu'aucun client d'Estrora n'a écrit.
- **Zéro fausse urgence, zéro fausse rareté** — ni compteur, ni stock mensonger.
- **Zéro title mensonger pour le CTR** — « livraison 24h » non tenue, « -70 % » sans prix de référence réel, « meilleur » invérifiable. Anti-pattern 15, et le flux Merchant Center le refuserait de toute façon.
- **Images** — zéro visage d'homme visible, aucune femme.

Le store reste par ailleurs **verrouillé en brouillon** : pas de BCE ni de TVA, passage `ACTIVE` interdit par `00_CERVEAU_MERE/01_Constantes_Operateur` § 1. Ce document prépare le SEO, il ne débloque pas la publication.
