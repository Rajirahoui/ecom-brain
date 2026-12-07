---
type: methode
title: Recette maquette store (Assistant) : 5 pages en HTML, vérifiées puis capturées
updated: 2026-12-07
tags: [ecom, design, maquette, cortex, recette]
---

# 🖼️ Recette maquette store (Assistant)

> Suivie par la tâche Mac de Cortex qui dessine la maquette d'un store (étape 4 du `📖 PLAYBOOK`). Une niche, une version `v<N>`, cinq pages en HTML, chacune en vue ordinateur et téléphone, puis dix captures webp. Hub : [[TECHNIQUE]].
> Amont : BRIEF NICHE validé. Aval : section « Depuis une maquette validée » de [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]].

## 0. Arrêts (avant d'écrire quoi que ce soit)

- Le dossier `Niches/<niche>/maquette/v<N>/` existe déjà : on s'arrête et on le dit. Une version écrite n'est jamais écrasée.
- `Niches/<niche>/BRIEF NICHE.md` manque : on s'arrête et on le dit.

## 1. Entrées

| Entrée | Où | Sert à |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` : § 0 marque et voix, `direction_art`, offre | nom, voix, couleurs, ambiance, prix |
| Design tokens | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] | couleurs, typo, espacements, rayons |
| Blueprint | `Niches/<niche>/Blueprint store.md` § 2 à 5 et 7 (pages, produit, home, collections, plan images) ; absent : voir ci-dessous | l'ordre des sections de chaque page |

**Blueprint absent** (aucune niche n'en a encore) : pas d'arrêt. Dériver les pages de [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] § 2 à 5 et 7, remplies avec le BRIEF. Ne rien écrire dans un fichier Blueprint, et dire dans le résumé final qu'on a travaillé depuis le gabarit.

Si un correctif de Raji est donné dans la consigne : partir de `Niches/<niche>/maquette/v<base>/`, le copier dans le nouveau dossier, ne pas y toucher.

## 2. Fichiers

La version est une **toile** au format Claude Design (spec maquette vivante du 30/11, § 5.1) : `canvas.json` (v3 : `boards` avec `title`, `w`, `h` par planche, `order`, `notes` de `kind: "title1"` pour les titres de rangées) et un `.dc.html` par planche. Autant de planches que le store en demande, **60 au plus**. Cortex l'affiche en toile vivante, et elle s'ouvre telle quelle dans Claude Design.

Planches exigées (noms de fichiers exacts, le vérificateur les cherche) :
- les 5 pages en ordinateur (`w` 1440) et en téléphone (`w` 390), tableau ci-dessous ;
- composants : `MenuOuvert.dc.html`, `TiroirPanier.dc.html` ;
- pages légales : `Cgv.dc.html`, `MentionsLegales.dc.html`, `Confidentialite.dc.html`, `Retractation.dc.html`.

Le reste suit le store : `Faq.dc.html`, `Livraison.dc.html`, `APropos.dc.html`, `GuideTailles.dc.html`… Les rangées de `notes` : « Pages, ordinateur », « Téléphone 390 », « Composants », « Pages légales ».

Modèle de page : `Niches/doudou-peluche/build-theme/maquette-v2/` (une page et sa page `Mobile`).

| Page | Ordinateur | Téléphone |
|---|---|---|
| accueil | `Accueil.dc.html` | `AccueilMobile.dc.html` |
| collection | `Collection.dc.html` | `CollectionMobile.dc.html` |
| produit | `Produit.dc.html` | `ProduitMobile.dc.html` |
| panier | `Panier.dc.html` | `PanierMobile.dc.html` |
| contenu | `Contenu.dc.html` | `ContenuMobile.dc.html` |

- La page `Mobile` copie le modèle `AccueilV2Mobile.dc.html` à l'identique : `<script src="./support.js">`, `<helmet><style>body{margin:0}</style></helmet>`, un `<div>` contenant `<dc-import name="Accueil" hint-size="100%,<hauteur>px">`, puis le bloc `<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":390,"height":<hauteur>}}'>` avec son stub `class Component extends DCLogic { renderVals() { return {}; } }`. Elle ne duplique pas le contenu : la mise en page mobile vient des `@media` de la page. `<hauteur>` : la hauteur rendue de la page ordinateur, ou une grande valeur ; `capturer` mesure lui-même la vraie hauteur.
- Le runtime (`support.js`) est copié par `maquette_store.py` lui-même : ne rien copier à la main.
- Trafic mobile à 80 % : dessiner le téléphone avec le même soin que l'ordinateur (390 px).

