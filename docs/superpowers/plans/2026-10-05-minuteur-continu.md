# Minuteur d'offre en continu, plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** une offre court en permanence sur chateliers.com avec un minuteur qui dit vrai, sans qu'aucune machine ne doive la reposer.

**Architecture:** un calendrier de fenêtres de 48 h, posé d'un coup pour 30 jours. Chaque fenêtre a sa remise automatique Shopify, programmée avec les mêmes dates de début et de fin : c'est Shopify qui l'allume et l'éteint. Le métachamp boutique `offre.calendrier` porte les fenêtres, et le thème choisit celle qui court par un snippet unique, `ch-offre-index`. Sans fenêtre en cours, le thème retombe sur `offre.courante`, la pose à la main, qui garde son usage.

**Tech Stack:** Python 3 (`shopify.py`), pytest et python-liquid par `uv run --no-project --with pytest --with python-liquid python -m pytest`, Liquid, JS vanilla, API Storefront pour la preuve au panier.

**Spec:** pas de spec séparée. Décision de Raji du 2026-10-05 : alternance « 20 € dès 200 € » puis « 10 € dès 120 € », 48 h chacune, 30 jours programmés chez Shopify. Cause du chantier au `📜 Journal sessions`, entrée du 2026-10-05. Moteur existant : `Niches/arbre-a-chat/Plan — moteur d'offres (2026-09-30)`, tâche 11 étape 5, jamais faite.

Toutes les commandes se lancent depuis `Niches/arbre-a-chat/build-theme/`.

## Global Constraints

- **Zéro tiret cadratin** dans tout fichier écrit. `grep -c '—' <fichier>` rend 0 sur chaque fichier créé.
- **Gate HALAL, veto absolu : aucune offre ne se succède à elle-même.** Un compteur qui repart sur la même offre est une fausse urgence. `calendrier.py` refuse de poser deux fenêtres voisines de même clé, et le harnais le contrôle sur l'état réel.
- **L'échéance déjà annoncée est tenue.** L'offre en cours (20 € dès 200 €, fin le 07/10 à 09 h 43) devient la première fenêtre telle quelle : ni prolongée, ni raccourcie.
- **Le minuteur lit la date de fin de la remise réelle**, à 60 s près. Une fenêtre sans remise, ou une remise sans fenêtre, est un échec du harnais.
- **Plancher de marge ×2** contrôlé sur chaque offre de l'alternance avant la pose (`viabilite_panier`).
- **Aucun barré dans la rotation.** Le calendrier ne marque aucun produit au registre (`barre.py`) : le barré reste réservé à une pose à la main.
- **Cible des pushes : un thème dupliqué.** Publication sur GO explicite de Raji.
- **Ne jamais régénérer une section** : on tire du thème, on patche par script idempotent, on repousse.
- `themeDuplicate` est asynchrone, `theme.files` plafonne à 250, un push peut rester invisible jusqu'au second push, un aperçu se lit avec un bocal à cookies et en contrôlant `Shopify.theme.id`.

## Review Focus

1. **Le passage à l'heure d'hiver du 25/10.** Les fenêtres durent 48 h réelles : après le 25/10 le changement tombe à 08 h 43, et chaque date porte le bon décalage (`+01:00`). Test tâche 1.
2. **Une fenêtre passée et une fenêtre à venir entourent celle qui court.** Le thème doit rendre celle du milieu, jamais la première de la liste. Test tâche 4 (python-liquid).
3. **Aucune fenêtre ne court** (calendrier épuisé ou absent). Le thème retombe sur `offre.courante`, et si elle est morte aussi il ne rend ni minuteur ni texte. Test tâche 4.
4. **Une pose à la main pendant qu'un calendrier court.** `offres.py appliquer` retire toutes les remises `CH-OFFRE-*` : il effacerait les remises programmées et laisserait le calendrier annoncer des offres sans remise. Il doit refuser. Test tâche 3.
5. **La création d'une remise échoue au milieu de la série.** Rien n'est annoncé : les remises créées dans ce lancement sont retirées et le métachamp n'est pas écrit. Test tâche 1 (fonction pure `a_creer` et `a_retirer`), comportement relu tâche 5.

---

## Fichiers

