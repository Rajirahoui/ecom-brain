---
type: livrable
title: SEO — Collections à créer (applique murale · luminaire · suspension luminaire)
niche: luminaires
cerveau: INTENTION
etape: 7a
outil: Ubersuggest MCP
locId: 2250
releve: 2026-09-08
updated: 2026-09-14
tags: [seo, collections, arborescence, luminaires, estrora]
---

# 🧱 Collections à créer — spec de build

> [!abstract] Demande et périmètre
> Raji demande **trois collections** : `applique murale`, `luminaire`, `suspension luminaire`.
> Toutes les mesures : Ubersuggest, France (`locId 2250`), **relevé 2026-09-08**. Outil unique.
> Carte mots-clés complète : `Niches/luminaires/SEO — Carte mots-clés.md`. Ce document est la couche build de cette carte.

---

## 0. Le trio demandé, mesuré

| Collection | Volume/mois | SD | Clics organiques mesurables | Rendement clics/volume |
|---|---:|---:|---:|---:|
| **applique murale** | 74 000 | 31 | ~37 240 | **50 %** |
| **luminaire** | 60 500 | 36 | ~37 223 | **62 %** |
| **suspension luminaire** | 49 500 | **39** | ~12 542 | **25 %** |

> [!note] Une observation, pas une objection
> Ce trio réunit **les trois indices de difficulté les plus élevés** des six têtes mesurées (31, 36, 39). Les deux plus accessibles restent hors périmètre : `lampadaire` 49 500 **SD 22** et `plafonnier` 40 500 **SD 23**. C'est un choix de catalogue légitime — les appliques et suspensions sont le cœur de gamme. Noté une fois, pas rediscuté. Les specs ci-dessous partent du trio demandé.

**Le décrochage de `suspension luminaire` mérite d'être vu.** 49 500 recherches mais seulement ~12 500 clics atteignent l'organique, contre ~37 200 sur `applique murale` qui pèse 74 000. Cause : quatre blocs de fonctionnalités mangent le haut de page (`compare_sites`, `popular_products` ×2, `short_videos`). À volume comparable, cette collection rapportera **trois fois moins** que les deux autres.

## 1. Test de cannibalisation — fait, pas supposé

La méthode (§5) interdit d'ouvrir une page sans mesurer son recouvrement de SERP. Seuil du vault : **au-delà de ~40 % de domaines communs**, la page mère couvre nativement et la seconde page divise l'autorité pour rien.

| Paire testée | Domaines communs | Recouvrement | Verdict |
|---|---|---:|---|
| accueil `luminaire design` ↔ collection `luminaire` | `voltex.fr` | **~10 %** | ✅ deux pages distinctes |
| `luminaire` ↔ `applique murale` | luminaire.fr · leroymerlin · atmosphera | ~30 % | ✅ deux pages distinctes |
| `luminaire` ↔ `suspension luminaire` | atmosphera · laredoute · leroymerlin | ~30 % | ✅ deux pages distinctes |
| `applique murale` ↔ `suspension luminaire` | ikea · laredoute · leroymerlin · youtube · atmosphera | ~50 % | ⚠️ voir encadré |

> [!check] La réserve que j'avais posée tombe
> J'avais annoncé qu'une collection `luminaire` cannibaliserait l'accueil. **La mesure dit le contraire** : un seul domaine commun sur dix. `luminaire` et `luminaire design` sont deux pages de résultats différentes — la première est tenue par des marchands généralistes (luminaire.fr, atmosphera, Leroy Merlin, BUT, La Redoute), la seconde par des spécialistes du design et un `local_pack`. Les deux pages coexistent sans conflit.

> [!warning] Les 50 % entre `applique murale` et `suspension luminaire` ne sont PAS une cannibalisation
> Les cinq domaines communs sont Ikea, La Redoute, Leroy Merlin, YouTube et Atmosphera — des **généralistes qui se classent sur tout le rayon**. Leur présence des deux côtés ne dit rien de l'architecture d'Estrora. La règle des 40 % teste si une page mère couvre nativement sa fille ; elle ne s'applique pas entre deux **types de produits différents**. Une applique et une suspension ne s'achètent pas l'une pour l'autre : deux produits, deux pages, toujours.

