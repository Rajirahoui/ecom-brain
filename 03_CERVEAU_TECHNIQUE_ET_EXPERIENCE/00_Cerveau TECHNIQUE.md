---
type: cerveau
title: Cerveau TECHNIQUE & EXPÉRIENCE — la boutique elle-même
cerveau: TECHNIQUE
updated: 2026-08-20
tags: [shopify, build, performance, ux]
aliases:
  - TECHNIQUE
  - Cerveau 03
---

# 🛠️ Cerveau TECHNIQUE & EXPÉRIENCE

> **Mission** : transformer un BRIEF validé en une boutique Shopify **rapide, ergonomique et crédible**, construite en brouillon et prête à passer le gate.
> **Entrées** : `BRIEF NICHE` (section `direction_art`, objections, preuve, offre) + `Blueprint store` + `Copy.md`.
> **Sortie** : un store **DRAFT complet derrière mot de passe**, screenshots à l'appui, zéro action manuelle non documentée.
> Coordination inter-cerveaux : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Mission & position

Ce cerveau détient **l'objet livré**. Les autres cerveaux produisent des décisions (qui est le persona, quelle offre, quels mots, quels canaux) ; ici, ces décisions deviennent des pixels, du Liquid, des mutations d'API et des millisecondes de chargement.

Trois qualités, non négociables et vérifiées dans cet ordre :

| Qualité | Traduction concrète | Où elle se gagne |
|---|---|---|
| **Crédible** | le store ressemble à une marque, pas à un thème stock rempli à la hâte | tokens appliqués partout, images cohérentes, pages légales complètes |
| **Ergonomique** | le persona trouve, comprend, ajoute au panier sans réfléchir | architecture des pages, ordre CRO, mobile-first à 375 px |
| **Rapide** | la page se peint avant que l'attention parte | budget de poids décidé au blueprint, apps proches de zéro |

Position dans le pipeline :

| Étape | Rôle de ce cerveau | Fichier moteur |
|---|---|---|
| **1b — Teardown concurrents** | capturer funnel A→Z, créas/carousels et benchmark international des concurrents ; produire patterns marché + brief carousels | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)]] |
| **4 — Blueprint design** | traduire le BRIEF en plan de pages, sections ordonnées, tokens figés, budget perf | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] |
| **6 — Build Shopify** | exécuter le plan via MCP Shopify : produits, collections, pages, menus, thème, réglages commerce | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] |
| Transverse | politique d'applications, performance et mobile | fichiers §3 |

Ce cerveau **n'écrit pas la copy, ne fixe pas les prix, ne choisit pas la niche**. Un champ manquant en entrée n'est jamais comblé au jugé : la demande remonte au cerveau responsable via l'orchestrateur.

## 2. Entrées / sorties

