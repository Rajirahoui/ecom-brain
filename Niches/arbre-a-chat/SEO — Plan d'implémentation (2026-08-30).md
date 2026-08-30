---
type: plan
title: Passe SEO et maillage interne — store Chateliers
niche: arbre-a-chat
etape: 7a
updated: 2026-08-30
tags: [ecom, seo, geo, maillage, schema, arbre-a-chat]
---

# Passe SEO et maillage interne — plan d'implémentation

> **Pour l'exécutant :** SOUS-SKILL REQUIS — `superpowers:subagent-driven-development` ou `superpowers:executing-plans`. Les étapes sont en cases à cocher.

**Goal :** rendre les 15 URLs de chateliers.com lisibles par Google et citables par les moteurs génératifs, sans changer un pixel du rendu validé.

**Architecture :** trois couches indépendantes. (1) Le **HTML sémantique** est produit par un patcheur Python qui réécrit les balises des sections `ch-*` à partir d'une table de correspondance explicite, jamais par heuristique. (2) Les **métadonnées** (title, meta, H1 de collection) vivent dans l'admin Shopify, pas dans le thème, pour rester modifiables sans rebuild. (3) Le **JSON-LD** est un snippet unique rendu depuis `layout/theme.liquid`, qui branche sur `request.page_type`.

**Tech stack :** Liquid (thème Horizon), Python 3 (patcheurs `build-theme/`), Admin GraphQL API 2025-07 via `_Scripts/shopify_token.sh`, Ubersuggest MCP (locId 2250) pour les volumes.

**Spec :** ce fichier porte sa propre spec (section « Décisions arbitrées » ci-dessous). Sources de méthode : `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO` §§ 5 bis, 6, 7 · `.../Optimisations_GEO` §§ 2, 4, 10 · `Niches/arbre-a-chat/Méga-menu et arborescence` · `00_CERVEAU_MERE/04_Conformité HALAL`.

---

## Décisions arbitrées (Raji, 2026-08-30)

| Question | Tranché |
|---|---|
| Qui porte `arbre a chat` (90 500/mois) | **L'accueil.** `/collections/arbres-a-chat` prend un angle distinct et ne porte plus le générique en title ni en H1 |
| Angle de `/collections/arbres-a-chat` | `grand arbre a chat` : 1 000/mois, SD 23, Transactional, Ubersuggest FR locId 2250, relevé 2026-08-30. Condition de déblocage du blueprint remplie (4 produits ≥ 150 cm : A1 184, A2 170, A3 sol-plafond, Massif 144-180) |
| Support des guides | **Migration vers `/blogs/conseils/`**, redirection 301 depuis `/pages/guide-maine-coon` |
| Périmètre titles et metas | **Les 21 produits**, DRAFT compris |
| Visage d'homme sur les visuels | **Autorisé** (amendement du gate, 2026-08-29). Aucune femme reste un veto sans exception |

## Global Constraints

Ces règles s'appliquent à **toutes** les tâches, implicitement.

