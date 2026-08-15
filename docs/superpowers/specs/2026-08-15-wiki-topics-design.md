# Squelette de topics du wiki — design

**Date :** 2026-08-15 · **Mode :** ATELIER · **Statut :** validé par Raji, prêt pour le plan d'exécution

## 1. Problème, mesuré

Le lobe wiki se dessine dans le graph Obsidian comme une boule unique, sans structure interne. Les mesures :

| Mesure | Valeur | Source |
|---|---|---|
| Fichiers wiki | 86 | `find wiki -name "*.md"` |
| Fichiers des 6 cerveaux réunis | 48 | idem |
| Concepts + entités | 58 | `wiki/concepts` + `wiki/entities` |
| Topics existants | **2** | `wiki/topics` |
| Pages rattachées à « Acquisition payante » | **47 / 58** | frontmatter `topics:` |
| Pages avec `topics: []` | 7 | idem |
| Degré de `wiki/index.md` | **90** | `graph_audit.py` |
| Modularité Q | **+0.313** (« partiel ») | `graph_audit.py` |

Q valait **+0.540** au 2026-08-11. La chute n'est pas due aux cerveaux : ils tiennent à 0 violation de discipline et 91 % d'arêtes intra-lobe. Elle est due au wiki, qui a triplé de taille sans gagner de couche intermédiaire.

Deux causes distinctes, à corriger ensemble :

1. **Un seul topic absorbe 81 % des pages.** La couche « topic » existe dans le schéma mais n'a jamais été peuplée.
2. **`wiki/index` liste les 86 pages à plat.** Même avec de bons topics, ses 90 arêtes maintiennent la boule.

Corriger (1) sans (2) ajoute 4 nœuds dans la boule au lieu de la casser.

## 2. Décision d'axe : les topics découpent le sujet, pas le cerveau

Le frontmatter porte déjà `cerveaux: []` (`MERE`/`INTENTION`/`CREATION`/`TECHNIQUE`/`NICHE`/`META`). Faire des topics une seconde expression de cet axe dupliquerait un champ existant, et rendrait ambiguë toute page servant deux cerveaux (`Méga menu` porte `[TECHNIQUE, INTENTION]`, `Fausse urgence` porte `[MERE, CREATION, TECHNIQUE]`).

**Les topics découpent le sujet ; `cerveaux:` dit qui consomme.** Deux axes orthogonaux — même construction que dossiers (QUI agit) × PLAYBOOK (QUAND).

**Règle posée :** une page concept/entity porte **exactement un** topic. Zéro est un défaut de classement ; deux rouvre la boule par un autre chemin.

## 3. Les six topics

Liste **fermée**. Un septième topic se crée par décision explicite, pas au fil d'un ingest.

### 3.1 Recherche et intention *(nouveau)*

Ce que les gens tapent, en quel volume, avec quelle intention.

Concepts (9) : `Intention de recherche` · `Volume de recherche` · `Longue traîne` · `Keyword difficulty` · `SERP` · `AI Overview` · `Saisonnalité` · `Mot-clé de collection` · `Cannibalisation`
Entités (5) : `Google Keyword Planner` · `Google Trends` · `Semrush` · `Ubersuggest` · `Reddit`

### 3.2 Autorité et netlinking *(nouveau)*

Ce qui fait ranker une page une fois le mot-clé choisi, et comment on mesure si un concurrent est battable.

Concepts (8) : `Backlink` · `Domaine référent` · `Authority Score` · `Ratio backlinks-trafic` · `PBN` · `Empreinte SEO` · `Exact match domain` · `Maillage interne`

### 3.3 Acquisition payante *(existe)*

Payer pour un visiteur qualifié, mesurer ce qu'il rapporte, couper ou amplifier.

Concepts (10) : `Demande existante vs interruption` · `CPC` · `ROAS` · `Stratégie d'enchère` · `Règle de coupe` · `Isolement produit gagnant` · `Suivi de conversion` · `Phase d'apprentissage` · `Shopping Standard vs Performance Max` · `Flux produit`
Entités (4) : `Google Ads` · `Google Shopping` · `Google Merchant Center` · `Simprosys`

### 3.4 Validation de niche *(nouveau)*

Le filtre amont : est-ce que cette niche mérite un store, et où on achète.

Concepts (7) : `Validation de niche` · `Marché vs niche` · `Niche de passionnés` · `Niche émotionnelle` · `Big Four` · `Effet wow` · `Panier moyen`
Entités (4) : `TrendTrack` · `1688` · `AliExpress` · `Alibaba`

> Les trois places de sourcing sont ici faute d'un topic « Sourcing et fournisseurs » qui n'aurait aujourd'hui **aucun concept**. Le vault refuse les structures vides (cf. décision « pas de cerveau RÉTENTION », 2026-08-12). Condition de graduation : à l'ingest du module Sourcing, si ≥ 4 concepts propres apparaissent, le topic se crée et ces 4 entités déménagent.

### 3.5 Conversion et boutique *(nouveau)*

Ce qui se passe sur le store une fois le visiteur arrivé.

Concepts (5) : `Taux de conversion` · `Upsell` · `Méga menu` · `Liquid` · `Angle marketing`
Entités (2) : `Shopify` · `Nabu`

### 3.6 Conformité marchande *(existe)*

Ce qu'une boutique doit annoncer, tenir et prouver — client, loi FR/EU, plateformes.

Concepts (4) : `Délai de livraison annoncé` · `Rétractation 14 jours` · `Fausse urgence` · `Preuve invérifiable`

### 3.7 Contrôle d'exhaustivité