## 2. Collection A — `applique murale`

**La première à ouvrir.** Meilleur volume, meilleur rendement de clics, SD acceptable.

```
Mot-clé possédé   applique murale        74 000/mois   SD 31   Transactional
URL               /collections/applique-murale
Pic saisonnier    110 000 en novembre
```

### Qui occupe, et ce que ça coûte d'entrer

| Pos | Domaine | DA | Clics |
|---:|---|---:|---:|
| 1 | luminaire.fr | 50 | 21 971 |
| **2** | **lustria.fr** | **30** | **7 460** |
| 3 | ikea.com | 93 | 4 733 |
| 7 | lampe.fr | 26 | 920 |
| 9 | leroymerlin.fr | 82 | 774 |
| 10 | laredoute.com | 66 | 497 |
| 13 | nedgis.com | 44 | 184 |
| 14 | nvgallery.com | 47 | 166 |
| 16 | atmosphera.com | 43 | 92 |

Trois blocs `popular_products` (pos. 4, 6, 8) et un bloc `images` (pos. 5) mangent le haut de page.

**Cible réaliste : position 7 la première année (~900 clics/mois), position 2 à terme.**

### Spec de build

| Élément | Contenu |
|---|---|
| `<title>` | `Appliques murales en laiton, bois et verre — Estrora` |
| `<h1>` | `Appliques murales` |
| Meta description | À écrire **après sourcing** : elle doit décrire les matières réellement au catalogue et le délai réellement paramétré (2 à 9 jours ouvrés). Pas avant. |
| Contenu de collection | 150-250 mots sous la grille produits : à quoi sert une applique, les trois poses courantes (tête de lit, couloir, salle de bain), et la donnée que personne ne publie — **la hauteur de pose recommandée en cm**. C'est l'angle de différenciation mesuré au mining du 07/09. |
| Filtres | matière · couleur · pièce · avec ou sans interrupteur |

### Mots-clés que cette page possède

`applique murale` · `applique murale interieur` (4 400) · `applique murale design` (3 600) · `led applique murale` (3 600)

### Mots-clés qu'elle ne prend PAS — ils vont en sous-collection

`applique murale salon` 14 700 · `applique murale exterieur` 14 800 · `applique murale bois` 8 000 · `applique murale salle de bain` 5 400 · `applique murale laiton` 1 600. Détail complet : carte mots-clés § 4.2.

## 3. Collection B — `luminaire`

**Le hub de catalogue.** Meilleur rendement de clics des trois (62 %), mais SD 36.

```
Mot-clé possédé   luminaire              60 500/mois   SD 36   Transactional
URL               /collections/luminaires
Pic saisonnier    90 500 en novembre
```

### Qui occupe

| Pos | Domaine | DA | Clics |
|---:|---|---:|---:|
| 1 | luminaire.fr | 50 | 21 927 |
| 2 | atmosphera.com | 43 | 7 521 |
| **3** | **luminairemaison.fr** | **2** | **4 794** |
| 4 | leroymerlin.fr | 82 | 1 004 |
| 5 | voltex.fr | 43 | 742 |
| 6 | but.fr | 75 | 465 |
| 7 | e-luminaire.com | 28 | 411 |
| 12 | laredoute.fr | 79 | 140 |
| 13 | designix.fr | 18 | 66 |

> [!important] Le chiffre le plus important de tout le relevé
> **`luminairemaison.fr` est 3ᵉ avec un Domain Authority de 2** et récolte 4 794 clics/mois sur un mot-clé à 60 500. Un DA de 2, c'est un domaine quasi neuf, sans backlinks. Il devance Leroy Merlin (DA 82), BUT (DA 75) et La Redoute (DA 79).
> **Conclusion opérationnelle : sur ce marché, l'autorité de domaine n'est pas le mur.** Ce qui classe, c'est une page de collection propre, sur le bon mot-clé, avec le bon produit. C'est exactement ce qu'Estrora peut construire.