**Contrats de planche** (le vérificateur refuse une planche qui ne les tient pas ; Cortex s'en sert pour les onglets Sections et Marque) :
- **Sections** : chaque section de premier niveau des 5 pages ordinateur porte `data-section="<id>"` (`[a-z0-9-]{1,40}`, unique dans la planche) et `data-section-nom="<libellé court>"`. Jamais une section dans une autre. Les pages `Mobile` n'ont rien à porter.
- **Marque** : toute planche hors `Mobile` déclare dans `<helmet><style>`, sur `:root`, les 7 variables `--cx-fond`, `--cx-texte`, `--cx-bouton`, `--cx-accent`, `--cx-police-titre`, `--cx-police-texte`, `--cx-rayon`, et s'en sert (`var(--cx-…)`).
  - Les valeurs de départ viennent du BRIEF (§ direction artistique) quand il en porte, une ligne `--cx-nom: valeur` chacune.
  - Les polices sont prises parmi `DM Sans`, `Work Sans`, `Jost`, `Lora`, `Playfair Display`, `Cormorant`, chargées par un `<link>` Google Fonts dans `<helmet>`. Le thème les reprend depuis la bibliothèque de polices Shopify.
- Une section ajoutée depuis le catalogue ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue)]]) se dessine neuve pour la niche, avec son BRIEF et ses variables.

## 3. Contenu

- **Photos produit** : d'abord `Niches/<niche>/assets/`. Sinon les télécharger depuis la fiche fournisseur citée par le BRIEF ou par `00_CERVEAU_MERE/02_Catalogue_Produits`, puis les ranger dans `Niches/<niche>/assets/`. Chaque photo est regardée avant usage. Les photos utilisées sont copiées dans `Niches/<niche>/maquette/v<N>/img/` et référencées `img/<fichier>` : chaque version est autonome. Jamais d'URL `/_blob/`, jamais de hauteur en `vh` (le capteur mesure la page elle-même). Une photo montrant une femme est écartée (veto HALAL, `00_CERVEAU_MERE/04_Conformité HALAL` § 5).
- **Ambiance** : aucune image générée dans la maquette. Chaque emplacement d'ambiance est un cadre à aplat qui décrit sa future image : sujet, cadrage, intention. Les images sont produites au build, par [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)]].
- **Copy** : tirée du BRIEF. Aucun chiffre, avis ni urgence inventés. Règles anti-IA : pas de tiret cadratin, une puce = une ligne, aucun texte de remplissage.
- **Couleurs et typo** : les tokens du store, pas des valeurs inventées en route.

## 4. Fin de tâche (toujours depuis la racine du vault)

1. `python3 _Scripts/maquette_store.py verifier Niches/<niche>/maquette/v<N>/` : corriger jusqu'à zéro faute (planches exigées, planches listées présentes, 60 au plus, textes).
2. `python3 _Scripts/maquette_store.py controler Niches/<niche>/maquette/v<N>/` écrit `controles.json` (§ 6). Puis juger, sans rien corriger de ce qu'on relève (Raji choisit) :
   - HALAL : chaque image de `img/` regardée, aucune femme ; transparence sur commande dite sur Produit ou Livraison ;
   - Brand : nom, voix et promesse du BRIEF § 0 ;
   - CRO : la checklist § 2 du SHIP GATE (`00_CERVEAU_MERE/05_SHIP GATE`), page par page, téléphone d'abord.

   Ajouter ses fautes `j1`, `j2`… dans `controles.json`, passer `fait` à `true` sur ces trois portes, relancer `controler` jusqu'à zéro refus, puis copier `controles.json` dans `$CORTEX_RELAIS_SORTIE/toile/`.