**Entrées (bloquantes — absence = arrêt, pas d'improvisation) :**

| Entrée | Provenance | Ce qui est consommé |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` | `direction_art` (mood, palette, références, **anti-références**) · objections · preuve disponible à J0 · angle · offre · prix psychologique |
| Blueprint store | `Niches/<niche>/Blueprint store.md` | pages, sections ordonnées avec ID `[BP-...]`, tokens, mapping Shopify, budget perf |
| Copy validée | `Niches/<niche>/Copy.md` | un bloc de texte par section du blueprint |
| Visuels | `Niches/<niche>/assets/` | images conformes aux règles halal (voir `00_CERVEAU_MERE/04_Conformité HALAL`) |
| Specs fournisseur | dossier niche | dimensions, matières, poids, délais **réels** — jamais arrondis vers le haut |

**Sorties :**

| Sortie | Fichier / état | Consommée par |
|---|---|---|
| Blueprint rempli | `Niches/<niche>/Blueprint store.md` | copy (étape 5) puis build (étape 6) |
| Store DRAFT | boutique sous mot de passe, produits en `DRAFT` | passe SEO (étape 7) puis SHIP GATE (étape 8) |
| Screenshots | `Niches/<niche>/screenshots/` (mobile + desktop) | pièces justificatives du gate |
| Reste manuel | `Niches/<niche>/Build — reste manuel.md` | Raji, liste la plus courte possible |
| Registre applications | `Niches/<niche>/Apps.md` | audit perf, désinstallation, arbitrage coûts |

## 3. Carte du cerveau

| Fichier | Type | Contenu | Quand l'ouvrir |
|---|---|---|---|
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)]] | méthode | teardown 10 concurrents FR (funnel A→Z, bundles, upsells) + créas/carousels (Ad Library, Transparency) + benchmark US/UK/DE/IT/ES avec test des 10 % de trafic FR | étape 1b, dès le GO d'intake |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]] | gabarit | grille de capture par concurrent : identité, funnel B1-B6, décomposition carousel slide par slide, langage marketing international | pendant le teardown, une copie par concurrent |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] | méthode | BRIEF → blueprint : architecture des pages, ordre CRO de la page produit, consignes images, mapping thème | étape 4, dès que le BRIEF et l'offre sont validés |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] | gabarit | le réceptacle à remplir, une ligne par section avec `brief_applique:` | à la première ligne du blueprint |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] | méthode | système de tokens 3 couches, dérivation palette 60-30-10, typo, spacing, mapping color schemes | pendant le blueprint, avant tout choix de couleur |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette (Claude Design)]] | méthode | maquette cliquable avant tout Liquid : artboards `.dc.html`, rendu de contrôle et capture headless, les 5 pièges de mise en page qui coûtent une session, l'ordre de fiche validé, ce qu'on ne copie jamais à un concurrent |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette fiche fournisseur (Chrome CDP)]] | méthode | aspirer une fiche fournisseur AliExpress/Temu : toutes les photos en résolution max (galerie, variantes, description) **et** les specs en texte (`fiche.json` + `fiche.md`), un dossier par produit — Chrome réel piloté en CDP, `dl_product_images.mjs` | juste avant la recette carrousel : c'est elle qui fournit les vraies photos et les vraies caractéristiques |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)]] | méthode | galerie produit calquée sur le carrousel du concurrent gagnant (nombre, ordre, types de slides — via teardown) : réfs téléchargées (`dl_gallery.sh`) + vraie photo produit, régénération ChatGPT img2img (1 produit = 1 chat, double LOCK), QC fidélité + halal | dès que le teardown a désigné les carrousels de référence, avant le build |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]] | méthode | Core Web Vitals appliqués à une boutique, budget de poids, méthode d'optimisation ordonnée, ergonomie mobile, mesure | au blueprint (budget) **et** avant le gate Perf (vérification) |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] | méthode | la recette d'exécution étape 6 : produits, collections, pages GraphQL, thème, réglages commerce, mode brouillon | étape 6, du début à la fin |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Compte_Shopify_et_Paiements]] | méthode | décisions de compte prises une fois et chères à défaire : plan, domaine, **paramétrage TVA**, processeurs de paiement et ce qui déclenche un blocage | à l'ouverture du store, avant tout build |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/CRO_Panier_et_AB_Tests]] | méthode | panier (barre de progression, bumps, badges — **zéro compteur**), protocole d'A/B test valide, score Z, décision sur la **marge nette par visiteur**, lecture du parcours | après le lancement, dès qu'il y a du trafic |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid]] | méthode | écrire du `.liquid` sans casser le gate : anatomie du thème, les 8 pièges du moteur, **où le mensonge s'écrit physiquement en code**, tokens → CSS, budget de poids, a11y opposable, traductions | dès qu'une section ou un snippet sur mesure est décidé au blueprint |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Integrations_Apps]] | méthode | politique d'applications : coût caché, ordre de décision, catégories, interdits halal, désinstallation propre | dès qu'une fonctionnalité manque et que le réflexe « il y a une app » apparaît |

Ordre de lecture pour une niche neuve : `design` → `Design tokens` → `Blueprint store (template)` → `Optimisations_Vitesse_et_Mobile` (budget) → `Recette build Shopify (MCP)` → `Integrations_Apps` (uniquement si un besoin résiste au natif).

## 4. Règle du mode brouillon (invariant du cerveau)

Rien de ce que ce cerveau construit n'est public avant validation. L'état de sortie de l'étape 6 est fixe :

| Élément | État obligatoire pendant le build | Contrôle |
|---|---|---|
| Produits | `DRAFT`, sans exception | `search_products` en fin de passe + `get-product` par échantillon |
| Storefront | protection par mot de passe active | ouverture du store en navigation privée |
| Indexation | rien d'indexable, rien d'achetable publiquement | mot de passe = pas de crawl possible |
| Domaine personnalisé | non branché tant que le store n'est pas validé | réglages domaines |
| Codes promo | créés, avec date de fin réelle, non communiqués | date reportée au tracker |

**Bascule live : étape 8 uniquement, après SHIP GATE 5/5 GO et GO explicite de Raji.** L'ordre d'arbitrage en cas de conflit reste HALAL > Brand > CRO > SEO > Perf : une optimisation de vitesse ne justifie jamais de retirer une mention légale, et un gain de conversion ne justifie jamais un mécanisme mensonger. La checklist complète vit dans `00_CERVEAU_MERE/05_SHIP GATE` ; les interdits absolus dans `00_CERVEAU_MERE/04_Conformité HALAL`.

Trois interdits permanents, applicables à tout ce que ce cerveau installe, code ou configure :

1. **Zéro faux signal** : compteur de visiteurs, stock gonflé, compte à rebours qui se réinitialise, avis importés ou générés — techniquement triviaux, religieusement interdits, donc absents.
2. **Zéro visage d'homme visible et aucune femme** sur les visuels du store, y compris les images de thème, les bannières et les favicons.
3. **Zéro délai fantaisiste** : le délai affiché est celui que le fournisseur tient, ≤ 30 jours, visible avant l'achat.

## 5. Contraintes FR/EU intégrées au build

| Contrainte | Traduction technique | Vérifié à |
|---|---|---|
| Prix TTC | réglage « taxes incluses dans les prix » activé, marché France configuré | étape 6, réglages commerce |
| Rétractation 14 jours | page politique de retour publiée et liée au footer + page produit | étape 6, pages GraphQL |
| RGPD | bannière de consentement cookies fonctionnelle (refus aussi simple que l'acceptation), politique de confidentialité publiée, scripts de tracking conditionnés au consentement | étape 6 + gate Brand |
| Mentions légales | identité de l'éditeur, hébergeur, contact — page dédiée | étape 6, pages GraphQL |
| Transparence sur-commande | fonctionnement expliqué en clair sur la page livraison **et** la page produit | gate HALAL |

La bannière de consentement est aussi un sujet de performance : voir [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]] § dédié.

## 6. Skills & MCP

| Skill / outil (nom exact) | Usage dans ce cerveau |
|---|---|
| `ui-ux-pro-max` | style, palette 60-30-10, font pairing, revue de layout — étape 4 |
| `shopify-liquid-themes` | **écrire** une section / block / snippet : schema, 33 types de réglages, `{% stylesheet %}`, LiquidDoc, traductions |
| `liquid-theme-a11y` | tout composant interactif — carrousel, tiroir panier, filtres, modale, formulaire (WCAG 2.2) |
| `shopify-plugin:shopify-liquid` | référence officielle objets / filtres / tags, en cas de doute |
| `marketing-skills:page-cro` | audit de l'ordre des sections (home, page produit) |
| `marketing-skills:form-cro` | formulaire de contact, champs de checkout, friction minimale |
| `playwright-cli` | parcours de test sur le store DRAFT, screenshots mobile et desktop, contrôle visuel après chaque passe |
| MCP Shopify | exécution du build (produits, collections, GraphQL, thème, réglages) — protocole dans la recette |
| MCP `ubersuggest` (`pagespeed_audit`) | mesure de performance sur le store, avant et après optimisation |
| `claude-seo:seo-performance` | analyse détaillée des Core Web Vitals et des recommandations techniques |

## 7. Anti-patterns

1. **Combler un input manquant** : inventer une objection, une couleur ou une spec parce que le BRIEF est incomplet. La bonne réponse est de remonter la demande, pas de deviner.
2. **Thème par défaut habillé à moitié** : sections de démonstration, images placeholder, couleurs stock sur une page oubliée. Le gate Brand tombe sur la page qu'on n'a pas regardée.
3. **App installée par réflexe** avant d'avoir cherché le natif et le Liquid — voir [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Integrations_Apps]].
4. **Perf traitée à la fin** : optimiser après coup coûte dix fois le prix du budget décidé au blueprint.
5. **Validation desktop uniquement** : toute décision d'écran se prend à 375 px de large ; le desktop est l'extension, jamais la référence.
6. **Écriture sur le mauvais store** : un `switch-shop` d'une session précédente qui traîne. `get-shop-info` avant toute écriture, sans exception.
7. **Passage en `ACTIVE` « pour tester »** : un produit publié avant le gate est un produit achetable et indexable. Le test se fait derrière le mot de passe.
8. **Dark pattern implémenté parce que techniquement facile** : cases pré-cochées, frais révélés au checkout, popup impossible à fermer, confirmshaming. Interdits, quelle que soit la performance annoncée.

## 8. Definition of done (sortie du cerveau)

- [ ] `Niches/<niche>/Blueprint store.md` complet : chaque section porte un ID `[BP-...]` et un `brief_applique:` non vide.
- [ ] Tokens figés (palette, typo, spacing, radius), contraste AA mesuré, anti-références du BRIEF passées au filtre.
- [ ] Budget de poids de page écrit dans le blueprint et respecté au build.
- [ ] Store construit : produits, collections, pages contenu, pages légales FR/EU, menus, thème aux tokens, réglages commerce.
- [ ] Registre des applications tenu (`Niches/<niche>/Apps.md`) : chaque app installée a une justification écrite et un coût mesuré.
- [ ] Mesure de performance faite sur le store DRAFT (pas estimée), écarts au budget corrigés ou documentés.
- [ ] Parcours testé de bout en bout : home → collection → produit → panier → écran de paiement, en mobile et en desktop.
- [ ] Screenshots archivés dans `Niches/<niche>/screenshots/`.
- [ ] État de sortie conforme au §4 : tous les produits en `DRAFT`, store sous mot de passe, domaine non branché.
- [ ] `Niches/<niche>/Build — reste manuel.md` écrit, avec pour chaque item la valeur exacte à saisir.
- [ ] Gates Brand, CRO et Perf satisfaisables en l'état — le gate est une vérification, jamais une découverte.

## Passage de relais

Le pipeline est un **cycle** : la boucle de feedback referme le wiki sur la niche suivante. Ce cerveau n'est ni le premier ni le dernier.

| | Cerveau | Ce qui transite |
|---|---|---|
| **← recoit de** | [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION|Cerveau CREATION]] | BRIEF NICHE + Copy : les decisions a transformer en pixels et en Liquid |
| **→ transmet a** | [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION]] | store DRAFT complet sous mot de passe, pret pour la passe SEO et le flux GMC (etapes 6-7) |

Un relais ne se court-circuite pas : si l'entree manque, la demande remonte au cerveau amont via [[00_CERVEAU_MERE/00_Orchestrateur]], elle ne se comble pas au jugé.