### Spec de build

| Élément | Contenu |
|---|---|
| `<title>` | `Luminaires — suspensions, appliques et plafonniers — Estrora` |
| `<h1>` | `Tous nos luminaires` |
| ⚠️ Contrainte | **Le mot « design » ne va PAS dans ce title.** Il est réservé à l'accueil. C'est ce qui maintient les deux pages sur deux SERP séparées et préserve le recouvrement à 10 % mesuré au § 1. |
| Contenu | Page d'aiguillage : une ligne par type, chacune liant sa collection. Elle transmet l'autorité vers les collections filles, elle ne cherche pas à vendre directement. |

### Rôle dans l'architecture

Cette collection est le **relais de maillage** du site. L'accueil pointe vers elle, elle pointe vers les quatre types. Elle capte un mot-clé à fort volume et redistribue.

## 4. Collection C — `suspension luminaire`

**La plus dure des trois, et la moins généreuse.** À ouvrir en dernier.

```
Mot-clé possédé   suspension luminaire   49 500/mois   SD 39   Transactional
URL               /collections/suspension
Pic saisonnier    60 500 en novembre
```

### Qui occupe

| Pos | Domaine | DA | Clics |
|---:|---|---:|---:|
| 1 | ikea.com | 93 | 10 562 |
| 2 | lampeetlumiere.fr | 26 | 343 |
| 3 | atmosphera.com | 43 | 992 |
| **4** | **lustria.fr** | **30** | **29** |
| 5 | laredoute.fr | 79 | 115 |
| 10 | lepetitflorilege.com | 35 | 53 |
| 11 | conforama.fr | 76 | 79 |
| 13 | leroymerlin.fr | 82 | 144 |
| 15 | lumenxl.fr | **12** | 92 |

Quatre blocs de fonctionnalités (pos. 6 à 9) : `compare_sites`, `popular_products` ×2, `short_videos`.

**Ikea prend 10 562 clics sur ~12 500, soit 84 %.** Le reste de la page se partage des dizaines de clics.

### Spec de build

| Élément | Contenu |
|---|---|
| `<title>` | `Suspensions luminaires — Estrora` |
| `<h1>` | `Suspensions` |
| Contenu | L'angle de différenciation le plus fort du dossier s'applique ici : **le diamètre à choisir selon la largeur de la table**. Aucun concurrent de la SERP ne publie ce chiffre. C'est le simulateur d'échelle retenu à la maquette du 07/09. |
| Filtres | diamètre · matière · hauteur réglable |

### Attente à calibrer

À SD 39 et avec 84 % des clics pris par Ikea, cette collection ne produira **presque rien la première année**. Elle se construit pour deux raisons : compléter le catalogue, et servir de mère aux sous-collections `suspension luminaire salon` (1 900, SD 23) et `suspension luminaire design` (2 900, SD 30), qui sont, elles, atteignables.

## 5. La leçon que la SERP donne deux fois

`lustria.fr` — DA 30, boutique Shopify — apparaît sur **deux** de nos trois SERP :

| Mot-clé | Position | Clics/mois |
|---|---:|---:|
| applique murale | **2** | **7 460** |
| suspension luminaire | 4 | **29** |

Même site, même autorité, même mois. **Deux positions d'écart valent un facteur 257 sur le trafic.**

Ce que ça dit pour Estrora : viser une position, pas une présence. Une collection 4ᵉ sur un mot-clé à 49 500 rapporte moins qu'une sous-collection 1ʳᵉ sur un mot-clé à 5 000. C'est ce qui justifie l'ordre de bataille de la carte mots-clés — les sous-collections à SD 14-18 avant les mères à SD 31-39.

## 6. Maillage interne

```
ACCUEIL  (luminaire design)
   │
   ├──→ /collections/luminaires        ← hub de catalogue (luminaire)
   │        ├──→ /collections/applique-murale
   │        ├──→ /collections/suspension
   │        ├──→ /collections/plafonnier      (à créer, SD 23)
   │        └──→ /collections/lampadaire      (à créer, SD 22)
   │
   ├──→ /collections/applique-murale   ← lien direct depuis le méga-menu
   └──→ /collections/suspension        ← lien direct depuis le méga-menu
```

