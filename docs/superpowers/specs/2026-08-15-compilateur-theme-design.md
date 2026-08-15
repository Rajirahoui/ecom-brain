# Compilateur de thème — Blueprint → code posable — design

**Date :** 2026-08-15 · **Mode :** ATELIER (construction) + OPÉRATIONNEL étape 6 (usage) · **Statut :** validé par Raji, prêt pour le plan d'exécution

Sous-système **#2** de deux. Consomme la sortie de **#1** (`2026-08-15-benchmark-structurel-design.md`). **#1 se construit d'abord** — sans lui, #2 compile le squelette générique et industrialise la fadeur.

## 1. Problème

Aujourd'hui l'étape 4 produit un plan en prose (`Niches/<niche>/Blueprint store.md`) et l'étape 6 le traduit à la main en réglages Shopify. Deux conséquences mesurables dans les fichiers existants :

1. **Non-déterminisme.** Rien ne garantit que chaque section du plan finit dans le store. `Recette build Shopify (MCP)` §6.6 se contente de « ordre et contenu selon le blueprint » — une instruction, pas une vérification.
2. **Une liste manuelle qui grossit.** Le même §6.6 prévoit `Niches/<niche>/Build — reste manuel.md` pour tout ce qui n'est pas faisable par API, avec pour objectif « la liste la plus courte possible ». Cette liste est aujourd'hui alimentée par la réorganisation de sections et les réglages du theme editor — exactement ce qu'un fichier `templates/*.json` posé par API rend inutile.

Objectif : **le code du store existe avant que le store existe.** À l'ouverture du Shopify, une seule pose.

## 2. Décisions d'axe

Quatre arbitrages posés par Raji.

| # | Décision | Alternative écartée et pourquoi |
|---|---|---|
| 2.1 | **Dawn + pack de sections maison** | Thème from scratch : maintenance à vie (évolutions Shopify, a11y, i18n à refaire). Thème premium : code opaque, lourd, payant par store, capitalise zéro. |
| 2.2 | **Le Blueprint devient compilable** — script `_Scripts/blueprint2theme.py` | Écriture à la main du JSON/Liquid : non déterministe, deux passes divergent, aucune garantie de complétude. |
| 2.3 | **Pose via MCP Shopify** (mutation de fichiers de thème) | Shopify CLI `theme push` : créerait un **second chemin d'écriture** vers le store, là où le vault n'en a qu'un. Voir §7.3 pour ce que la CLI garde. |
| 2.4 | **Kit versionné + overlay par niche** | Code jetable par niche : on réécrit les mêmes blocs, rien ne s'accumule — l'inverse du principe d'usine. |

Fait structurant qui découle de 2.1 : **sur Online Store 2.0, la structure d'un store ne s'écrit presque pas en Liquid.** L'ordre des sections d'une page est `templates/<page>.json`. Le branding est `config/settings_data.json`. Le Liquid sur mesure ne sert qu'aux blocs signature de la niche. C'est ce qui rend la compilation possible : le JSON est déterministe.

## 3. Chaîne complète

```
BRIEF NICHE  +  wiki/syntheses/structure-niche-<slug>.md        (#1)
        ↓  étape 4 — cerveau 03
Niches/<niche>/Blueprint store.md          bloc YAML structuré
        ↓  _Scripts/blueprint2theme.py
Niches/<niche>/theme/                      overlay généré
        ↓  étape 6 — mutation de fichiers de thème (MCP)
Dawn frais + overlay, thème NON publié
```

