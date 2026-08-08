---
type: brain
title: Cerveau COPY — BRIEF → tous les textes du store
updated: 2026-07-07
tags: [ecom, brain, copy]
---

# ✍️ Cerveau COPY

> Étape 5 du [[📖 PLAYBOOK]]. Consomme le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] (vocabulaire, angle, awareness, objections) + le [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)|Blueprint]] (quels textes où). Produit `Niches/<niche>/Copy.md`.

---

## 1. Mission & position

La voix du store = la voix du persona. Pas la nôtre, pas celle d'un "expert e-commerce". Le copy réussit quand le persona lit la page et se dit **"c'est exactement moi"** — ses mots, sa douleur, son objection anticipée avant qu'il la formule.

Position dans le pipeline :
- **Amont** : [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] a produit le BRIEF (jamais réinventer le persona ici — un cerveau qui improvise un persona a tort par définition), [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] a rempli la section `offre`, [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] a produit le blueprint.
- **Ce cerveau** : transforme chaque bloc du blueprint en texte final.
- **Aval** : étape 6 injecte les textes via [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] ; étape 7 (SEO) et 8 ([[00_CERVEAU_MERE/05_SHIP GATE]]) valident ; [[05_CERVEAU_META_ADS/marketing]] réutilise la même voix en ads/emails.

## 2. Inputs / Output

**Inputs (obligatoires — si absents, stop, remonter au cerveau responsable) :**