**Règles.**

1. L'accueil lie les trois collections **directement**, en plus de passer par le hub. Le PageRank de l'accueil est la ressource la plus forte d'un domaine neuf.
2. Les trois collections se lient **entre elles** en pied de page ou en bloc « autres catégories ».
3. **L'ordre du méga-menu distribue la puissance.** Ordre retenu, du plus fort au plus faible rendement : `applique murale` → `luminaire` → `suspension luminaire`.
4. Chaque sous-collection lie sa mère. Jamais l'inverse en masse — une mère qui lie vingt filles dilue.

## 7. Gate — ce qui ne se met pas dans ces pages

- **Zéro chiffre inventé.** Pas de note moyenne, pas de compteur d'avis, tant qu'aucun client d'Estrora n'a écrit.
- **Zéro fausse urgence ni fausse rareté.** Pas de « plus que 3 en stock », pas de compte à rebours.
- **Zéro title mensonger.** Pas de « livraison 24h » — le délai réel paramétré est de **2 à 9 jours ouvrés**. Pas de « -70 % » sans prix de référence réel. Pas de « meilleur » invérifiable.
- **Images** : zéro visage d'homme visible, aucune femme.

## 8. Bloquants — ces pages ne peuvent pas être remplies aujourd'hui

- [ ] **Aucun produit sourcé.** Les prix et les cotes sont en `[VALEUR]` dans les fiches d'angles. Une collection sans produit ne se classe pas.
- [ ] **Jeton Shopify expiré.** Accès Admin API en `client_credentials`, 24 h, obtenu le 07/09. `~/.shopify-ecombrain.env` absent de cette machine. Rien ne peut être créé sur `sduiz1-1g.myshopify.com` en l'état.
- [ ] **Store verrouillé en brouillon.** Ni BCE ni TVA — passage `ACTIVE` interdit par `00_CERVEAU_MERE/01_Constantes_Operateur` § 1.
- [ ] **BRIEF NICHE absent.** Le style à mettre dans le title de l'accueil se décide au § 0 du BRIEF, qui n'existe pas encore.

---

## 9. Couche build livrée — 2026-09-14

> [!success] Les 6 collections sont construites, peuplées et vérifiées au rendu
> `applique-murale` · `luminaires` · `suspension` · `abat-jour` · `plafonnier` · `lampadaire`.
> Les bloquants du §8 sont tombés : produits sourcés, jeton Shopify valide, thème publié.

### 9.1 Où vit le texte — décision de structure

Le pavé SEO est rendu **sous la grille produits**, ouvert, sans bouton (décision de Raji du 14/09). Le haut de page ne garde que le `h1` et un chapô de deux phrases.

**Une seule source de texte : `collection.description`.** Le découpage se fait en Liquid, sur le premier `<h2>` :

| Moitié | Bloc de thème | Rendu |
|---|---|---|
| avant le premier `h2` | `blocks/estrora-chapo.liquid` | en haut, sous le `h1` |
| à partir du premier `h2` | `blocks/estrora-seo-collection.liquid` | en bas, sous la grille |

Raji édite **un seul champ** en WYSIWYG dans l'admin. Aucun métachamp à tenir, donc aucune désynchronisation possible entre deux champs. Une collection sans `h2` ne rend aucune section vide.

`templates/collection.json` — un template unique pour les 7 collections, aucun `templateSuffix` :

```
order: ["section", "main", "seo"]
   section → h1 + chapô
   main    → filtres + grille produits
   seo     → pavé SEO, section page-width
```

### 9.2 Trois contraintes Shopify apprises au refus

1. **Nom de bloc : 25 caractères maximum** dans le `{% schema %}`.
2. **Une source dynamique n'accepte qu'UN filtre.** `{{ closest.collection.description | split: '<h2>' | first }}` est refusé dans un réglage de texte — d'où le passage par un bloc Liquid.
3. **Un template est refusé tant que le type de bloc n'existe pas** dans le thème. Pousser les blocs d'abord, le template ensuite, jamais dans le même appel.