L'overlay se génère à l'étape 4-5, **avant** que le store existe (`Recette build Shopify (MCP)` §6.1 : le store naît à l'étape 6). À l'ouverture du Shopify : une seule pose.

## 4. Le Blueprint devient une source

Le markdown reste lisible pour Raji. Les tables §1 (tokens), §3 (page produit) et §4 (home) sont **doublées** d'un bloc YAML — c'est lui que le script lit, et lui qui fait foi.

```yaml
tokens:
  dominante:   "#EFE9E1"   # 60 %
  secondaire:  "#2A2A2A"   # 30 %
  accent:      "#B4552D"   # 10 % — CTA uniquement
  texte:       "#1A1A1A"
  typo_titres: { famille: "…", graisse: 600 }
  typo_corps:  { famille: "…", base: 16 }
  spacing_base: 8
  radius: 8
  ombres: subtile

pages:
  product:
    - id: BP-PDP-01
      section: main-product
      source: dawn                       # dawn | kit | custom
      brief_applique: "angle + offre.prix"
      source_structure: "fiche-niche 7/9 (78 %)"
      settings: { … }
    - id: BP-PDP-05
      section: bloc-guide-tailles
      source: kit
      brief_applique: "persona.objections — taille"
      source_structure: "fiche-niche 8/9 (89 %) — bloc signature"
      blocks:
        - { type: ligne, settings: { taille: "M", tour_poitrine: "92" } }
  index:   [ … ]
  collection: [ … ]
```

`brief_applique` et `source_structure` sont les deux champs posés par #1 (§7.4 de sa spec). Le compilateur les rend **opposables** : sans eux, rien ne sort.

## 5. Les quatre sorties

| Sortie | Contenu | Source |
|---|---|---|
| `config/settings_data.json` | tokens mappés sur les settings **natifs Dawn** (color schemes, typo, radius bouton, largeur de page) | `tokens:` |
| `snippets/brand-tokens.liquid` | custom properties CSS pour ce que Dawn n'expose pas (échelle d'espacement, niveaux d'ombre, tokens sémantiques) | `tokens:` |
| `templates/*.json` | ordre + settings + blocks des sections, par type de page | `pages:` |
| `sections/*.liquid` | copiés depuis `_Themes/kit/sections/` pour chaque `source: kit` | `pages:` |

### 5.1 Répartition tokens — la règle

**Ce que Dawn expose passe par `settings_data.json`.** Raison : le theme editor reste vrai. Un `settings_data.json` neutre et un snippet qui pilote tout ferait de l'admin Shopify un menteur — changer une couleur dans l'éditeur n'aurait aucun effet, piège garanti à la première retouche manuelle.

**Le reste passe par `brand-tokens.liquid`**, conformément à `Code_Theme_Liquid.md` §6 : `{% stylesheet %}` pour le statique, `{% style %}` pour ce qui dépend d'un réglage (le Liquid ne s'interprète pas dans `{% stylesheet %}` — piège n°5 du §3 de ce même fichier).

Point de vérité unique en amont : le bloc `tokens:` du Blueprint. Aucune couleur ne se décide ailleurs.

## 6. Les gates deviennent exécutables

Le compilateur **refuse de produire** et sort en erreur. C'est le cœur de valeur du sous-système : des règles aujourd'hui déclaratives deviennent mécaniques.

| Règle refusée | Origine de la règle | Aujourd'hui |
|---|---|---|
| Section sans `brief_applique` | `design.md` §1 (« une section sans justification saute ») et §5.2 | déclarative — dépend de la vigilance de session |
| `source: kit` pointant une section absente du kit | intégrité du build | découverte au moment de la pose |
| Contraste accent/dominante < 4.5:1 | `design.md` §3.b.3 · `Code_Theme_Liquid.md` §8 | vérifiée à l'œil ou au SHIP GATE |
| Plus d'une couleur d'accent | `design.md` §3.b.3 et §5.6 | déclarative |
| Section reprenant un pattern `interdit` de la fiche de niche | gate HALAL, `04_Conformité HALAL` | n'existe pas encore (#1 le crée) |
| Chaîne visible codée en dur dans un bloc du kit | `Code_Theme_Liquid.md` §9 et §12 | Theme Check l'attrape, après coup |

Les cinq premières règles sont vérifiables sur le Blueprint seul, sans réseau. Chacune a son cas de test.

**Le veto HALAL passe donc dans le code.** Un pattern à 100 % de fréquence mais marqué `interdit` par la fiche de niche (faux compteur, fausse rareté, faux avis) ne peut plus atteindre le store, même par inattention.

## 7. `_Themes/kit/` — le capital réutilisable

```
_Themes/kit/
  sections/        blocs signature réutilisables — s'accumulent niche après niche
  snippets/        brand-tokens.liquid (gabarit)
  config/          fragment settings_schema.json
  locales/         fr.schema.json — labels des schemas du kit
  CONVENTIONS.md   contrat du kit (pointe vers Code_Theme_Liquid.md, ne le duplique pas)
  tests/           fixtures + attendus
```