3. `python3 _Scripts/maquette_store.py capturer Niches/<niche>/maquette/v<N>/ --sortie "$CORTEX_RELAIS_SORTIE"` : écrit `<Planche>.webp` pour chaque planche de la toile, plus les 10 captures historiques `<page>-ordinateur.webp` et `<page>-telephone.webp`.
4. Copier aussi dans `$CORTEX_RELAIS_SORTIE` toute la version : `canvas.json`, chaque `.dc.html` et `img/` (jamais `support.js`, Cortex sert le sien). Cortex affiche ainsi la toile vivante.
5. Compter les captures (une par planche, plus les 10) avant de finir.

Le vérificateur signale une faute qu'on ne sait pas corriger : s'arrêter et dire pourquoi, sans livrer de captures.

## 5. Variantes d'une section

Tâche `variantes` de Cortex : trois partis pris d'une seule section, pour que Raji en choisisse un.

- Entrées (dans la consigne) : niche, version `v<N>`, planche, section `<id>` et son nom.
- Dessiner A, B et C : trois partis pris différents de cette seule section (disposition, hiérarchie, image), même BRIEF, mêmes variables `--cx-*`, mêmes règles de contenu (§ 3).
- Chaque planche est autonome : `support.js`, `<helmet>` avec ses variables, une seule section `data-section="<id>"`. Plus un `canvas.json` v3 qui ne liste que `A.dc.html`, `B.dc.html` et `C.dc.html`.
- Dossier : `Niches/<niche>/maquette/v<N>/variantes/<id>/`.
- Fin de tâche, depuis la racine du vault :
  1. `python3 _Scripts/maquette_store.py verifier <dossier> --variantes <id>` jusqu'à zéro faute ;
  2. `python3 _Scripts/maquette_store.py capturer <dossier> --sortie "$CORTEX_RELAIS_SORTIE/toile" --variantes <id>` ;
  3. copier `A.dc.html`, `B.dc.html` et `C.dc.html` dans `$CORTEX_RELAIS_SORTIE/toile/` (le relais ne remonte à Cortex que ce dossier) ;
  4. compter les 3 captures `A.webp`, `B.webp`, `C.webp` avant de finir.

## 6. Contrôles

`controles.json`, un par version, écrit par `controler` et lu par Cortex (onglet Contrôles) :

```json
{ "version": 3,
  "portes": {
    "halal": { "fait": false, "fautes": [ { "id": "m1", "regle": "fausse rareté", "planche": "Produit.dc.html", "cible": "body > x-dc:nth-of-type(1) > section:nth-of-type(2) > p:nth-of-type(1)", "texte": "« Plus que 3 en stock »" } ] },
    "brand": { "fait": false, "fautes": [] },
    "cro":   { "fait": false, "fautes": [] },
    "seo":   { "fait": true,  "fautes": [] } } }
```

- `version` vient du nom du dossier `v<N>`.
- Les fautes `m<k>` sont mesurées : recalculées à chaque passage, dans l'ordre des planches du canvas puis du document.
- Les fautes `j<k>` sont jugées : `controler` les garde, avec le `fait` de halal, brand et cro.
- Sans `controles.json` lisible, ces trois `fait` valent `false` ; `seo.fait` vaut toujours `true`.
- Une faute jugée : clés `id`, `regle`, `planche`, `cible`, `texte` ; id `j1` à `j999`, unique dans sa porte ; `regle` de 1 à 80 caractères ; `planche` du canvas ; `cible` nulle ou chemin `body > <balise>:nth-of-type(<rang>)…` ; `texte` de 1 à 300 caractères.
- Refus : `controles.json` illisible, une faute jugée hors schéma, plus de 100 fautes dans une porte.
- Planches lues : celles du canvas, sauf `*Mobile.dc.html` (elles importent leur page ordinateur).
- HALAL mesuré : avis ou note chiffrée, fausse rareté, fausse urgence, avis clients (`_Scripts/regles_copy.py`), délai de plus de 30 jours. Les images et la transparence sur commande sont jugées.
- SEO mesuré sur les pages (pas MenuOuvert ni TiroirPanier) : un seul H1, H1 de 10 à 70 caractères, `alt` sur chaque image (toute planche), intro de 20 mots au moins sur `Collection.dc.html`.
- La Perf n'est pas ici : elle se mesure après le code, dans `perf.json` (`Configuration_Shopify/Recette build Shopify (MCP)`, « Perf après le code »).
