---
type: template
title: Blueprint store — template (étape 4)
updated: 2026-07-07
tags: [ecom, template, design, blueprint]
---

# 🏗️ Blueprint store — `<niche>`

> Rempli par [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] à l'étape 4 du [[📖 PLAYBOOK]]. Copier dans `Niches/<niche>/Blueprint store.md`.
> Consomme le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] rempli (sections persona, angle, offre, preuve, direction_art) — **chaque section du store cite le champ du BRIEF qui la justifie**. Une section sans justification BRIEF n'existe pas.
> Exécuté ensuite par l'étape 6 via [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]].

```yaml
niche: 
store: 
date: 
brief_source: "[[Niches/<niche>/BRIEF NICHE]]"
statut: en cours | validé
```

---

## 1. Tokens instanciés

Dérivés de [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] + champ `direction_art` du BRIEF. Règle 60-30-10 : dominante / secondaire / accent (l'accent = CTA uniquement).

| Token | Valeur | Justification (BRIEF) |
|---|---|---|
| Couleur dominante (60 %) | `#` | direction_art.palette : |
| Couleur secondaire (30 %) | `#` | direction_art.mood : |
| Couleur accent / CTA (10 %) | `#` | contraste ≥ 4.5:1 sur fond dominant |
| Texte principal | `#` | lisibilité |
| Fond sections alternées | `#` | rythme de scroll |
| Typo titres | (famille + graisse) | direction_art.références : |
| Typo corps | (famille + taille base 16px min) | lisibilité mobile |
| Spacing (échelle) | 8 px base — 8/16/24/40/64 | cohérence sections |
| Radius | (0 / 4 / 8 / 16 px — un seul choix global) | mood : |
| Ombres | (aucune / subtile / marquée — un seul niveau) | mood : |
| Style global | (minimal / éditorial / brut / chaleureux…) | direction_art + anti-références : |

Anti-références du BRIEF respectées : lister ce qu'on s'interdit (ex : néons, compteurs, pop-ups agressifs).

## 2. Architecture pages

| Page | Rôle | Obligatoire |
|---|---|---|
| Home | Prouver la marque + router vers collections/produit héros | oui |
| Page produit ×N | Convertir (une page = un objectif — SHIP GATE CRO) | oui |
| Collection(s) | Landing SEO + navigation catalogue | oui |
| Livraison | Délai ≤ 30 j + transparence sur-commande (GATE HALAL §6) | oui |
| FAQ | Objections du BRIEF (§1) traitées globalement | oui |
| À propos | Confiance : qui vend, pourquoi | oui |
| Contact | SAV joignable (HALAL §7) | oui |
| Mentions légales · CGV · Retours (14 j) · Confidentialité (RGPD) | Légal EU — SHIP GATE Brand | oui |
| (Blog / guide) | Optionnel — seulement si mots-clés SEO du BRIEF le justifient | non |

## 3. Page produit — section par section

Structure de détail : [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)]] (copy la remplit à l'étape 5). Colonne « Champ BRIEF » = **obligatoire**, jamais vide.

| # | Section | Contenu | Champ BRIEF qui la justifie |
|---|---|---|---|
| 1 | Above-the-fold | Galerie + H1 + prix + promesse + CTA (visibles sans scroll mobile) | angle + offre.prix |
| 2 | Badges réassurance | Paiement sécurisé, garantie, délai réel | preuve.j0 |
| 3 | Bénéfices (3-5) | Bénéfice → caractéristique preuve, vocabulaire du persona | persona.désirs + vocabulaire |
| 4 | Preuve réelle | Garantie, démo, transparence (jamais d'avis inventé) | preuve |
| 5 | Objections | Une réponse par objection listée | persona.objections |
| 6 | Description longue | Scannable, specs réelles | persona.douleurs + HALAL §2 |
| 7 | FAQ produit | Longue traîne SEO + objections restantes | seo.questions + objections |
| 8 | Cross-sell | Produits liés de la même collection | offre.bundle |

Adapter/supprimer/ajouter des lignes selon la niche — mais chaque ligne garde sa justification.

## 4. Home — section par section

| # | Section | Contenu | Champ BRIEF qui la justifie |
|---|---|---|---|
| 1 | Hero | Promesse (angle) + visuel produit héros + CTA collection/produit | angle + awareness (niveau Schwartz pilote l'explicite du hero) |
| 2 | Bandeau réassurance | Délai réel · garantie · paiement | preuve.j0 |
| 3 | Produit(s) héros | 1-3 produits, pas un catalogue | offre |
| 4 | Mécanisme / pourquoi nous | Le gros mécanisme expliqué | angle.pourquoi |
| 5 | Preuve | Ce qui crée confiance dans CETTE niche | preuve |
| 6 | Collections | Entrées catalogue | seo.pages_cibles |
| 7 | FAQ courte | Top 3 objections | persona.objections |
| 8 | Footer étendu | Légal + contact + navigation | SHIP GATE Brand |

## 5. Collections

| Collection | Produits | Texte d'intro prévu (2-4 phrases, mots-clés BRIEF) | Mot-clé SEO cible |
|---|---|---|---|
| | | | |

Règle SHIP GATE SEO : collection = page d'atterrissage travaillée, jamais une grille nue.

## 6. Navigation

**Menu principal** (≤ 5 entrées) :
1. Accueil
2. Collection(s)
3. (Produit héros direct — si mono-produit)
4. FAQ / Livraison
5. Contact

**Footer** : collections · livraison · retours · FAQ · à propos · contact · mentions légales · CGV · confidentialité.

Règle CRO : sur la page produit, la navigation ne fuit pas hors du funnel (pas de liens sortants dans le corps de page).

## 7. Plan images

Génération : nanobanana (`gemini_generate_image` / `gemini_edit_image`), partir du **vrai produit fournisseur**. Rappel halal (veto — [[00_CERVEAU_MERE/04_Conformité HALAL]] §5) : **zéro visage d'homme visible · aucune femme dans le cadre · produit fidèle, jamais déformé, zéro caractéristique visuelle inventée**.

| Produit | Nb visuels | Mise en scène | Consignes nanobanana (prompt/edit) | Check halal |
|---|---|---|---|---|
| | 5-8 | (fond studio / décor intérieur / porté cropé / détail matière / échelle) | | ⬜ |

Minimum par produit : 1 packshot propre · 1 contexte d'usage · 1 détail matière/finition · 1 échelle/dimensions. Cohérence inter-produits (même lumière, même style) = SHIP GATE Brand.

## 8. Mapping Shopify

Comment chaque bloc du blueprint se pose dans Shopify (exécution : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]]).

| Bloc blueprint | Implémentation Shopify | Outil MCP |
|---|---|---|
| Tokens (couleurs, typo) | Theme settings (colors, typography) | `graphql_mutation` (theme) |
| Hero home | Section image-banner / slideshow du thème | theme settings |
| Produits | Produits en `DRAFT` (titre, desc, prix, images, SKU) | `create-product` |
| Collections + intro | Collections avec description | `create-collection` |
| Menus (main + footer) | Navigation menus | `graphql_mutation` |
| Pages (FAQ, livraison, légal…) | Pages Shopify | `graphql_mutation` |
| Discount lancement | Code promo à date de fin RÉELLE | `create-discount` |
| Vérif store cible | Avant TOUTE écriture | `switch-shop` + `get-shop-info` |

## 9. Budget perf

| Contrainte | Budget |
|---|---|
| Image produit | ≤ 200 Ko, 2048 px max côté long |
| Image hero | ≤ 350 Ko |
| Vignettes | dimensionnées à l'usage (jamais 4000 px) |
| Poids page produit total | < 2 Mo |
| Apps installées | ≈ 0 — chaque app se justifie par écrit, sinon non |
| Scripts tiers | 0 hors tracking prévu au plan de mesure |
| LCP visé | < 2,5 s mobile |

## 10. Pré-check gates Brand/CRO (avant [[00_CERVEAU_MERE/05_SHIP GATE]])

Mini-checklist à valider AVANT de passer le blueprint à l'étape 5 (copy) :

- [ ] Chaque section des tables §3-§4 a son champ BRIEF (aucune case vide)
- [ ] Tokens = direction_art du BRIEF, anti-références respectées
- [ ] Above-the-fold produit : photo + promesse + prix + CTA sans scroll (mobile)
- [ ] Chaque objection du BRIEF a une section/réponse mappée
- [ ] Aucune section qui exige une preuve inexistante à J0 (pas de bloc « avis clients » sur store neuf)
- [ ] Aucun mécanisme d'urgence/rareté non réel dans le plan (GATE HALAL §4)
- [ ] Pages légales EU toutes prévues (§2)
- [ ] Plan images 100 % conforme halal (§7, colonne check cochée)
- [ ] Budget perf tenable avec le nombre de visuels prévu

Blueprint validé → statut `design` → `copy` dans [[🗂️ DASHBOARD]].