| Fichier | Rôle |
|---|---|
| `calendrier.py` (nouveau) | planifie les fenêtres, pose et retire remises et métachamp, contrôle l'état |
| `test_calendrier.py` (nouveau) | fonctions pures du calendrier |
| `verif_offres.py` | `--api` contrôle le calendrier s'il existe ; mode page lit l'offre que le thème doit afficher ; `--theme <id>` pour un aperçu |
| `offres.py` | `appliquer` refuse quand un calendrier court |
| `snippets/ch-offre-index.liquid` (nouveau) | rend l'indice de la fenêtre en cours, seul endroit où la sélection est écrite |
| `poser_calendrier_theme.py` (nouveau) | patch idempotent des cinq lecteurs de l'offre |
| `test_calendrier_theme.py` (nouveau) | rendu réel des snippets par python-liquid |
| `snippets/ch-minuteur.liquid`, `ch-badge-offre.liquid`, `ch-prix-offre.liquid`, `ch-formules.liquid`, `sections/ch-header.liquid` | lisent l'offre par l'indice |

## Format du métachamp `offre.calendrier` (json)

```json
{"pose_le": "2026-10-05T10:30:00+02:00",
 "fenetres": [
  {"cle": "vingt-des-deux-cents", "titre": "20 € de remise dès 200 € d'achat",
   "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT", "bandeau_court": "20 € DÈS 200 €",
   "badge": "20 € DE REMISE", "cible": "tout", "montant": 20, "seuil": 200,
   "debut": "2026-10-05T09:43:29+02:00", "fin": "2026-10-07T09:43:00+02:00"}]}
```

Une fenêtre est `offres.valeur_metachamp(offre, fin)` plus `debut` : les lecteurs du thème y trouvent exactement les champs qu'ils lisent déjà dans `offre.courante`.

---

### Tâche 1 : `calendrier.py`, fonctions pures

**Files:** Create `calendrier.py`, `test_calendrier.py`.

**Interfaces (produit) :**
- `ALTERNANCE = ["vingt-des-deux-cents", "dix-des-cent-vingt"]`, `HEURES = 48`, `JOURS = 30`
- `planifier(en_cours, maintenant, cles=ALTERNANCE, heures=HEURES, jours=JOURS) -> list[dict]` : `en_cours` est une fenêtre (dict avec `cle`, `debut`, `fin`) ou `None`. Elle reste première telle quelle, la suite part de sa fin avec la clé suivante de l'alternance. Sans elle, la première fenêtre part de `maintenant` à la minute. On ajoute des fenêtres jusqu'à couvrir `maintenant + jours`. Dates en heure de Paris avec décalage.
- `fenetre_en_cours(fenetres, maintenant) -> dict | None` : `debut <= maintenant < fin`.
- `court_encore(cal, maintenant) -> bool` : une fenêtre finit après `maintenant`.
- `titre_remise(fenetre) -> str` : `CH-OFFRE-<cle>-<AAAAMMJJ du début>`.
- `correspond(fenetre, remise) -> bool` : mêmes début et fin à 60 s, même montant, même seuil. `remise` : `{"id","title","status","startsAt","endsAt","montant","seuil"}`.
- `a_creer(fenetres, remises, maintenant) -> list[dict]` : fenêtres non finies sans remise correspondante.
- `a_retirer(fenetres, remises) -> list[dict]` : remises `SCHEDULED` qui ne correspondent à aucune fenêtre. Jamais une remise `ACTIVE`.
- `controles(cal, remises, maintenant) -> iterable[(str, bool)]` : au moins une fenêtre ; fenêtres qui se suivent sans trou ni chevauchement ; aucune offre ne se succède à elle-même ; chaque date porte un décalage ; chaque fenêtre non finie a sa remise ; aucune remise `ACTIVE` ou `SCHEDULED` hors calendrier ; une fenêtre court en ce moment.

- [x] **Étape 1 : tests rouges** dans `test_calendrier.py` : alternance stricte ; `en_cours` gardée telle quelle et suite collée à sa fin ; couverture de 30 jours ; 48 h réelles et `+01:00` après le 25/10 ; `fenetre_en_cours` sur passée, courante, future ; `a_creer` ignore la fenêtre déjà servie par une remise et les fenêtres finies ; `a_retirer` ne rend jamais une `ACTIVE` ; `controles` rouge sur deux clés voisines identiques, sur un trou, sur une fenêtre sans remise, sur une remise orpheline.
- [x] **Étape 2 :** `uv run --no-project --with pytest python -m pytest test_calendrier.py -q` échoue sur l'import.
- [x] **Étape 3 :** écrire les fonctions.
- [x] **Étape 4 :** vert.