- **Gate HALAL au-dessus de tout.** Ordre d'autorité : HALAL > Brand > CRO > SEO > Perf. Un gain SEO ne rachète jamais un manquement au gate.
- **Le balisage décrit ce que la page affiche.** Un JSON-LD qui annonce autre chose que le rendu est une donnée trompeuse, interdite.
- **Zéro `AggregateRating`, zéro `Review`** tant qu'aucun avis réel n'est affiché.
- **Zéro chiffre inventé** dans un title, une meta, un schema ou une ancre. Pas de délai, pas de note, pas de compteur, pas de « meilleur », pas de « n°1 ».
- **Un seul `<h1>` par page rendue**, mot-clé principal dedans, texte délibérément différent du title.
- **Zéro tiret cadratin** dans tout texte produit (règle d'écriture de Raji). Deux-points, virgules ou parenthèses.
- **Aucun changement visuel.** Toute conversion de balise conserve l'attribut `style` inline et ajoute `margin:0`. Une diff qui déplace un pixel est un échec de tâche.
- **Les sections locales font foi pour cette passe.** Vérifié le 2026-08-30 : les 18 sections de `build-theme/sections/` sont **byte-identiques** au thème live. `build_assemble.py` est hors service (scratchpad de session morte), donc on patche les sections directement et on pousse par `push_sections.py`. La resynchronisation de la maquette est un chantier distinct.
- **Réutiliser `build-theme/shopify.py`** (fonction `gql(query, variables)`) dans tout nouveau script. Ne pas réécrire un client Admin API.
- **Longueurs :** title 50 à 60 caractères, meta description 150 à 160 caractères. Mot-clé principal **en début** de title.
- **Volumes :** tout chiffre porte son outil et sa date. Relevé **sans accents** (Ubersuggest sépare les graphies : `arbre a chat` 90 500 contre `arbre à chat` 18 100).
- **Store :** `vzfbgt-k0.myshopify.com`, domaine public `chateliers.com`. Renouveler le jeton par `bash _Scripts/shopify_token.sh` en ouverture de session, puis vérifier la boutique par `{ shop { name myshopifyDomain } }` avant toute écriture.

## Volumes relevés (Ubersuggest, FR locId 2250, 2026-08-30)

| Mot-clé (sans accents) | Volume | SD | Intention |
|---|---|---|---|
| `arbre a chat` | 90 500 | 30 | Transactional |
| `griffoir chat` | 14 800 | 26 | Commercial |
| `herbe a chat` | 14 800 | 15 | Informational |
| `arbre a chat bois` | 6 600 | 31 | Transactional |
| `arbre a chat maine coon` | 5 400 | 16 | Transactional |
| `arbre a chat mural` | 4 400 | 21 | Transactional |
| `arbre a chat design` | 4 400 | 26 | **Informational** |
| `grand arbre a chat` | 1 000 | 23 | Transactional |
| `griffoir mural chat` | 720 | 18 | Transactional |
| `arbre a chat pour gros chat` | 390 | 22 | Transactional |
| `poteau sisal arbre a chat` | 30 | 36 | non qualifiée |
| `arbre a chat sur pied` | **0** | 4 | aucune — écartée |

## Structure de fichiers

| Fichier | Statut | Responsabilité |
|---|---|---|
| `Niches/arbre-a-chat/SEO — Carte mots-clés.md` | créer | Le contrat mot-clé → URL. Une ligne par URL destinée à se positionner |
| `Niches/arbre-a-chat/GEO — Audit citabilité.md` | créer | Checklist GEO § 10 remplie, décision robots par agent, liste de prompts figée |
| `build-theme/seo_audit.py` | créer | Auditeur live réutilisable. Sert de test à toutes les tâches suivantes |
| `build-theme/headings_map.py` | créer | Table explicite section → (marqueur, niveau). Aucune heuristique |
| `build-theme/build_headings.py` | créer | Applique `headings_map` aux sections, pousse, vérifie |
| `build-theme/build_seo_meta.py` | créer | Écrit `seo.title` / `seo.description` sur produits, collections, pages |
| `build-theme/snippets/ch-schema.liquid` | créer | JSON-LD unique, branche sur `request.page_type` |
| `build-theme/build_maillage.py` | créer | Injecte les blocs de liens internes dans les sections fiche et guide |
| `build-theme/sections/ch-*.liquid` | modifier | 18 sections, patchées par les scripts ci-dessus |
| `layout/theme.liquid` (live) | modifier | Une ligne : `{%- render 'ch-schema' -%}` avant `</head>` |

---

# Task 0 : retirer la preuve fabriquée de la galerie Le Massif

**Bloquant gate. Rien d'autre ne se pousse avant.**

**Files :**
- Modifier : le média produit `chatelier-massif-04-avis.png` sur `le-massif` (par API)

**Interfaces :**
- Consomme : rien
- Produit : une galerie Le Massif sans allégation d'avis, condition d'entrée de toutes les tâches suivantes

Le visuel affiche en pixels « 4,7/5 sur 82 avis » et le témoignage « Mes chats l'ont direct adopté. ». Le store a zéro avis réel. `00_CERVEAU_MERE/04_Conformité HALAL` : zéro avis ou témoignage inventé. L'amendement du 2026-08-29 le confirme : mise en scène oui, faux avis non.

- [ ] **Étape 1 : constater l'état live**

```bash
curl -sL -A "Mozilla/5.0" "https://chateliers.com/products/le-massif" | grep -c "massif-04-avis"
```

Attendu avant correction : `3`.

- [ ] **Étape 2 : demander l'arbitrage à Raji**

Trois issues, aucune n'est prise sans lui : (a) retirer le média de la galerie, (b) régénérer la slide sans la mention d'avis via la recette img2img ChatGPT, (c) garder si des avis fournisseur réels et verbatim sont importés et affichés sur la fiche, auquel cas le chiffre affiché doit être le **compte réel** des avis publiés.

- [ ] **Étape 3 : appliquer l'issue retenue**

Si (a), détacher le média du produit par `productDeleteMedia`. Si (b), remplacer le fichier et repointer. Si (c), la tâche devient un chantier d'import d'avis et sort de ce plan.

- [ ] **Étape 4 : vérifier**

```bash
curl -sL -A "Mozilla/5.0" "https://chateliers.com/products/le-massif" | grep -c "massif-04-avis"
```

Attendu après (a) ou (b) : `0`.

- [ ] **Étape 5 : consigner**

Ajouter une ligne datée à `Niches/arbre-a-chat/Build — reste manuel.md`, section « Purgé du rendu », précisant que la purge du 30/08 portait sur le HTML et pas sur les pixels.

---

# Task 1 : la carte de mots-clés (le contrat)

**Files :**
- Créer : `Niches/arbre-a-chat/SEO — Carte mots-clés.md`

**Interfaces :**
- Consomme : les volumes du tableau ci-dessus, l'inventaire d'URLs du sitemap
- Produit : pour chaque URL, le triplet `(mot_cle_principal, intention, h1)` que les tâches 3, 4 et 5 lisent. **Aucune autre tâche n'invente un mot-clé.**

- [ ] **Étape 1 : relever l'inventaire réel d'URLs**

```bash
curl -sL "https://chateliers.com/sitemap.xml" | grep -o "https://chateliers.com/sitemap_[^<]*" | sed 's/&amp;/\&/g' \
  | while read u; do curl -sL "$u" | grep -o "<loc>[^<]*</loc>" | sed 's/<[^>]*>//g'; done | grep -v cdn.shopify
```

Attendu : 6 produits, 13 pages, 6 collections, 1 blog. Si le compte diffère, le catalogue a bougé et la carte se construit sur le nouveau compte.

- [ ] **Étape 2 : écrire le tableau de mapping**

Colonnes imposées par `Mots_Cles_SEO_GEO` § 7 : `Mot-clé principal | Volume (outil + date) | Occupants du top 10 | Produit attendu | Intention | Page cible | Statut | Priorité | Secondaires`. Contenu de départ, à compléter ligne par ligne :

| Mot-clé principal | Volume | Intention | Page cible | Priorité |
|---|---|---|---|---|
| `arbre a chat` | 90 500 | Transactional | `/` | 3 |
| `griffoir chat` | 14 800 | Commercial | `/collections/griffoirs` | 2 |
| `arbre a chat mural` | 4 400 | Transactional | `/collections/arbres-muraux` | 2 |
| `arbre a chat maine coon` | 5 400 | Transactional | `/blogs/conseils/arbre-a-chat-maine-coon` | 1 |
| `grand arbre a chat` | 1 000 | Transactional | `/collections/arbres-a-chat` | 2 |
| `griffoir mural chat` | 720 | Transactional | `/products/griffoir-mural-sisal-forme-souris` | 1 |
| `herbe a chat` | 14 800 | Informational | `/collections/accessoires` | 2 |
| `poteau sisal arbre a chat` | 30 | non qualifiée | `/collections/pieces-de-rechange` | 3 |

- [ ] **Étape 3 : écrire les lignes « écartée » avec leur raison**

Trois au minimum, sinon elles seront reproposées à chaque passe : `arbre a chat bois` (6 600, recouvrement de SERP 58 % avec la tête, relevé 24/08, l'accueil la couvre), `arbre a chat design` (4 400, intention Informational, guide possible, jamais collection), `arbre a chat sur pied` (**0 de volume**, relevé 2026-08-30, l'angle envisagé pour la collection est mort).

- [ ] **Étape 4 : passer les trois contrôles de cannibalisation du § 5**

Un, normaliser les libellés et compter les lignes restantes. Deux, retirer d'office ce que le domaine consomme. Trois, trancher tout doute par relevé sur `1or2pages.com` et **suivre le verdict de l'outil**, pas une impression. Écrire le comptage dans la fiche.

- [ ] **Étape 5 : écrire la colonne H1**

Une par URL, mot-clé dedans, **différente du title**. Valeurs de départ :

| URL | H1 |
|---|---|
| `/` | `Le salon est à lui aussi.` + sous-ligne portant `arbres à chat en bois` (voir Task 3, étape 4) |
| `/collections/arbres-a-chat` | `Grands arbres à chat, du sol au plafond` |
| `/collections/griffoirs` | `Griffoirs pour chat, sisal et fixation murale` |
| `/collections/arbres-muraux` | `Arbres à chat muraux : la hauteur sans le sol` |
| `/collections/accessoires` | `Herbe à chat et compléments` |
| `/collections/pieces-de-rechange` | `Pièces de rechange : ce qui s'use se remplace` |
| fiche produit | `{{ product.title }}` |
| guide Maine Coon | `Quel arbre à chat pour un Maine Coon ?` |

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/SEO — Carte mots-clés.md"
git commit -m "seo(arbre-a-chat): carte de mots-cles, contrat mot-cle vers URL"
```

---

# Task 2 : l'auditeur, qui sert de test à tout le reste

**Files :**
- Créer : `Niches/arbre-a-chat/build-theme/seo_audit.py`

**Interfaces :**
- Consomme : rien
- Produit : `python3 seo_audit.py --check <critère>` qui sort en code retour non nul si un critère échoue. **Chaque tâche suivante l'appelle avant et après.**

Interface complète, figée ici parce que sept tâches l'appellent :

```
python3 seo_audit.py --check {h1|meta|schema|schema-prix|maillage|profondeur|all}
                     [--inbound]              # compte aussi les liens reçus
                     [--url <URL>]            # restreint à une URL
                     [--baseline <f.json>]    # écrit la ligne de base
                     [--compare <f.json>]     # diffe contre une ligne de base
```

- [ ] **Étape 1 : écrire le script**

Il audite les 15 URLs live et vérifie, par page : exactement un `<h1>` dans le DOM, au moins un `<h2>` dans `<main>`, présence et types de JSON-LD, longueur de title et de meta, nombre de liens internes émis depuis `<main>` en distinguant produit, collection et page, et nombre de liens reçus. Il connaît les seuils du cerveau : 2 liens minimum par fiche produit, title 50 à 60, meta 150 à 160.

- [ ] **Étape 2 : lancer sur l'état actuel, pour figer la ligne de base**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check all --baseline baseline-2026-08-30.json
```

Attendu, et c'est l'état constaté ce jour : 0 H1 sur 15 pages, 0 bloc JSON-LD, 0 lien produit vers produit sur 6 fiches, 2 metas hors bornes, 2 metas absentes.

- [ ] **Étape 3 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/seo_audit.py" "Niches/arbre-a-chat/build-theme/baseline-2026-08-30.json"
git commit -m "seo(arbre-a-chat): auditeur live et ligne de base avant passe"
```

---

# Task 3 : le HTML sémantique

**Files :**
- Créer : `build-theme/headings_map.py`, `build-theme/build_headings.py`
- Modifier : les 18 `build-theme/sections/ch-*.liquid`

**Interfaces :**
- Consomme : la colonne H1 de la carte (Task 1, étape 5)
- Produit : un DOM à un seul `<h1>` par page, avec H2 et H3 hiérarchisés

**Mécanique.** Le swap desktop/mobile est un `display:none` en media query, donc **les deux branches sont dans le DOM**. Conséquence non négociable : la branche `ch-desk` porte les vraies balises `h1/h2/h3`, la branche `ch-mob` garde ses `div` et reçoit `role="heading" aria-level="N"`. Un seul H1 dans le DOM, lecteurs d'écran mobile servis, zéro pixel déplacé.

**Répartition des H1.** Une page rend plusieurs sections. Seule la section « principale » d'un gabarit porte un H1. `ch-fiche-socle`, `ch-header` et `ch-footer` n'en portent **jamais** : elles sont montées sous une autre section.

| Section | Porte un H1 ? |
|---|---|
| `ch-accueil`, `ch-collection`, `ch-collection-generique`, `ch-fiche`, `ch-fiche-bundle`, `ch-fiche-griffoir`, `ch-fiche-mural`, `ch-fiche-piece`, `ch-guide`, `ch-guide7`, `ch-histoire`, `ch-aide`, `ch-legal`, `ch-recherche`, `ch-404` | oui, un seul |
| `ch-fiche-socle`, `ch-header`, `ch-footer` | non |

- [ ] **Étape 1 : écrire la table de correspondance**

`headings_map.py` déclare, par fichier de section, une liste de tuples `(ancre_texte_unique, niveau)`. L'ancre est une sous-chaîne exacte du fichier, jamais une expression de taille de police. Exemple pour `ch-collection-generique.liquid` :

```python
MAP = {
  "ch-collection-generique.liquid": [
    ("font-size: 42px; color: #2B1F14;\">{{ collection.title", 1),   # branche desk
    ("font-size: 34px; line-height: 1.1; color: #2B1F14;\">{{ collection.title", None),  # branche mob -> role heading
  ],
}
```

`None` en niveau signifie : branche mobile, poser `role="heading" aria-level=<niveau de son jumeau desk>`.

- [ ] **Étape 2 : écrire le patcheur**

`build_headings.py` lit chaque section, applique la table, et pour chaque conversion remplace `<div style="X">` par `<hN style="X; margin:0;">` en fermant correctement. Il **refuse de tourner** si une ancre est introuvable ou trouvée plus d'une fois : une ancre ambiguë est un bug de table, pas un cas à deviner.

- [ ] **Étape 3 : lancer à blanc et lire la diff**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 build_headings.py --dry-run
git diff --stat sections/
```

Attendu : ~119 conversions sur 17 fichiers, aucune ligne autre qu'une balise ouvrante ou fermante modifiée.

- [ ] **Étape 4 : le cas particulier de l'accueil**

Le hero porte trois blocs : un surtitre 13px `DU BOIS, PAS DU CARTON`, une ligne 66px `Le salon est à lui aussi.`, une sous-ligne 19px `Assez beau pour rester dans le salon, assez solide pour qu'il ose tous ses sauts`. La ligne 66px seule ne contient pas le mot-clé. Solution sans changement visuel : envelopper la ligne 66px **et** la sous-ligne 19px dans un `<h1 style="display:flex; flex-direction:column; gap:22px; margin:0;">`, et réécrire la sous-ligne en `Des arbres à chat en bois, assez beaux pour rester dans le salon, assez solides pour qu'il ose tous ses sauts`. Le parent est déjà un flex à `gap:22px`, la reprise du gap sur le h1 rend le résultat identique au pixel. Le H1 porte alors le mot-clé, la voix de marque est intacte, et le mot-clé est tôt dans l'introduction.

- [ ] **Étape 5 : le H1 des collections vient d'un metafield**

`collection.title` vaut `Arbres à chat`, ce qui ne porte pas `grand arbre a chat`. Le H1 se rend depuis `collection.metafields.custom.h1` avec repli sur `collection.title` :

```liquid
{%- assign ch_h1 = collection.metafields.custom.h1 | default: collection.title -%}
<h1 style="font-family: 'Young Serif', Georgia, serif; font-size: 42px; color: #2B1F14; margin:0;">{{ ch_h1 | escape }}</h1>
```

Le libellé de menu et le titre admin restent intacts. Les valeurs des metafields sont écrites en Task 4.

- [ ] **Étape 6 : appliquer et pousser**

⚠️ `build_assemble.py` **ne peut plus tourner** : il lit `theme_out/*.html` dans un scratchpad de session morte (`.../321756c8-.../scratchpad`), effacé. Le pipeline maquette vers section est donc hors service pour cette passe. Conséquence assumée : les sections se patchent **directement** dans `build-theme/sections/*.liquid`, qui sont byte-identiques au live (vérifié le 2026-08-30), et se poussent par `themeFilesUpsert`. La resynchronisation de la maquette est un chantier distinct, hors de ce plan.

Créer `build-theme/push_sections.py`, qui importe le helper existant plutôt que d'en refaire un :

```python
import sys, json
sys.path.insert(0, ".")
from shopify import gql   # helper existant, build-theme/shopify.py

M = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { filename message }
  }
}"""
```

Puis :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 build_headings.py && python3 push_sections.py sections/
```

Attendu : 18 fichiers upsertés, `userErrors` vide.

- [ ] **Étape 7 : vérifier en live**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check h1
```

Attendu : `1` H1 par page sur les 15 URLs, et au moins un H2 dans `<main>` sur chacune. Zéro page à 0 ou à 2 H1.

- [ ] **Étape 8 : contrôle visuel**

Capturer accueil, une collection et une fiche en desktop et mobile, comparer aux captures de `Niches/arbre-a-chat/screenshots/`. Toute différence visible annule la tâche.

- [ ] **Étape 9 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/"
git commit -m "seo(arbre-a-chat): H1 unique et hierarchie Hn sur les 18 sections"
```

---

# Task 4 : titles, meta descriptions, metafields H1

**Files :**
- Créer : `build-theme/build_seo_meta.py`, `build-theme/seo_meta.json`

**Interfaces :**
- Consomme : la carte (Task 1)
- Produit : `seo.title` et `seo.description` peuplés sur 21 produits, 6 collections, 13 pages, plus `custom.h1` sur 6 collections

- [ ] **Étape 1 : écrire les valeurs dans `seo_meta.json`**

Une entrée par ressource, avec `handle`, `type`, `title`, `description`, et pour les collections `h1`. Valeurs de départ, mot-clé en début, 50 à 60 caractères :

| Ressource | Title |
|---|---|
| accueil (`shop`) | `Arbre à chat en bois et sisal, fait pour le salon` |
| `arbres-a-chat` | `Grand arbre à chat : nos modèles du sol au plafond` |
| `griffoirs` | `Griffoir chat en sisal, mural ou sur pied` |
| `arbres-muraux` | `Arbre à chat mural : parcours, hamac et perchoirs` |
| `accessoires` | `Herbe à chat et accessoires pour arbre à chat` |
| `pieces-de-rechange` | `Pièces de rechange pour arbre à chat` |

Le title de l'accueil se pose dans Boutique en ligne, Préférences, pas sur une collection.

- [ ] **Étape 2 : écrire le script**

`build_seo_meta.py` lit le JSON et applique par mutation : `productUpdate` (champ `seo`), `collectionUpdate` (champs `seo` et `metafields`), `pageUpdate`. Il **refuse** d'écrire un title hors bornes 50 à 60 ou une meta hors bornes 150 à 160, et il refuse tout texte contenant un chiffre de délai, une note ou un superlatif non prouvable. Liste de refus en dur : `meilleur`, `n°1`, `24h`, `48h`, `gratuit sous`, `%`, `avis`.

- [ ] **Étape 3 : lancer à blanc**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 build_seo_meta.py --dry-run
```

Attendu : 40 écritures prévues, 0 refus. Un refus signale une valeur à réécrire, pas un seuil à assouplir.

- [ ] **Étape 4 : appliquer**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 build_seo_meta.py
```

- [ ] **Étape 5 : vérifier**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check meta
```

Attendu : 15 titles dans les bornes, 15 metas présentes et dans les bornes, 0 meta absente. Les deux metas de 251 et 320 caractères constatées le 30/08 doivent avoir disparu.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/build_seo_meta.py" "Niches/arbre-a-chat/build-theme/seo_meta.json"
git commit -m "seo(arbre-a-chat): titles, metas et metafield H1 sur 40 ressources"
```

---

# Task 5 : le JSON-LD

**Files :**
- Créer : `build-theme/snippets/ch-schema.liquid`
- Modifier : `layout/theme.liquid` (live), une ligne

**Interfaces :**
- Consomme : les objets Liquid `product`, `collection`, `page`, `article`, `shop`
- Produit : un bloc `application/ld+json` par page, typé selon la page

- [ ] **Étape 1 : écrire le snippet**

Un seul fichier, branche sur `request.page_type`. Règles dures : le prix vient de `product.selected_or_first_available_variant.price`, jamais d'un chiffre en dur, pour que le schema suive l'admin en temps réel. `availability` vaut `InStock` seulement si `variant.available`. `hasMerchantReturnPolicy` porte 14 jours (rétractation UE). `BreadcrumbList` se construit depuis `collection.title` et `product.title`, cohérent avec l'URL. `Organization` sur l'accueil avec `name: "Chateliers"`, `url`, `logo`, `contactPoint` sur `contact@chateliers.com`. `ItemList` sur collection, dans l'ordre affiché. **Aucun `aggregateRating`, aucun `review`, aucune propriété que la page n'affiche pas.**

- [ ] **Étape 2 : brancher et pousser**

Insérer `{%- render 'ch-schema' -%}` dans `layout/theme.liquid` juste avant `{{ content_for_header }}`. Tirer d'abord la version live du layout, la patcher, la repousser :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 push_sections.py snippets/ch-schema.liquid layout/theme.liquid
```

- [ ] **Étape 3 : pousser et vérifier la validité JSON**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check schema
```

Attendu : `Product` + `Offer` + `BreadcrumbList` sur les 6 fiches, `CollectionPage` + `ItemList` + `BreadcrumbList` sur les 6 collections, `Organization` + `WebSite` sur l'accueil, `Article` sur les guides. Chaque bloc doit parser en JSON strict.

- [ ] **Étape 4 : vérifier la concordance prix**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check schema-prix
```

Le `price` du schema doit égaler au centime le prix affiché dans la buybox. Un écart est un défaut bloquant, pas un arrondi.

- [ ] **Étape 5 : valider chez Google**

Passer `https://chateliers.com/products/le-massif` et `https://chateliers.com/collections/griffoirs` au test des résultats enrichis. Zéro erreur. Les avertissements sur `aggregateRating` manquant sont **attendus et voulus** : on n'a pas d'avis.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid"
git commit -m "seo(arbre-a-chat): JSON-LD Product, Offer, Breadcrumb, Organization, ItemList"
```

---

# Task 6 : le maillage des fiches produit

**Files :**
- Créer : `build-theme/build_maillage.py`
- Modifier : `sections/ch-fiche-socle.liquid` (le bloc est commun à toutes les fiches, donc il s'écrit une fois)

**Interfaces :**
- Consomme : `product.collections`, `collection.products`
- Produit : 2 liens internes minimum par fiche, calculés, jamais codés en dur

**Règle appliquée** (`Mots_Cles_SEO_GEO` § 6, décision du 2026-08-27) : par fiche, un lien vers la **collection la plus profonde** qui contient le produit, un lien vers le **produit suivant** de cette collection. Un troisième vers un guide pilier si la collection en a un. Ancre **descriptive**, placée haut, jamais « cliquez ici ». Les liens du sitemap XML **ne comptent pas**.

- [ ] **Étape 1 : écrire le bloc Liquid**

Le produit suivant se résout en parcourant `collection.products` et en prenant le successeur du produit courant, avec bouclage sur le premier si le courant est le dernier. Rien en dur : ça évite les deux erreurs d'audit du cerveau, refaire un lien déjà présent et pointer vers un produit supprimé.

```liquid
{%- assign ch_coll = product.collections | where: "handle", "arbres-a-chat" | first -%}
{%- unless ch_coll -%}{%- assign ch_coll = product.collections.first -%}{%- endunless -%}
{%- assign ch_suivant = null -%}
{%- for p in ch_coll.products -%}
  {%- if p.handle == product.handle -%}
    {%- assign i = forloop.index0 | plus: 1 -%}
    {%- if i >= ch_coll.products.size -%}{%- assign i = 0 -%}{%- endif -%}
    {%- assign ch_suivant = ch_coll.products[i] -%}
  {%- endif -%}
{%- endfor -%}
```

- [ ] **Étape 2 : poser le bloc haut dans la fiche**

Le bloc se rend juste sous la description, pas en pied de page. Ancres : `Voir tous les {{ ch_coll.title | downcase }}` et `{{ ch_suivant.title }}`, toutes deux descriptives.

- [ ] **Étape 3 : pousser et vérifier**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check maillage
```

Attendu : chaque fiche émet **au moins 2** liens internes contextuels dont **au moins 1 vers un produit**. Ligne de base du 30/08 : 0 lien produit vers produit sur 6 fiches sur 6.

- [ ] **Étape 4 : vérifier l'équilibre émis/reçus**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check maillage --inbound
```

Attendu : aucun produit à 1 seul lien reçu. Constat du 30/08 : les 6 fiches recevaient 1 lien chacune en émettant 8 à 21.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/"
git commit -m "seo(arbre-a-chat): maillage produit, 2 liens minimum calcules par fiche"
```

---

# Task 7 : le blog conseils et les guides

**Files :**
- Créer : blog `conseils`, 3 articles, redirection 301
- Modifier : `sections/ch-guide.liquid` pour rendre un `article` au lieu d'une `page`

**Interfaces :**
- Consomme : le contenu existant de `/pages/guide-maine-coon` (870 mots servis, 435 réels après déduplication desk/mob)
- Produit : `/blogs/conseils/arbre-a-chat-maine-coon` et deux articles neufs, chacun maillé vers une collection **et** vers des produits nommés

- [ ] **Étape 1 : créer le blog**

Par `blogCreate`, handle `conseils`, titre `Conseils`.

- [ ] **Étape 2 : migrer le guide Maine Coon**

Créer l'article par `articleCreate` avec le contenu existant, `publishedAt` daté du jour, puis créer la redirection 301 :

```graphql
mutation { urlRedirectCreate(urlRedirect: {path: "/pages/guide-maine-coon", target: "/blogs/conseils/arbre-a-chat-maine-coon"}) { userErrors { field message } } }
```

- [ ] **Étape 3 : ajouter la bascule vers le commercial**

Le guide n'émettait aucun lien produit le 30/08. Il doit descendre vers `/collections/arbres-a-chat` **et** vers les produits qu'il cite nommément, en ancre descriptive haute. C'est la bascule article vers CTA fiche du § 6 : un guide sans destination commerciale est un article de média.

- [ ] **Étape 4 : écrire les deux guides manquants du blueprint**

`mural-ou-sur-pied` et `fixation`, prévus au panneau CONSEILS et jamais écrits. Chacun porte au moins un passage autoportant de 40 à 90 mots répondant à la question de son titre, réponse avant argumentation, entités nommées en toutes lettres. **Zéro donnée non relevée** : ni charge supportée, ni diamètre de poteau, ni délai.

- [ ] **Étape 5 : mettre le panneau CONSEILS au menu**

Trois entrées sous `Conseils`, remplaçant l'entrée plate `Guide Maine Coon`.

- [ ] **Étape 6 : vérifier**

```bash
curl -sL -o /dev/null -w "%{http_code} %{redirect_url}\n" "https://chateliers.com/pages/guide-maine-coon"
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check maillage --url "https://chateliers.com/blogs/conseils/arbre-a-chat-maine-coon"
```

Attendu : `301` vers la nouvelle URL, et au moins 1 lien produit émis par chaque guide.

- [ ] **Étape 7 : commit**

```bash
git commit -am "seo(arbre-a-chat): blog conseils, migration guide Maine Coon, 2 guides neufs"
```

---

# Task 8 : navigation, plan de site, doublons d'index

**Files :**
- Modifier : menu `main-menu`, menu `footer`
- Créer : `/pages/plan-du-site` et sa section

**Interfaces :**
- Consomme : la carte (Task 1)
- Produit : une arborescence conforme au blueprint, tout nœud utile à 3 clics ou moins

- [ ] **Étape 1 : corriger les deux fautes d'arborescence**

`Arbres muraux` figure deux fois : fille de `Arbres à chat` et entrée de premier niveau. Supprimer le doublon de premier niveau. `Pièces de rechange` est rangée sous `Griffoirs` : parenté fausse au critère de contenance, un poteau de rechange n'est pas un griffoir. La déplacer sous `Arbres à chat`.

- [ ] **Étape 2 : rendre `accessoires` atteignable**

La collection porte 2 produits ACTIVE et n'est ni au menu ni au footer boutique. L'ajouter au menu `footer-boutique` au minimum.

- [ ] **Étape 3 : construire le plan de site HTML**

Livrable **distinct du sitemap XML** (`Mots_Cles_SEO_GEO` § 6, décision du 2026-08-27). Page `/pages/plan-du-site`, liée depuis le footer, listant les 6 collections, les 21 fiches, les 3 guides et les pages utiles. C'est le second chemin d'accès des pages hors méga-menu, et il réduit la profondeur de clic.

- [ ] **Étape 4 : traiter `/collections/frontpage`**

Elle porte 2 produits, aucune description, et figure au sitemap : doublon d'index. Deux issues, à trancher : la vider, ou la passer hors sitemap. Ne pas laisser en l'état.

- [ ] **Étape 5 : vérifier la profondeur**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check profondeur
```

Attendu : toute URL du sitemap atteignable en 3 clics ou moins depuis `/`.

- [ ] **Étape 6 : commit**

```bash
git commit -am "seo(arbre-a-chat): menu dedoublonne, plan de site HTML, frontpage traitee"
```

---

# Task 9 : GEO, entité, audit de citabilité

**Files :**
- Créer : `Niches/arbre-a-chat/GEO — Audit citabilité.md`
- Modifier : `build-theme/chatelier.css` (retrait du wordmark provisoire), fiche `le-massif`

**Interfaces :**
- Consomme : tout ce qui précède
- Produit : le volet SEO et GEO du SHIP GATE, prêt à remettre à l'orchestrateur

- [ ] **Étape 1 : unifier la graphie de marque**

Trois orthographes coexistent en ligne : `Chateliers` (boutique et domaine), `CHATELIER` et `Le Chatelier` (fiche Le Massif), `CHATELIERS` (guide). `Optimisations_GEO` § 6 exige une seule graphie partout. Tout passe à **`Chateliers`**.

- [ ] **Étape 2 : retirer le wordmark CSS provisoire**

`chatelier.css` affiche le nom par `content:` en CSS, donc **invisible aux crawlers**. Le nom de boutique est désormais `Chateliers` en admin, la raison d'être du hack a disparu. Retirer le bloc `Wordmark interim` pour que le nom redevienne du texte indexable.

- [ ] **Étape 3 : écrire les passages autoportants**

Un par page cible, 40 à 90 mots, testé à l'extraction : copié seul dans un document vierge, il garde son sens. Ni « notre produit », ni « cette matière », ni « comme vu plus haut ». Entités nommées en toutes lettres.

- [ ] **Étape 4 : décider le robots.txt par agent**

Le `robots.txt` Shopify actuel laisse passer tous les agents. Écrire la décision par agent **avec sa raison**, d'après la documentation officielle en vigueur, jamais de mémoire.

- [ ] **Étape 5 : figer la liste de prompts de mesure**

15 à 30 prompts d'achat formulés comme un client les pose. Premier relevé daté, consigné au wiki.

- [ ] **Étape 6 : remplir la checklist § 10**

Chaque case cochée repose sur une vérification faite, pas supposée.

- [ ] **Étape 7 : audit final**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 seo_audit.py --check all --compare baseline-2026-08-30.json
```

- [ ] **Étape 8 : mettre à jour l'état de la niche**

Passer `statut: seo` dans le frontmatter de `Niches/arbre-a-chat/_index.md`, réécrire `etape_suivante`, mettre `updated` à la date du jour.

- [ ] **Étape 9 : commit**

```bash
git add "Niches/arbre-a-chat/"
git commit -m "seo(arbre-a-chat): audit GEO, graphie de marque unifiee, passe 7a close"
```

---

## Ce que ce plan ne fait pas

- Il ne touche **aucun prix**, aucune promesse, aucun délai, aucune donnée fournisseur.
- Il ne bascule **aucun produit** de DRAFT à ACTIVE : l'arbitrage du catalogue de lancement est ouvert et n'appartient pas à cette passe.
- Il ne recoche **pas** la protection par mot de passe du storefront : geste manuel de Raji, toujours dû.
- Il ne lance **rien** côté Merchant Center ni Google Ads : la séquence GMC ne démarre qu'après entité remplie, domaine, commande test et live.