Le kit ne porte **aucune structure de référence** — celles-ci vivent dans `wiki/syntheses/`, par niche (décision #1 §2.1). Le kit ne porte que des **briques**.

### 7.1 Contenu d'un bloc signature

Chaque bloc est une section Liquid paramétrée par son propre `{% schema %}`, avec des `blocks` répétables. Le contenu vient du `templates/*.json` généré, et reste **éditable dans le theme editor** ensuite.

Écarté : les metaobjects (plus propres à l'échelle, mais des définitions à créer par store avant tout rendu) et le contenu en dur (rien d'éditable sans repasser par le code, et le bloc ne capitalise pas puisqu'il est lié à une niche).

### 7.2 Budget JS

Règle : **tout bloc se tente d'abord sans JS** — `<details>/<summary>`, CSS grid, `:target`, formulaire natif. C'est déjà le réflexe de `Code_Theme_Liquid.md` §8 (« HTML sémantique d'abord, ARIA seulement quand le natif ne suffit pas »).

JS vanilla autorisé seulement quand l'interaction l'exige réellement (calculateur, filtre, sélecteur) :

| Contrainte | Budget |
|---|---|
| JS ajouté par bloc signature | ≤ **3 Ko** min+gz |
| Librairie externe | **0** — cohérent avec `Code_Theme_Liquid.md` §7 (« zéro dépendance ») |
| Web component | forme imposée, `{% javascript %}` dans le fichier de la section |

Un bloc sans JS est le défaut ; le JS est l'exception, et elle s'écrit dans `CONVENTIONS.md`.

### 7.3 Outillage : ce qui écrit, ce qui lit

`Code_Theme_Liquid.md` §10bis prescrit déjà l'ordre officiel : **REPL → `theme dev` → Theme Check → relecture §4 → SHIP GATE**. La décision 2.3 ne le contredit pas, elle le précise :

| Outil | Rôle | Écrit vers le store ? |
|---|---|---|
| Shopify CLI — REPL, `theme dev` | construire et itérer sur le **kit**, en local | non (dev store / lecture) |
| **Theme Check** | linter, avant toute relecture humaine | **non** — lecture seule |
| **MCP Shopify** | **poser** l'overlay sur le store de la niche | **oui — chemin unique** |

Il n'y a donc qu'un seul chemin d'écriture vers un store de production, et le linter reste disponible.

## 8. Pose à l'étape 6

Insertion dans `Recette build Shopify (MCP)`, entre 6.2 (ciblage) et 6.3 (produits) :

1. `switch-shop` → `get-shop-info`, correspondance exacte avec le DASHBOARD (règle 6.2 inchangée, elle est bloquante).
2. Dupliquer Dawn en thème **non publié**.
3. Poser l'overlay `Niches/<niche>/theme/` par mutation de fichiers de thème.
4. Aperçu + screenshots `playwright-cli` **à 375 px** (mobile-first, `design.md` §3.b).
5. Le thème reste **non publié** jusqu'à l'étape 8, exactement comme les produits restent `DRAFT` (§6.9).

> **Règle de schéma, non négociable.** `Recette build Shopify (MCP)` §6.5 : *« jamais deviner un schéma GraphQL »*. La mutation exacte d'écriture de fichiers de thème, ses arguments et ses `userErrors` se vérifient à l'implémentation via `search_docs_chunks` → `graphql_schema` → `validate_graphql_codeblocks`, jamais depuis cette spec ni de mémoire.

### 8.1 Effet sur `Build — reste manuel.md`

Le §6.6 actuel alimente ce fichier avec la réorganisation de sections et les réglages du theme editor. Poser `templates/*.json` et `config/settings_data.json` par API vide cette catégorie. Objectif mesurable : **la liste manuelle ne contient plus que ce qui n'est pas exposé par l'API du tout** (activations de paiement, etc.).

## 9. TDD

`_Scripts/blueprint2theme.py` est dans `_Scripts/` → **tests d'abord**, pré-vol §1 de `CLAUDE.md`, skill `superpowers:test-driven-development`.

| Famille de tests | Contenu |
|---|---|
| Compilation nominale | Blueprint minimal → `templates/product.json` attendu, octet pour octet |
| Tokens | bloc `tokens:` → `settings_data.json` + `brand-tokens.liquid` attendus |
| Une classe par règle de refus | 6 cas du §6, chacun doit lever et nommer la section fautive |
| Kit | `source: kit` copie le bon fichier ; section absente → erreur |
| Idempotence | recompiler deux fois produit un output identique |

Fixtures dans `_Themes/kit/tests/`.

## 10. L'expertise Liquid — où elle se dépose

`Code_Theme_Liquid.md` est déjà un fichier de doctrine dense : §3 les huit pièges du moteur, §4 la forme physique des interdits HALAL en code, §6 tokens → CSS, §7 budget, §8 a11y opposable, §10bis outillage officiel, §12 DoD.

Il ne se réécrit pas. Il **s'étend** de ce que ce sous-système introduit :

| Ajout | Contenu |
|---|---|
| Nouveau § — Contrat du kit | ce qu'est un bloc signature, forme de son `{% schema %}`, blocks répétables, budget JS 3 Ko, nommage `bloc-<slug>.liquid` |
| Nouveau § — Ce qui est compilé vs écrit à la main | JSON généré (jamais édité à la main : la source est le Blueprint) vs `.liquid` du kit (écrit à la main, versionné, testé) |
| §6 étendu | rôle de `brand-tokens.liquid` et frontière avec les settings natifs Dawn |
| §12 DoD étendu | les règles du §6 de cette spec sont vérifiées par le compilateur, pas par relecture |

C'est ça, « devenir expert » de façon durable : pas une session qui sait, un fichier qui tient — plus un kit qui accumule les blocs.

## 11. Fichiers

### Nouveaux

| Fichier | Rôle |
|---|---|
| `_Themes/kit/**` | sections, snippet tokens, config, locales, `CONVENTIONS.md`, `tests/` |
| `_Scripts/blueprint2theme.py` | le compilateur |
| `_Scripts/tests/test_blueprint2theme.py` | suite TDD |

### Modifiés

| Fichier | Modification |
|---|---|
| `03_.../Blueprint store (template).md` | bloc YAML compilable doublant §1, §3, §4 |
| `03_.../Configuration_Shopify/Code_Theme_Liquid.md` | extensions du §10 ci-dessus |
| `03_.../design.md` | §3.g : « mapping Shopify » devient « compilation » |
| `03_.../Configuration_Shopify/Recette build Shopify (MCP)` | nouveau 6.2-bis (pose du thème), §6.6 réduit, §8.1 sur `Build — reste manuel.md` |
| `📖 PLAYBOOK.md` | étape 6 : compiler puis poser |
| `00_CERVEAU_MERE/00_Orchestrateur.md` | route étape 6 mise à jour |
| `.gitignore` | `Niches/*/theme/` — overlay régénérable, la source est le Blueprint |

## 12. Definition of done

- [ ] `_Themes/kit/` existe, versionné, avec au moins un bloc signature réel et son test.
- [ ] `blueprint2theme.py` compile un Blueprint de fixture en 4 sorties conformes.
- [ ] Les **6 règles de refus** du §6 lèvent chacune, avec le nom de la section fautive dans le message.
- [ ] Recompiler deux fois produit un output identique (idempotence).
- [ ] Theme Check passe sur le kit, zéro avertissement non traité (`Code_Theme_Liquid.md` §12).
- [ ] La mutation de pose est vérifiée par `search_docs_chunks` → `graphql_schema` → `validate_graphql_codeblocks` avant tout appel réel.
- [ ] `Code_Theme_Liquid.md` porte le contrat du kit et la frontière compilé / écrit à la main.
- [ ] `Recette build Shopify (MCP)` porte 6.2-bis ; le thème posé reste **non publié**.
- [ ] `Build — reste manuel.md` ne contient plus de réorganisation de sections ni de réglage de theme editor.
- [ ] Git checkpoint.

## 13. Hors périmètre

- La structure elle-même : elle vient de #1. #2 compile ce qu'on lui donne.
- La copy : elle reste produite par le cerveau 02 à l'étape 5 et injectée au build. Le compilateur pose des structures et des réglages, pas des textes de vente.
- Les images : `design.md` §3.f et nanobanana, inchangés.
- Le checkout et les extensions de checkout.
- Les notification templates (`Code_Theme_Liquid.md` §4bis) : ils restent une relecture manuelle. Un thème compilé ne les touche pas, et c'est précisément le point aveugle que ce §4bis signale — ne pas laisser croire que la compilation le couvre.
