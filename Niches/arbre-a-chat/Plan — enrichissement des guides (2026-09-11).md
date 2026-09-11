---
type: plan
niche: "Arbre à chat"
created: 2026-09-11
statut: en cours
tags: [ecom, niche, plan, blog, seo, geo]
---

# Enrichissement des guides : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** poser sur nos guides les éléments SEO et GEO relevés chez harnais-chien-expert.fr, adaptés à la voix Chateliers, sans copier ses fautes ni ses mécaniques mensongères.

**Architecture:** deux étages. Le **thème** porte ce qui vaut pour tout article (schéma auteur, temps de lecture, barre de progression, boutons de résumé IA, encadré auteur, capture d'e-mail, retour en haut, légendes d'images, carte produit injectée par marqueur) : une passe sur `ch-article.liquid`, `ch-schema.liquid`, `theme.liquid` et `assets/chatelier.css`, et les huit articles déjà publiés en profitent sans être réécrits. Le **corps** des deux guides encore programmés reçoit les blocs rédactionnels (réponse rapide, pour qui, en résumé, carte produit, légendes). La carte produit n'est jamais écrite en dur : un marqueur `[[PRODUIT]]` dans le corps est remplacé au rendu par un snippet qui lit l'objet `product`, donc le prix ne dérive jamais.

**Tech Stack:** Liquid (thème Horizon, sections `ch-*`), Admin GraphQL API via `build-theme/shopify.py`, push par `push_sections.py`, aperçu par `apercu_theme.py`, vérification par `verif_conseils.py` et `verif_articles_lot2.py`, captures par `_Scripts/cdp_headless.py`.