### 9.3 Deux pièges qui ont coûté une correction chacun

> [!warning] `seo{}` se remplace en entier
> Un `collectionUpdate` envoyé avec la seule `description` **efface le `title`**. Toujours renvoyer `title` ET `description` ensemble.

> [!warning] La classe `estrora` casse la grille page-width
> `assets/estrora.css` porte `.section:has(.estrora){display:block !important}`, écrit pour les sections pleine largeur qui posent leur marge avec `.estrora-wrap`. Un bloc qui vit **dans** une section native de Horizon ne doit pas porter cette classe : il emporte la marge gauche du `h1` voisin avec lui. Les deux blocs de collection portent donc leur typographie en propre.

### 9.4 Hiérarchie Hn

Horizon sort les filtres et les noms de produits en `h3` sous le seul `h1` de la collection — la page sautait de `h1` à `h3`. Un `<h2 class="visually-hidden">Produits de cette collection</h2>` inséré dans `sections/main-collection.liquid` leur donne le parent manquant. **À réappliquer si le thème Horizon est mis à jour.**

Audit du rendu, 6 pages : **un seul `h1`, zéro saut de niveau.**

### 9.5 Ce que chaque page porte

| Collection | `h2` bas | `<strong>` | `<title>` | Méta |
|---|---:|---:|---:|---:|
| applique-murale | 4 | 11 | 59 | 139 |
| luminaires | 3 | 6 | 60 | 129 |
| suspension | 4 | 5 | 63 | 137 |
| abat-jour | 3 | 5 | 61 | 128 |
| plafonnier | 2 | 5 | 57 | 131 |
| lampadaire | 2 | 4 | 50 | 130 |

2 044 mots au total, densité de 1 `<strong>` pour 44 à 78 mots, aucun mot-clé en gras répété deux fois sur une même page.

**Gain mesuré sur `applique-murale`** : 7 mots-clés portés avant, 11 après. Ajoutés — `applique murale bois` 8 000, `intérieur` 4 400, `noire` 4 300, `LED` 2 900, plus le renfort de `couloir` 3 800. Environ **+23 000 recherches/mois** couvertes.

**Mots-clés volontairement NON écrits, faute de produit au catalogue** : `laiton`, `rotin`, `vintage`, `industriel`, `dorée`, `sans fil`, `escalier`. Écrire dessus serait un mensonge sur l'assortiment — veto du gate, et contenu sans support côté moteur. Ils reviennent dès qu'une pièce correspondante est sourcée.

### 9.6 Corrections de fond apportées au passage

- **`plafonnier` et `lampadaire` annonçaient « sélection pas encore ouverte » et « collection vide »** alors qu'elles portent chacune un produit. Faux sur une page qui montre le produit. Textes refaits sur le produit réel.
- **`lampadaire salon` — 60 500, SD 18 — n'était couvert nulle part.** C'est le plus gros gisement de toute la carte mots-clés. Il l'est maintenant.
- **Le `<title>` de `luminaires` portait « Luminaire design »**, alors que le §3 réserve le mot `design` à l'accueil : c'est ce qui maintient les deux pages sur deux SERP séparées (recouvrement mesuré à ~10 %, §1). Remis à `Luminaires — suspensions, appliques et plafonniers | Estrora`.
- **Les 6 métadescriptions faisaient 158 à 183 caractères**, au-delà de la coupe de Google. Retaillées entre 128 et 139.

### 9.7 Bloquants restants — hors périmètre de cette passe

- [ ] **La vitrine n'est pas protégée par mot de passe.** `estrora.com` répond publiquement.
- [ ] **Les 16 produits sont en `ACTIVE`**, pas en `DRAFT`.
- [ ] **Les 16 produits affichent 0,00 €.** Un visiteur peut mettre au panier à zéro euro.
- [ ] Immatriculation BCE — passage `ACTIVE` interdit tant qu'elle manque.

Captures de contrôle : `Niches/luminaires/screenshots/2026-09-14-collection-pc.png` et `2026-09-14-collection-mobile.png`.
