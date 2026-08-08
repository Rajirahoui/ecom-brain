---
type: brain
title: Cerveau DESIGN — BRIEF → Blueprint store Shopify
updated: 2026-07-07
tags: [ecom, brain, design, cro]
---

# 🎨 Cerveau DESIGN

> Étape 4 du [[📖 PLAYBOOK]]. Consomme le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] (direction_art, persona, preuve, objections) + la section offre. Produit `Niches/<niche>/Blueprint store.md` → [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]].

---

## 1. Mission & position

Traduire le BRIEF en un store Shopify qui **inspire confiance** (gate Brand) et **convertit** (gate CRO). Le design n'exprime pas un goût : il exécute la direction_art du persona et démonte ses objections écran par écran.

**Règle d'or : chaque section du store est justifiée par un champ du BRIEF. Une section sans justification saute.** Pas de "section témoignages parce que tous les stores en ont une" — si la preuve n'existe pas (BRIEF §5), la section n'existe pas.

Position dans le pipeline :
- **Amont** : [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] a produit le BRIEF (jamais réinventer le persona ici), [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] a rempli la section `offre`.
- **Ce cerveau** : architecture des pages, ordre des sections, tokens, consignes images, mapping thème Shopify.
- **Aval** : [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] écrit un bloc par section du blueprint ; l'étape 6 construit via [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] ; les gates Brand/CRO/Perf du [[00_CERVEAU_MERE/05_SHIP GATE]] valident ce que ce cerveau a préparé.

## 2. Inputs / Output

**Inputs (obligatoires — si absents, stop, remonter au cerveau responsable) :**