| Input | Fichier | Champs consommés |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` | vocabulaire exact · douleurs classées · désirs · objections+réponses · awareness · angle · offre · preuve · seo · anti-références |
| Blueprint | `Niches/<niche>/Blueprint store.md` | liste des pages + sections → un bloc de copy par section |
| Specs fournisseur | dossier niche / wiki | dimensions, matières, délais RÉELS (jamais embellis) |
| Mémoire wiki | `grep -l 'brains:.*copy' wiki/concepts/*.md wiki/entities/*.md` | swipe file, hooks/frameworks qui ont marché sur d'autres niches, patterns SEO copy déjà validés — `query` avant d'écrire à froid |

**Output : `Niches/<niche>/Copy.md`** — chaque bloc porte l'ID de la section blueprint qu'il remplit :

```markdown
## [BP-home-hero] Hero accueil
headline: ...
subheadline: ...
cta: ...
brief_applique: angle + douleur n°1
---
## [BP-produit-<slug>-desc] Description produit X
...
brief_applique: objections 1 et 3, vocabulaire, seo mot-clé "..."
```

Règle : **zéro bloc sans `brief_applique`**. Un texte qui ne cite pas le champ du BRIEF qu'il applique est de la décoration, pas du copy.

## 3. MÉTHODE

### a. Voix — construite depuis le champ `vocabulaire` du BRIEF

1. Extraire les verbatims du BRIEF (mots que LUI utilise — mining avis/Reddit/TikTok fait par [[02_CERVEAU_CREATION_ET_CONVERSION/persona]]).
2. Dresser la table de voix, en tête de `Copy.md` :

| Élément | Source | Exemple |
|---|---|---|
| Mots à utiliser | verbatims du BRIEF | ses expressions exactes, ses noms de produit à lui |
| Mots interdits | notre jargon | "solution", "gamme", "expérience client", termes techniques que le persona n'emploie pas |
| Niveau de langue | psychographie du BRIEF | familier / courant / soutenu |
| Tu / vous | persona (âge, plateforme, codes de la niche) | tutoiement si le persona tutoie sa communauté, sinon vouvoiement — décision unique, appliquée PARTOUT |

3. Toute la copy (pages, emails, microcopy) respecte cette table. Une seule voix par store.

### b. Hero selon awareness (Schwartz → headline)

Le champ `awareness` du BRIEF décide du hero. Le hero applique l'`angle` du BRIEF, **toujours** — l'awareness ne change que la porte d'entrée :

| Awareness | Headline mène avec | Exemple de structure |
|---|---|---|
| most-aware | l'offre directe | produit + prix/garantie + raison d'agir maintenant (réelle) |
| product-aware | la différenciation | "contrairement à X, [angle]" — pourquoi nous et pas le concurrent |
| solution-aware | le mécanisme / l'angle | "le [mécanisme] qui [résultat]" — la big idea du BRIEF |
| problem-aware | la douleur n°1, verbalisée | reformuler la douleur n°1 dans SES mots (verbatim), puis promettre |
| unaware | histoire / pattern interrupt | accroche narrative qui amène au problème — jamais le produit d'abord |

Sophistication du marché (BRIEF §2) : si la promesse est "cramée" dans la niche, on ne la répète pas plus fort — on descend d'un cran vers le mécanisme.

### c. Frameworks par bloc

| Bloc | Framework | Application |
|---|---|---|
| Sections douleur / landing | PAS | Problème (verbatim douleur n°1) → Agitation (coût de l'inaction, réel) → Solution (l'angle) |
| Page produit | AIDA | Attention (hero) → Intérêt (bénéfices) → Désir (preuve + projection) → Action (CTA) |
| Titres / headlines | 4U | Utile · Urgent (si urgence RÉELLE seulement) · Unique · Ultra-spécifique — viser 3/4 minimum |

Règle transversale : **bénéfice AVANT caractéristique ; la caractéristique est la preuve du bénéfice.** "Tient 12 h au poignet (batterie 4 000 mAh)" — jamais l'inverse.

### d. Titres produits

- Formule : **bénéfice principal + mot-clé SEO du BRIEF (§6)**, lisible humain d'abord — pas un sac de mots-clés.
- ≤ 70 caractères visés (affichage Google), le mot-clé le plus tôt possible sans casser la lecture.
- Cohérents entre produits (même structure sur tout le catalogue).

### e. Descriptions produits

1. **Scannables** : blocs de 2-3 lignes max, listes à puces, intertitres. Mobile d'abord — un mur de texte = un retour arrière.
2. Ordre : promesse (angle décliné produit) → bénéfices en liste (chacun prouvé par une caractéristique) → **objection du BRIEF traitée là où elle surgit** (prix → près du CTA ; durabilité → près des specs ; taille → près du guide des tailles) → specs.
3. **Specs = données fournisseur réelles**, jamais arrondies vers le haut, jamais embellies — [[00_CERVEAU_MERE/04_Conformité HALAL]] §2. Un doute sur une mesure → vérifier, pas estimer.
4. Structure détaillée : [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)]].

### f. FAQ

- **Chaque objection de la table du BRIEF = une entrée FAQ**, formulée comme LUI la poserait (verbatim), réponse honnête et courte. Zéro objection orpheline (critère SHIP GATE CRO).
- Entrées obligatoires en plus :
  - **Livraison** : délai réel annoncé ≤ 30 j, transparence sur-commande ("votre commande est préparée/expédiée après achat") — GATE HALAL §6.
  - **Retours** : rétractation 14 j EU, procédure réelle, qui paie le retour.
- Jamais de question plantée pour caser un argument marketing déguisé.

### g. Microcopy

| Élément | Règle |
|---|---|
| CTA | verbe + bénéfice ("Récupère ton [produit]", "Je protège mes [x]") — jamais "Soumettre", "Envoyer", "Cliquez ici" |
| Badges réassurance | uniquement des faits VRAIS : paiement sécurisé (vrai), garantie X j (vraie), livraison suivie (vraie). Zéro badge inventé |
| Panier | rappel garantie + frais de port annoncés AVANT checkout (SHIP GATE CRO) |
| Checkout / erreurs | messages clairs dans la voix du store ("Il manque ton adresse" plutôt que "Champ requis") |
| États vides / 404 | une ligne dans la voix + lien retour boutique |

### h. Pages

- **À propos** : l'histoire VRAIE de la marque — qui, pourquoi cette niche, comment on travaille (sur-commande assumée). Pas de storytelling fabriqué, pas d'équipe fictive.
- **Livraison** : délais réels par zone, transporteur, le fonctionnement sur-commande expliqué sans euphémisme.
- **Retours / CGV / mentions légales / confidentialité** : français juridiquement propre — rétractation 14 j EU, RGPD, identité de l'éditeur. Le contenu légal est factuel ; seule l'intro peut porter la voix.

### i. Emails transactionnels + séquence bienvenue

- Skill : `marketing-skills:email-sequence`.
- Transactionnels (confirmation commande, expédition, livraison) : mêmes règles de voix, rappel du délai annoncé, zéro surprise. La confirmation répète la transparence sur-commande.
- Séquence bienvenue (3-5 emails) : même voix, même angle, objections du BRIEF une par email. Remise de bienvenue seulement si [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] l'a prévue (mécanisme réel).
- Le contenu part dans `Copy.md` (section emails) ; [[05_CERVEAU_META_ADS/marketing]] gère l'envoi/le séquencement à l'étape 9.

### j. PASSE HUMANIZER — obligatoire, jamais sautée

1. `humanizer:humanizer` sur TOUTE la copy produite : zéro odeur IA (rule-of-three creux, adjectifs vides, parallélismes mécaniques, vocabulaire IA).
2. Puis `marketing-skills:copy-editing` : resserrage, clarté, cohérence de voix.
3. Ordre fixe : écrire → humanizer → copy-editing → lecture à voix haute (test §6).

### k. SEO — intégration naturelle

- Mots-clés = table SEO du BRIEF (§6), avec leur page cible et leur intention. Pas de recherche parallèle ici (c'est le travail de l'étape 2/7).
- Intégration : titre produit, H1, premier paragraphe, alt text — **naturelle** : si la phrase sonne robot, on réécrit, le mot-clé s'adapte à la phrase, pas l'inverse.
- Pages contenu/blog (si le blueprint ou l'étape 7/9 en prévoit) : `seo-content-writer` pour les landing/collections travaillées, `claude-blog:blog-write` pour les articles de blog du store. Même voix, même passe humanizer.
- La validation finale (meta, schema, maillage) appartient à l'étape 7 du [[📖 PLAYBOOK]] — ce cerveau livre du texte SEO-compatible, pas l'audit.

## 4. Skills

| Skill (nom exact) | Quand |
|---|---|
| `marketing-skills:copywriting` | rédaction de tous les blocs (hero, produits, FAQ, pages) |
| `marketing-skills:marketing-psychology` | choix des leviers par bloc (preuve, projection, aversion à la perte — dans les limites HALAL) |
| `marketing-skills:email-sequence` | transactionnels + séquence bienvenue (§3.i) |
| `humanizer:humanizer` | passe anti-odeur IA obligatoire (§3.j) — sur tout, y compris emails et microcopy |
| `marketing-skills:copy-editing` | passe finale de resserrage après humanizer |
| `seo-content-writer` | pages contenu/landing SEO si prévues au blueprint |
| `claude-blog:blog-write` | articles de blog SEO du store, si l'étape 7/9 le demande |

## 5. Anti-patterns (chacun = NO-GO ou réécriture)

Réf. : [[00_CERVEAU_MERE/04_Conformité HALAL]] — un cerveau qui propose un faux avis ou une fausse urgence a tort par définition.

1. **Superlatif invérifiable** : "le meilleur", "n°1", "révolutionnaire" sans preuve → remplacer par un fait spécifique.
2. **Promesse fausse** : promettre ce que le produit ne fait pas, ou un délai qu'on ne tient pas (HALAL §2, §6).
3. **Avis / témoignage / chiffre inventé** : "2 847 clients satisfaits" sans clients = mensonge (HALAL §3). Store neuf = pas d'avis, on compense par garantie + transparence.
4. **Urgence copiée sans mécanisme réel** : compte à rebours qui se réinitialise, "plus que 3 en stock" non vérifié (HALAL §4). Urgence = uniquement celle définie dans `urgence_reelle` du BRIEF.
5. **Jargon interne** : mots de la table "interdits" (§3.a) — si le persona ne le dit pas, on ne l'écrit pas.
6. **Mur de texte** : paragraphe > 4 lignes sur une page de vente → découper (§3.e).
7. **Voix qui dérive** : tutoiement ici, vouvoiement là ; ton qui change entre page produit et email → retour à la table de voix.

## 6. Definition of done

- [ ] Chaque section du blueprint a son bloc dans `Copy.md`, avec ID `[BP-...]` et `brief_applique` renseigné — zéro section orpheline, zéro bloc décoratif.
- [ ] Hero conforme à la ligne awareness du tableau §3.b et porteur de l'angle du BRIEF.
- [ ] Chaque objection du BRIEF a sa réponse quelque part (page ou FAQ) — pointable ligne par ligne.
- [ ] Lu à voix haute : ça sonne comme le persona parle (table de voix respectée, zéro mot interdit).
- [ ] Zéro claim invérifiable : chaque chiffre, spec, délai, badge est vrai et sourcé (fournisseur / offre réelle).
- [ ] Passe `humanizer:humanizer` puis `marketing-skills:copy-editing` faites — sur tout, emails et microcopy inclus.
- [ ] FAQ contient livraison (≤ 30 j + sur-commande) et retours (14 j EU).
- [ ] `Niches/<niche>/Copy.md` écrit, [[🗂️ DASHBOARD]] passé à `copy` fait → étape 6 (build).