9+8+10+7+5+4 = **43 concepts**. 5+0+4+4+2+0 = **15 entités**. Le compte tombe juste : aucune page orpheline, aucune page en double.

### 3.8 Corrections que le classement produit au passage

- `Méga menu` : *Acquisition payante* → **Conversion et boutique**.
- `Panier moyen` : *Acquisition payante* → **Validation de niche**.
- 7 pages passent de `topics: []` à un topic réel : `Effet wow`, `Flux produit`, `Liquid`, `Volume de recherche`, `Nabu`, `Shopify`, `Simprosys`. `Volume de recherche` est à degré 27 — un des nœuds les plus liés du vault, rattaché à rien jusqu'ici.

## 4. `wiki/index` : déléguer la structure, garder le catalogue

L'index cumule aujourd'hui deux fonctions dans un seul mécanisme : **structure** (par où on entre) et **catalogue** (tout ce qui existe). Les 90 wikilinks servent la seconde et détruisent la première.

Décompte réel de ses 87 wikilinks : 58 concepts/entités + 20 sources + 2 topics + 3 gabarits + `_SCHEMA` + `log` + le rayon vers l'orchestrateur.

**Séparation :**

- **Structure** → 6 topics + 3 gabarits + `_SCHEMA` + `log` + le rayon `00_CERVEAU_MERE/00_Orchestrateur`. Soit **12 arêtes**, toutes structurelles.
- **Catalogue** → `wiki/Wiki.base`, une Base Obsidian qui lit les frontmatter et rend la liste **live** : concepts et entités groupés par `topics`, sources groupées par date, avec `type`, `updated`, `cerveaux`.

Les 78 arêtes retirées sont les 58 concepts/entités et les 20 sources.

> Les 3 gabarits et `log` **restent liés**. Ils ont été rattachés à `wiki/index` le 2026-08-11 précisément parce qu'ils pendaient dans le vide ; les lâcher ici régresserait cette réparation. Ils n'ont pas de topic — ce sont des outils du mode, pas de la connaissance.

**Les 20 sources ne se détachent pas.** Elles sont citées en provenance par les concepts qu'elles ont produits — l'audit leur mesure des degrés de 30, 23 et 19. Le plan doit néanmoins vérifier qu'aucune ne tombe à 0 après le retrait des liens d'index.

Une Base ne produit **aucune arête de graph**. Le motif est déjà éprouvé dans ce vault : `Niches/Niches.base` rend l'état des niches, `🗂️ DASHBOARD` l'embarque, et personne ne recopie l'état à la main.

Bénéfice : degré de l'index **90 → ~8**, sans perdre une seule information navigable. Le catalogue devient même meilleur qu'avant — il se trie et se filtre, et il ne peut plus se désynchroniser du contenu réel.

## 5. Verrouiller l'entrée : `_SCHEMA` et `/concept-extract`

Sans cette section, le module 09 recrée le problème au prochain ingest. **C'est la raison de faire ce travail maintenant plutôt qu'après.**

- **`wiki/_SCHEMA.md`** — la ligne `topics/` décrit aujourd'hui des « grandes catégories stables, rares ». Elle devient : la **liste fermée des 6**, la règle « exactement un topic par page concept/entity », et la condition de création d'un septième.
- **`.claude/commands/concept-extract.md`** — le prompt doit imposer le choix d'un topic **dans la liste**, et refuser `topics: []`. Une page sans topic est un défaut de l'extraction, pas un état d'attente.
- **`wiki/_gabarits/`** — les gabarits concept et entity portent la liste en commentaire, pour que le champ se remplisse sans aller lire le schéma.

## 6. Vérification

Mesuré, pas jugé à l'œil. Avant/après avec `python3 _Scripts/graph_audit.py` :

| Critère | Avant | Cible |
|---|---|---|
| Degré `wiki/index.md` | 90 | **12** (6 topics + 3 gabarits + `_SCHEMA` + `log` + rayon) |
| Modularité Q | +0.313 | ≥ +0.45 |
| Pages concept/entity sans topic | 7 | **0** |
| Pages avec ≥ 2 topics | 0 | **0** |
| Pages `wiki/` à degré 0 | 0 | **0** — aucune source ne doit tomber en orphelin |
| Violations de discipline de liens | 0 | **0** |
| Liens cassés | 9 cibles non résolues (préexistant) | pas de régression |

Contrôle d'exhaustivité automatisable : un script de vérification qui relit les 58 frontmatter et confirme qu'un et un seul topic de la liste fermée est présent.

Contrôle visuel final : rouvrir la vue graphique et constater 6 grappes au lieu d'une boule. Le chiffre décide, l'image confirme.

## 7. Hors périmètre

- **Aucun contenu de page n'est réécrit.** L'opération touche le classement, les liens et deux fichiers de règles. Le corps des 58 pages est intact.
- Les 193 orphelins de `raw/transcripts/` restent orphelins : ce sont des sources immuables, non liées par construction.
- Les 9 cibles de liens non résolues préexistantes ne sont pas traitées ici.
- L'ingest du module 09 ne commence qu'après.

## 8. Risques et réversibilité

- **Réversible intégralement** par `git revert` : aucune destruction, aucun renommage de fichier existant.
- **Le seul choix difficilement réversible est la liste des 6.** Un topic mal coupé se répare mal une fois 30 pages dedans — d'où la validation explicite de la liste avant écriture, obtenue le 2026-08-15.
- **Risque résiduel : la Base.** Si `Wiki.base` rend mal (syntaxe, filtre), le catalogue est temporairement dégradé alors que l'index a déjà lâché ses 90 liens. Mitigation : écrire et vérifier la Base **avant** d'alléger l'index, jamais l'inverse.