| Input | Fichier | Champs consommés |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` | direction_art (mood, palette, références, **anti-références**) · persona (démo, prix psychologique) · objections+réponses · preuve dispo à J0 · angle · offre · concurrents |
| Photos/specs produit | dossier niche / fournisseur | vraies photos (base img2img), dimensions réelles |
| Système tokens | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] | méthode de dérivation palette/typo/espacements |
| Mémoire wiki | `grep -l 'brains:.*design' wiki/concepts/*.md wiki/entities/*.md` | patterns CRO/layout déjà validés (quelle section convertit, quel ordre), anti-références confirmées — `query` avant de composer le blueprint |

**Output : `Niches/<niche>/Blueprint store.md`** ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] rempli) — pour chaque page : liste ordonnée de sections avec ID `[BP-...]`, chacune portant `brief_applique:` (le champ du BRIEF qui la justifie) + le mapping section/block Shopify. C'est ce fichier que [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] et l'étape 6 exécutent tel quel.

## 3. MÉTHODE

### a. Lire le BRIEF — extraction design

Extraire dans l'en-tête du blueprint, avant tout choix :

| Extraction | Champ BRIEF | Usage design |
|---|---|---|
| Mood + palette + références | §7 direction_art | tokens (§b) |
| **Anti-références** ("ça fait arnaque") | §7 | liste d'interdits visuels — vérifiée à chaque section |
| Objections + réponses | §1 | une section/placement par objection (§d) |
| Preuve dispo à J0 | §5 | dimensionne la section preuve — jamais plus grosse que la preuve réelle |
| Angle | §3 | hero (home + produit) |
| Prix psychologique | §1 | présentation prix, position garantie |
| Concurrents (faiblesse exploitable) | §8 | ce que notre design fait mieux, visuellement |

Un champ vide = retour à [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] ou [[02_CERVEAU_CREATION_ET_CONVERSION/offres]]. On ne devine pas.

### b. Tokens — palette, typo, espacements

1. Invoquer `ui-ux-pro-max:ui-ux-pro-max` : choisir UN style parmi ses 50+ (celui qui matche le mood du BRIEF, pas le plus joli en absolu), palette **60-30-10** (60 % fond, 30 % secondaire, 10 % accent = couleur CTA unique), font pairing (1 display + 1 texte, jamais plus de 2 familles).
2. Dériver et figer les tokens selon [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] : couleurs, typo (tailles/graisses), espacements, radius, ombres. Les tokens vont dans le blueprint — l'étape 6 les injecte dans les settings du thème, aucune couleur choisie "à la main" ensuite.
3. Contraintes non négociables : contraste **WCAG AA** minimum (texte et CTA), **mobile-first** (tout se décide à 375 px de large, le desktop est une extension), la couleur d'accent est réservée aux CTA (si tout est accentué, rien ne l'est).
4. Passer les tokens au filtre anti-références : si la palette ressemble à ce qui "fait arnaque" pour ce persona, on recommence.

### c. Architecture pages

Squelette standard — chaque page reste conditionnée à une justification BRIEF :

| Page | Justification type | Note |
|---|---|---|
| Home | angle + catalogue | §e |
| Page(s) produit | cœur du funnel | §d — le gros du travail |
| Collections | ≥ 2 groupes naturels de produits, mots-clés BRIEF §6 | intro texte (pas de grille nue — SHIP GATE SEO) |
| À propos | preuve BRIEF §5 : l'histoire VRAIE de la marque crée la confiance qu'un store neuf n'a pas | contenu : [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] §3.h |
| FAQ | objections BRIEF §1 | 1 objection = 1 entrée, + livraison + retours |
| Contact | confiance (un store joignable = un store réel) | formulaire simple — `marketing-skills:form-cro` |
| Livraison | GATE HALAL : délai ≤ 30 j + transparence sur-commande AVANT achat | linkée depuis chaque page produit |
| Légales FR/EU | obligation : mentions légales, CGV, retour/rétractation 14 j, confidentialité RGPD (+ bannière cookies) | jamais optionnelles |

Navigation : menu principal ≤ 5 entrées (collections + à propos + contact), footer porte le légal + réassurance. Un persona perdu est un persona parti.

### d. Page produit — ordre des sections CRO (le cœur)

Ordre fixe, chaque position justifiée. Vérifier avec `marketing-skills:page-cro` sur la maquette/le store.

| # | Section | Contenu | Pourquoi ici |
|---|---|---|---|
| 1 | **Above-the-fold mobile** | photo produit + promesse (angle du BRIEF décliné) + prix + CTA — visibles **sans scroll à 375 px** | 100 % des visiteurs le voient ; c'est le critère n°1 du gate CRO |
| 2 | Preuve RÉELLE | garantie, badges paiement vrais, avis réels s'ils existent — sinon transparence (sur-commande, qui nous sommes) | la première question post-promesse est "c'est fiable ?" ; jamais de preuve inventée (HALAL §3) |
| 3 | Bénéfices | 3-5 bénéfices dans le **vocabulaire du BRIEF**, chacun adossé à une caractéristique | maintenant qu'il fait confiance, il veut savoir ce qu'il y gagne |
| 4 | Démonstration / visuels | produit en situation (images §f), mesures réelles, zoom matière | voir = croire ; remplace l'essayage en magasin |
| 5 | Objections, une par une | chaque objection de la table BRIEF §1 traitée là où elle surgit (prix → près du CTA de rappel ; taille → près du guide ; durabilité → près des specs) | l'objection non traitée est la vente perdue ; critère gate CRO |
| 6 | Garantie | la garantie de [[02_CERVEAU_CREATION_ET_CONVERSION/offres]], visuelle et datée | filet de sécurité juste avant la décision finale |
| 7 | FAQ (extrait) | 3-4 entrées les plus bloquantes + lien FAQ complète | dernier déminage sans quitter la page |
| 8 | Cross-sell | 2-4 produits complémentaires | seulement en fin de page : avant, c'est une fuite hors du funnel |

Règle "un objectif par page" : sur la page produit, aucun lien sortant du funnel entre les sections 1 et 6 (pas de blog, pas de réseaux sociaux au milieu).

### e. Home

| # | Section | Justification BRIEF |
|---|---|---|
| 1 | Hero | l'angle (§3), une image (§f), un CTA vers le produit/la collection phare |
| 2 | Catégories/collections | navigation par désir du persona, mots-clés §6 |
| 3 | Best-sellers / produit phare | prix psychologique visible, CTA direct |
| 4 | Réassurance | livraison (délai réel), garantie, paiement sécurisé — bande de faits VRAIS uniquement |
| 5 | Histoire courte | extrait de l'à-propos + lien — la confiance du store neuf |

La home est un routeur vers les pages produit, pas une page de vente : courte, dense, zéro section décorative.

### f. Images — consignes nanobanana

Génération via MCP nanobanana (`gemini_generate_image` / `gemini_edit_image`). Les consignes vont dans le blueprint, prêtes à exécuter à l'étape 6 :

1. **Partir du VRAI produit** : `gemini_edit_image` sur la photo fournisseur réelle — jamais générer le produit de zéro, jamais inventer une caractéristique visuelle (couleur, matière, forme).
2. **Cohérence catalogue** : définir UNE scène type (décor, lumière, angle) dans le blueprint ; tous les produits la suivent — critère gate Brand "photos cohérentes entre elles".
3. **RÈGLES HALAL images** ([[00_CERVEAU_MERE/04_Conformité HALAL]] §5) : **zéro visage d'homme visible** (cropé/de dos/hors-champ), **aucune femme dans le cadre**, produit **jamais déformé ni embelli mensongèrement**. Écrire ces contraintes dans chaque prompt, vérifier chaque sortie.
4. Mise en scène cohérente avec la direction_art (mood, palette des tokens dans le décor) et les anti-références.
5. **Formats/poids (prépare le gate Perf)** : produit 2048 px max côté long, vignettes ≤ 1024 px, WebP/JPEG compressé, < 300 Ko par image visée, ratio constant sur tout le catalogue (carré ou 4:5), alt text prévu par image (rempli par copy/SEO).

### g. Mapping Shopify

1. **Thème d'abord** : mapper chaque section du blueprint sur une section/block du theme editor Shopify (colonne `section_shopify:` du blueprint). Settings du thème (couleurs, typo, boutons) = **les tokens du §b**, rien d'autre.
2. **Custom seulement si le thème ne sait pas faire** : section Liquid sur mesure via `shopify-plugin:shopify-liquid` — noter dans le blueprint le code à produire et pourquoi le thème natif ne suffit pas.
3. **Maquettes si utile** : MCP Figma (`generate_design`) pour visualiser home + page produit avant build — utile quand la direction_art est risquée ou pour arbitrage Raji ; pas obligatoire pour un layout standard.
4. Le build lui-même appartient à l'étape 6 ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]]) — ce cerveau livre le plan, pas les mutations.

### h. Budget perf — dès le design

Le gate Perf se gagne au blueprint, pas en optimisation après coup :

- Poids page produit visé **< 2 Mo** (budget images du §f.5 dimensionné en conséquence).
- **Apps ≈ 0** : chaque app tierce ajoute du JS ; une section Liquid remplace presque toujours une app de "sections".
- Pas de carrousels lourds ni d'animations au scroll : une image hero fixe > un slider (personne ne regarde la slide 3, mais tout le monde paie son JS).
- Lazy-loading sous la ligne de flottaison, polices : 2 familles max, formats woff2.
- Écrire le budget dans le blueprint → le gate Perf du [[00_CERVEAU_MERE/05_SHIP GATE]] devient une vérification, pas une découverte.

## 4. Skills

| Skill / outil (nom exact) | Quand |
|---|---|
| `ui-ux-pro-max:ui-ux-pro-max` | §3.b — style, palette 60-30-10, font pairing, revue layout |
| `marketing-skills:page-cro` | §3.d/e — audit de l'ordre des sections home + produit |
| `marketing-skills:form-cro` | formulaire contact + champs checkout (friction minimale) |
| `marketing-skills:popup-cro` | popup exit-intent = **capture email uniquement**, jamais de faux compteur ni fausse urgence (HALAL §4) |
| `marketing-skills:signup-flow-cro` | flow inscription newsletter/compte client si prévu au blueprint |
| `claude-seo:seo-visual` | screenshots above-the-fold — vérifier photo+promesse+prix+CTA sans scroll mobile |
| `playwright-cli` | screenshots du store DRAFT + test parcours (home → produit → panier → checkout) |
| `shopify-plugin:shopify-liquid` | §3.g — sections/snippets custom quand le thème natif ne suffit pas |
| MCP Figma (`generate_design`) | §3.g — maquettes home/produit avant build si arbitrage nécessaire |
| MCP nanobanana (`gemini_generate_image` / `gemini_edit_image`) | §3.f — images produit et scènes, règles HALAL dans chaque prompt |

## 5. Règles & anti-patterns (chacun = NO-GO ou refonte de la section)

1. **Thème Shopify par défaut non touché** : couleurs stock, sections démo, images placeholder → gate Brand NO-GO ("le store pourrait passer pour une marque, pas un dropship monté en 2 h").
2. **Section sans justification BRIEF** : `brief_applique:` vide → la section saute, pas de "au cas où".
3. **Anti-référence violée** : le blueprint reproduit un pattern listé "ça fait arnaque" par le persona (BRIEF §7) → refonte.
4. **Dark patterns interdits** (HALAL + confiance) : faux compteurs, fausse rareté, cases pré-cochées, coûts cachés jusqu'au checkout, popup impossible à fermer, confirmshaming ("Non, je préfère payer plein tarif") — un cerveau qui propose un dark pattern a tort par définition.
5. **Preuve surdimensionnée** : section "avis clients" sur un store à zéro client → HALAL §3 ; on met la garantie et la transparence à la place.
6. **Accent partout** : plus d'une couleur CTA, ou CTA de même couleur que la déco → retour aux tokens.
7. **Design validé sur desktop seulement** : tout écran se valide d'abord à 375 px (screenshot mobile obligatoire).
8. **App installée pour un besoin qu'une section Liquid couvre** : budget perf §3.h.

## 6. Definition of done

- [ ] `Niches/<niche>/Blueprint store.md` écrit ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] rempli) : toutes les pages du §3.c, sections ordonnées avec ID `[BP-...]`.
- [ ] **Chaque section porte `brief_applique:`** avec le champ exact du BRIEF — zéro section orpheline.
- [ ] Tokens définis (palette 60-30-10, typo, espacements), contraste AA vérifié, filtre anti-références passé.
- [ ] Ordre CRO page produit conforme au §3.d ; above-the-fold mobile spécifié (photo + promesse + prix + CTA sans scroll).
- [ ] Chaque objection du BRIEF a un emplacement désigné dans le blueprint (section 5 produit, FAQ, ou garantie).
- [ ] Consignes images prêtes : scène type, prompts nanobanana avec règles HALAL, formats/poids fixés.
- [ ] Mapping Shopify complet : chaque section → section/block du thème ou spec Liquid custom ; settings thème = tokens.
- [ ] Budget perf écrit (poids pages, apps ≈ 0, pas de carrousels lourds).
- [ ] Pré-validation gates : les checklists Brand, CRO et Perf du [[00_CERVEAU_MERE/05_SHIP GATE]] sont satisfaisables telles quelles par ce blueprint.
- [ ] [[🗂️ DASHBOARD]] passé à `design` fait → étape 5 (copy).