### Tâche 2 : `calendrier.py`, lecture et écriture chez Shopify

**Interfaces (produit) :**
- `lire() -> dict | None` : le métachamp `offre.calendrier`.
- `remises_offre() -> list[dict]` : les `DiscountAutomaticBasic` de préfixe `CH-OFFRE-`, au format de `correspond`.
- `poser(sec=True)` : contrôle du plancher sur chaque clé, refus si une offre casse ×2 ; fenêtre en cours prise au calendrier, sinon à `offre.courante` si elle vit (début lu sur la remise active) ; à blanc par défaut ; avec `--ecrire` retire les programmées périmées, crée les manquantes, et **si une création échoue retire celles de ce lancement et n'écrit pas le métachamp** ; écrit le métachamp ; relance `controles`.
- `retirer(sec=True)` : retire les remises `SCHEDULED`, recopie la fenêtre en cours dans `offre.courante`, supprime le métachamp par `metafieldsDelete`.
- CLI : `python3 calendrier.py etat | poser [--ecrire] | retirer [--ecrire]`. `etat` sort en 1 s'il reste moins de 7 jours ou si un contrôle échoue.

- [x] **Étape 1 :** écrire, lancer `python3 calendrier.py poser` à blanc, lire la liste des fenêtres et des remises à créer.

### Tâche 3 : `offres.py appliquer` refuse quand un calendrier court

- [x] **Étape 1 : test rouge** dans `test_offres.py` : `garde_calendrier(cal, maintenant)` lève `SystemExit` quand une fenêtre finit après `maintenant`, ne dit rien sur `None` ou sur un calendrier épuisé.
- [x] **Étape 2 :** `garde_calendrier` dans `offres.py`, appelée en tête de `appliquer` avant toute lecture d'écriture, à blanc compris.
- [x] **Étape 3 :** vert, et `python3 offres.py appliquer --cle dix-des-cent-vingt --heures 24` refuse une fois le calendrier posé (tâche 5).

### Tâche 4 : le thème lit le calendrier

**Files:** Create `snippets/ch-offre-index.liquid`, `poser_calendrier_theme.py`, `test_calendrier_theme.py`. Modify les cinq lecteurs.

`snippets/ch-offre-index.liquid`, corps :

```liquid
{%- assign ch_now_ts = 'now' | date: '%s' | plus: 0 -%}
{%- for ch_f in shop.metafields.offre.calendrier.value.fenetres -%}
  {%- assign ch_d = ch_f.debut | date: '%s' | plus: 0 -%}
  {%- assign ch_e = ch_f.fin | date: '%s' | plus: 0 -%}
  {%- if ch_d <= ch_now_ts and ch_e > ch_now_ts -%}{{ forloop.index0 }}{%- break -%}{%- endif -%}
{%- endfor -%}
```

Bloc lecteur, qui remplace `{%- assign ch_offre = shop.metafields.offre.courante.value -%}` dans `ch-header`, `ch-minuteur`, `ch-badge-offre`, `ch-prix-offre` :

```liquid
{%- capture ch_i -%}{%- render 'ch-offre-index' -%}{%- endcapture -%}{%- assign ch_i = ch_i | strip -%}
{%- if ch_i != blank -%}{%- assign ch_i = ch_i | plus: 0 -%}{%- assign ch_offre = shop.metafields.offre.calendrier.value.fenetres[ch_i] -%}{%- else -%}{%- assign ch_offre = shop.metafields.offre.courante.value -%}{%- endif -%}
```

`ch-prix-offre` gagne une partie `montant` (le montant en centimes si le produit est barré, sinon rien), et `ch-formules` ligne 200 lit le montant par elle au lieu de lire `offre.courante` : un seul endroit sait quelle offre court.

`ch-header` : le message de l'offre et la pastille de `ch-badge-offre` portent `data-ch-offre`. À l'échéance, le script du bandeau retire tout `[data-ch-offre]` avec le décompte, et la rotation des messages relit la liste à chaque tour. Sans ça une page restée ouverte au changement de fenêtre annonce l'offre d'avant.