**Spec:** `Teardown — harnais-chien-expert.fr, article shiba inu (2026-09-10)` § 4 et § 7. GO de Raji du 2026-09-11 : « on va ajouter tout ce qu'il y a » sur les guides non encore publiés. Deux arbitrages du même jour : **monogramme** pour l'encadré auteur (aucune photo dans Files, emplacement prévu pour plus tard) et **capture d'e-mail** en fin d'article à la place du code promo permanent (aucune remise réelle n'existe, `discountNodes` vide au 11/09).

## Global Constraints

- Zéro tiret cadratin dans tout fichier touché. `grep -c '—'` doit rendre 0.
- Aucun emoji dans les titres ni les puces. Aucun « Guide 2026 ». Voix du BRIEF § 0 : vouvoiement, phrases courtes, aucun superlatif non chiffré.
- Aucun prix écrit en dur dans un corps d'article. Aucun prix barré : `compareAtPrice` est vide sur les six produits relevés le 11/09.
- Un seul lien par cible dans un même bloc. Le produit mis en carte n'est pas re-lié en texte ailleurs dans l'article.
- Les deux guides visés sont **encore programmés** : `demenager-avec-un-chat` (12/09 07:24 UTC) et `chat-court-partout-comme-un-fou` (13/09 15:11 UTC). Les huit autres sont publiés et ne sont pas réécrits dans leur corps.
- Push d'abord sur thème d'aperçu, jamais directement sur MAIN. Snippet avant section, section avant template.
- Diff local contre live avant toute écriture de section.
- Répertoire : `Niches/arbre-a-chat/build-theme/`. Branche : `fiche-produit-socle`.

---

### Task 1 : étendre les deux harnais, rouge d'abord

**Files:**
- Modify: `build-theme/verif_articles_lot2.py`
- Modify: `build-theme/verif_conseils.py`

**Interfaces:**
- Produces: `verif_articles_lot2.py` contrôle en plus, par article du manifeste : bloc `ch-reponse` unique, section « Pour qui est ce guide » avec 3 puces, section « En résumé » avec 3 puces, marqueur `[[PRODUIT]]` présent une fois, `produit_encart` renseigné et non re-lié dans le corps, chaque image dans un `figure` avec `figcaption`.
- Produces: `verif_conseils.py` contrôle en plus, sur le site rendu : `author` du JSON-LD en `Person`, temps de lecture affiché, barre de progression, quatre boutons de résumé IA, encadré auteur, formulaire de capture, carte produit rendue avec le prix de l'objet `product`.

- [ ] **Step 1 : ajouter les contrôles de corps dans `verif_articles_lot2.py`**

Autoriser le marqueur produit dans le contrôle de placeholder (il n'est pas un crochet oublié), puis ajouter les contrôles listés ci-dessus. Le contrôle de doublon de liens doit compter `produit_encart` comme un lien déjà posé.

- [ ] **Step 2 : ajouter les contrôles de rendu dans `verif_conseils.py`**

- [ ] **Step 3 : lancer les deux harnais, ils doivent être rouges**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 verif_articles_lot2.py      # attendu : FAIL sur les 4 (blocs absents)
python3 verif_conseils.py           # attendu : FAIL sur les 7 nouveaux controles
```

- [ ] **Step 4 : commit**

---

### Task 2 : le thème porte les nouveaux blocs

**Files:**
- Create: `build-theme/snippets/ch-encart-produit.liquid`
- Create: `build-theme/snippets/ch-resume-ia.liquid`
- Create: `build-theme/snippets/ch-auteur.liquid`
- Modify: `build-theme/sections/ch-article.liquid`
- Modify: `build-theme/snippets/ch-schema.liquid` (ligne 253)
- Modify: `build-theme/layout/theme.liquid` (ligne 39)
- Modify: `build-theme/assets/chatelier.css`

**Interfaces:**
- Consumes: métachamp `custom.produit_encart` (handle du produit), `article.author`, `article.content`.
- Produces: `{% render 'ch-encart-produit', handle: <handle> %}` rend une carte avec image, pastille, titre lié, contexte, trois bénéfices lus du métachamp fiche, prix de l'objet `product`, bouton. Rien si le handle est vide ou le produit introuvable.
- Produces: `{% render 'ch-resume-ia' %}` rend quatre liens de résumé. `{% render 'ch-auteur' %}` rend l'encadré auteur avec monogramme.

- [ ] **Step 1 : schéma auteur en `Person`, et meta author dynamique**

- [ ] **Step 2 : écrire les trois snippets**

- [ ] **Step 3 : `ch-article.liquid` : temps de lecture, progression, injection du marqueur, auteur, capture, retour en haut**

- [ ] **Step 4 : styles dans `assets/chatelier.css`**

- [ ] **Step 5 : pousser sur un thème d'aperçu et vérifier le rendu**

```bash
python3 apercu_theme.py "Apercu enrichissement 2026-09-11"   # note l'id
python3 push_sections.py --theme=$APERCU snippets/ assets/chatelier.css
python3 push_sections.py --theme=$APERCU sections/ch-article.liquid layout/theme.liquid
python3 verif_conseils.py --theme $APERCU
```

- [ ] **Step 6 : commit**

---

### Task 3 : le corps des deux guides encore programmés

**Files:**
- Modify: `build-theme/articles/demenager-avec-un-chat.html`
- Modify: `build-theme/articles/chat-court-partout-comme-un-fou.html`
- Modify: `build-theme/articles/lot2.json` (champ `produit_encart` par article)
- Create: `build-theme/mettre_a_jour_articles.py`

**Interfaces:**
- Consumes: les snippets de la tâche 2.
- Produces: `python3 mettre_a_jour_articles.py [--dry-run] [--seulement <handle>]` pousse corps, résumé, métachamps et `produit_encart` par `articleUpdate`, en refusant tout article déjà publié sauf `--force`.

- [ ] **Step 1 : ajouter les blocs rédactionnels aux deux corps**

Réponse rapide nommée, marqueur `[[PRODUIT]]` après le premier tiers, `figure` + `figcaption` sur chaque image, section « Pour qui est ce guide » à trois personas, section « En résumé » à trois puces avant la section commerciale.

- [ ] **Step 2 : renseigner `produit_encart` au manifeste**

- [ ] **Step 3 : harnais de corps vert**

```bash
python3 verif_articles_lot2.py    # attendu : les 2 guides vises en PASS
```

- [ ] **Step 4 : écrire `mettre_a_jour_articles.py`, simuler, puis pousser**

- [ ] **Step 5 : vérifier sur l'aperçu, à l'œil et au harnais**

- [ ] **Step 6 : commit**

---

### Task 4 : bascule en ligne, gabarit et journal

**Files:**
- Modify: `Niches/arbre-a-chat/Gabarit — article de blog (base 2026-09-09).md`
- Modify: `Niches/arbre-a-chat/_index.md`
- Modify: `📜 Journal sessions.md`
- Modify: ce plan (`statut: fait`)

- [ ] **Step 1 : harnais complet vert sur l'aperçu**

- [ ] **Step 2 : captures desktop et mobile de l'aperçu, relues**

- [ ] **Step 3 : pousser sur le thème en ligne, vérifier, supprimer l'aperçu**

- [ ] **Step 4 : le gabarit absorbe les nouveaux blocs**

Squelette mis à jour avec réponse rapide, marqueur produit, figure, pour qui, en résumé. Nouvelle ligne de fiche : `custom.produit_encart`. Ce que le thème rend seul complété.

- [ ] **Step 5 : journal, record card, plan clos, commit**