- [x] **Étape 1 : tests rouges** `test_calendrier_theme.py` (python-liquid, les vrais fichiers de `snippets/`) : indice 1 quand la fenêtre 0 est passée et la 2 à venir ; rien sans calendrier ; rien quand tout est passé ; `ch-minuteur` rend la fin de la fenêtre en cours ; il retombe sur `offre.courante` vivante quand le calendrier est épuisé ; il ne rend rien quand les deux sont morts ; `ch-badge-offre` rend la pastille de la fenêtre en cours avec `data-ch-offre` ; `ch-prix-offre` partie `montant` rend `2000` sur un produit marqué et rien sinon ; le bloc lecteur est identique au caractère près dans les quatre fichiers.
- [x] **Étape 2 :** écrire le snippet et `poser_calendrier_theme.py` (idempotent, refuse si un motif attendu a changé, `--dry-run`), le lancer sur les fichiers locaux, identiques au thème en ligne (contrôlé le 05/10).
- [x] **Étape 3 :** vert.

### Tâche 5 : poser le calendrier

- [x] **Étape 1 :** `python3 calendrier.py poser --ecrire`.
- [x] **Étape 2 :** `python3 calendrier.py etat` et `python3 verif_offres.py --api` verts. Le thème en ligne, qui ne lit pas encore le calendrier, n'a pas bougé : `python3 verif_offres.py https://chateliers.com/` vert.
- [x] **Étape 3 :** `python3 offres.py appliquer --cle dix-des-cent-vingt --heures 24` refuse.

### Tâche 6 : `verif_offres.py` suit le calendrier

- [x] **Étape 1 : tests rouges** dans `test_offres.py` : `offre_a_afficher(cal, courante, maintenant)` rend la fenêtre en cours, sinon `courante`, sinon `None` ; la page d'un aperçu est refusée quand `Shopify.theme.id` n'est pas celui demandé.
- [x] **Étape 2 :** `--api` lance `calendrier.controles` quand un calendrier existe ; le mode page compare à `offre_a_afficher` ; `--theme <id>` passe par un bocal à cookies et lit l'id servi.
- [x] **Étape 3 :** vert.

### Tâche 7 : thème dupliqué, aperçu

- [x] **Étape 1 :** `python3 dupliquer_theme.py "Minuteur continu 2026-10-05"`, noter l'id.
- [x] **Étape 2 :** pousser `snippets/ch-offre-index.liquid` avec `--creer`, puis les cinq lecteurs, sur l'id. Relire les six fichiers par l'API et les comparer aux locaux.
- [x] **Étape 3 :** `python3 verif_offres.py --theme <id>` sur l'accueil, `le-massif` et `ensemble-mural-chat-5-pieces-bois-clair`.
- [x] **Étape 4 :** Chrome sans tête, profil neuf, sur l'aperçu : minuteur affiché, même date ; puis horloge avancée de trois jours dans la page : minuteur, message de l'offre et pastilles retirés, le bandeau tourne encore sur ses deux messages fixes.
- [x] **Étape 5 :** `python3 empreintes_theme.py --diff <en ligne> <copie>` : seuls les six fichiers diffèrent.

### Tâche 8 : publication, sur GO de Raji

- [x] **Étape 1 :** lister les thèmes `UNPUBLISHED` récents (session parallèle), relancer le diff de l'étape 5.
- [x] **Étape 2 :** `python3 publier_theme.py --publier <id>`.
- [x] **Étape 3 :** harnais sur les trois URL réelles, un panier Storefront au-dessus du seuil, Chrome sans tête sur le site.
- [x] **Étape 4 :** tableau de bord (rituel du 1er du mois : `python3 calendrier.py poser --ecrire`, et après toute passe de prix `python3 calendrier.py etat`), journal, mémoire.

## Retour arrière

1. Republier le thème précédent : `python3 publier_theme.py --publier 201028895103`. Il lit `offre.courante` seule.
2. `python3 calendrier.py retirer --ecrire` : les remises programmées partent, la fenêtre en cours reste annoncée jusqu'à sa fin par `offre.courante`.

## Exécuté le 2026-10-05

Thème `201137324415` publié. Ajouts hors plan, décidés en route : `depuis_courante` dans `calendrier.py` (l'offre posée à la main devient la première fenêtre), pastille conditionnelle sous le seuil (décision de Raji), filtre `date` remplacé dans `test_calendrier_theme.py`.
