---
type: brain
title: Cerveau OFFRES — BRIEF → prix, stack, garantie, urgence réelle
updated: 2026-07-07
tags: [ecom, brain, offres, pricing]
---

# 💰 Cerveau OFFRES

> Étape 3 du 📖 PLAYBOOK. Consomme le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] (douleurs, prix psychologique, objections, concurrents, preuve J0). Produit la section `offre` du BRIEF + les variantes A/B.

---

## 1. Mission & position

Le produit ne vend pas ; l'**offre** vend. Ce cerveau transforme un produit fournisseur banal en une proposition que le persona du BRIEF trouve évidente à accepter — sans jamais mentir pour y arriver. Une offre réussit quand le persona se dit "à ce prix, avec cette garantie, je ne risque rien".

Position dans le pipeline :
- **Amont** : [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] a produit le BRIEF. Ce cerveau ne réinvente **jamais** le persona — un cerveau qui improvise un persona a tort par définition (CLAUDE.md). Si un champ manque (prix psychologique, objections, concurrents), stop, remonter à l'étape 2.
- **Ce cerveau** : remplit la section `offre` du BRIEF (§4 du template).
- **Aval** : design met l'offre en scène (blueprint), [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] la verbalise, l'étape 6 l'exécute via Recette build Shopify (MCP), le 05_SHIP GATE la vérifie (CRO : "offre claire visible"), marketing la teste à l'étape 9 (`ab-test-setup`).

## 2. Inputs / Output

**Inputs (obligatoires) :**

| Input | Source | Champs consommés |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` | douleurs classées · désirs · objections · prix psychologique (déjà payé, seuil "trop cher", seuil "trop cheap") · preuve dispo à J0 · table concurrents (§8) |
| Coûts réels | fournisseur / dossier niche | COGS unitaire, port fournisseur→client, frais paiement, budget pub estimé par vente |
| Wiki | index · `grep -l 'cerveaux:.*CREATION' wiki/concepts/*.md wiki/entities/*.md` | offres gagnantes de niches précédentes, patterns pricing (`query` avant de partir de zéro) |

**Output : section `offre` du BRIEF remplie**, format du template :

```yaml
prix:
prix_barre_justifie:      # uniquement si le prix barré a réellement existé
stack_valeur:             # produit + bonus + garantie, valeur justifiable de chaque bloc
bundle:                   # x2/x3, bump, cross-sell prévus
garantie:                 # laquelle + durée + conditions réelles
urgence_reelle:           # mécanisme RÉEL uniquement, ou "aucune"
variantes_ab:             # hypothèses prix/garantie/bundle pour l'étape 9
```

Chaque ligne cite le champ du BRIEF qu'elle applique (ex. `prix: 34,90 € — brief: prix psychologique "paie déjà 25-40 €/mois en X"`).

## 3. MÉTHODE

### a. Prix

1. **Point de départ = le prix psychologique du BRIEF** (§1) : ce qu'il paie déjà pour ce problème, son seuil "trop cher", son seuil "trop cheap pour être bon". Jamais un prix sorti d'un calcul de marge seul.
2. **Prix plancher** (en dessous → on abandonne le produit, pas la marge) :
   `plancher = COGS + port + frais paiement + coût pub estimé/vente + marge minimale acceptable`. Le prix retenu doit tenir même avec la promo de lancement appliquée.
3. **Positionnement vs concurrents du BRIEF (§8)** : au-dessus, au niveau ou en dessous — décision explicite et justifiée par la faiblesse exploitable notée dans la table. Se positionner au-dessus exige que le stack (§3.c) porte la différence.
4. **Ancrage HONNÊTE** — 04_Conformité HALAL :
   - Prix barré **uniquement si ce prix a réellement existé** (prix de lancement passé, prix catalogue réellement pratiqué). Un compare-at inventé pour créer une fausse remise = mensonge + illégal (droit conso EU : le prix de référence doit être le plus bas des 30 derniers jours).
   - Ancrage licite : comparer au coût du problème non résolu, au prix du concurrent (vrai, vérifiable), à un bundle vs unités séparées (les unités séparées étant réellement vendues à ce prix).
5. Finition : prix en x4,90 / x9 selon les codes de la niche (le BRIEF §7 dit si la niche est "premium" — un prix cassé fait fuir un persona premium). TTC, marché FR.

### b. Équation de valeur (référence : Hormozi, *$100M Offers*)

`Valeur perçue = (résultat rêvé × probabilité perçue) ÷ (délai × effort)`

Monter chaque levier **sans mentir** :

| Levier | Comment le monter honnêtement | Interdit |
|---|---|---|
| Résultat rêvé | verbaliser le désir du BRIEF (l'état final, pas le produit) — travail de [[02_CERVEAU_CREATION_ET_CONVERSION/copy]], l'offre le rend crédible | promettre un résultat que le produit ne donne pas |
| Probabilité perçue | garantie forte (§3.e), démonstration honnête, transparence totale, specs vérifiées | avis inventés, chiffres bidons, "prouvé par" sans preuve |
| Délai | annoncer le délai RÉEL de livraison (≤ 30 j, HALAL §6) et le premier bénéfice dès réception ; réduire le vrai délai (fournisseur plus rapide) plutôt que le maquiller | annoncer 7 j quand c'est 20 |
| Effort | guide d'utilisation inclus, produit prêt à l'emploi, retours simples (14 j EU) | minimiser un effort réel ("aucun montage" quand il y en a un) |

### c. Stack de valeur

Structure : **produit + bonus réels + garantie**, chaque bloc avec une valeur **justifiable**.

1. Bonus admissibles : guide PDF réellement rédigé, accessoire réellement inclus dans le colis, contenu (tutoriels, plan d'entretien), accès SAV prioritaire réel. Chaque bonus répond à une **objection ou douleur du BRIEF** — un bonus qui ne traite rien est du remplissage.
2. **Interdiction des "valeur 297 €" inventés** : une valeur affichée doit être justifiable — prix auquel l'élément est réellement vendu séparément, ou coût réel de l'équivalent sur le marché (vérifiable). Si on ne peut pas la justifier, on n'affiche **pas de chiffre** : on nomme le bonus et son bénéfice, point.
3. Le stack tient en une liste courte (3-5 blocs max). Un stack gonflé de bonus faibles dilue la valeur perçue au lieu de la monter.

### d. AOV (panier moyen)

| Mécanisme | Règle | Exécution Shopify |
|---|---|---|
| Bundle | produits complémentaires (résout le problème complet, pas juste "2 trucs ensemble") ; remise bundle réelle vs prix unitaires réels | produit bundle dédié ou collection `create-collection` |
| Quantité x2/x3 | remise croissante honnête (la remise x3 existe vraiment) ; pertinent seulement si le persona consomme/offre en multiple (le BRIEF le dit) | variantes ou codes `create-discount` |
| Order bump | 1 seul, petit prix (< ~30 % du produit principal), complémentaire évident, pré-décoché — jamais ajouté au panier à l'insu du client | section panier (thème) + produit dédié |
| Cross-sell | "complète ton [produit]" sur page produit + panier ; produits de la même collection | collections Shopify (`add-to-collection`) + sections recommandations du thème |

L'AOV se construit à l'offre, pas au checkout à coups de popups agressives (design arbitre l'UX ; `marketing-skills:popup-cro` côté design).

### e. Garantie (risk reversal)

**Principe : un store neuf n'a pas d'avis. La garantie remplace la preuve sociale absente** (HALAL §3 : on compense par la garantie et la transparence, pas par la fraude). Choisir selon la niche et la **preuve disponible à J0** (BRIEF §5) :

| Garantie | Quand | Condition |
|---|---|---|
| Satisfait ou remboursé 30 j | défaut : produit dont la qualité est vérifiée (échantillon testé) | on rembourse VRAIMENT, sans manœuvre (HALAL §7) |
| 60-90 j étendue | niche sceptique / sophistication haute / prix au-dessus des concurrents | taux de retour estimé soutenable au prix plancher |
| Garantie de résultat conditionnelle | seulement si le résultat est objectivement mesurable | conditions écrites claires, pas de piège |
| Retour 14 j seul (minimum légal EU) | produit à marge trop fine pour plus | ne jamais le présenter comme un avantage — c'est la loi |

La garantie choisie est un **coût** : l'intégrer au calcul du prix plancher (§3.a). Une garantie qu'on ne peut pas honorer financièrement est un mensonge différé.

### f. Urgence — RÉELLE ou aucune

Réf. 04_Conformité HALAL §4. L'urgence n'est pas obligatoire : **"aucune" est une réponse valide** et souvent la bonne pour un store neuf.

**Mécanismes autorisés (réels) :**
- Promo de lancement avec **date de fin vraie, annoncée, et respectée** — le code expire réellement à cette date (`create-discount` avec `endsAt`), et le prix remonte vraiment après.
- **Stock réellement limité** : quantité vérifiée chez le fournisseur, inventaire Shopify réglé sur le vrai chiffre (`set-inventory`) — l'affichage "il reste N" reflète l'inventaire réel.
- **Palier de prix qui montera vraiment** : prix early-bird documenté (date + nouveau prix notés dans le BRIEF et le 🗂️ DASHBOARD) et appliqué à l'échéance via `update-product`. C'est aussi ce qui fabrique un futur prix barré honnête (§3.a).

**Mécanismes INTERDITS (chacun = NO-GO immédiat au 05_SHIP GATE) :**
1. Compte à rebours qui se réinitialise au rechargement ou par visiteur.
2. Fausse rareté : "stock limité" sans limite réelle, "offre limitée" sans date de fin.
3. Faux "il reste 3" : compteur de stock déconnecté de l'inventaire réel.
4. "Promo qui se termine ce soir" reconduite chaque soir.
5. Faux compteur de visiteurs/acheteurs en direct ("12 personnes regardent ce produit").
6. Prix barré fabriqué pour la promo (jamais pratiqué) — recoupe §3.a.

Une promo à date de fin passée encore active = mensonge rétroactif : **caler un rappel de vérification à la date de fin** dans le DASHBOARD.

### g. Variantes A/B

Noter dans `variantes_ab` du BRIEF les hypothèses à tester à l'étape 9 (`marketing-skills:ab-test-setup`, exécuté par marketing) :

- **Prix** : 2 points max (ex. 29,90 € vs 34,90 €), jamais simultanément sur la même page (tester par période ou par canal — pas de prix différent selon le visiteur sur le même store, c'est opaque et risqué juridiquement).
- **Garantie** : 30 j vs 60 j (impact conversion vs coût retours).
- **Bundle** : bundle mis en avant vs unité + bump.
- Une variante = une hypothèse écrite (`si X alors conversion +Y pp parce que [champ du BRIEF]`) + la métrique de décision. Résultats → étape 10 → wiki (l'offre gagnante sert la niche suivante).

### h. Exécution Shopify (étape 6 — via Recette build Shopify (MCP))

| Élément d'offre | Outil MCP | Note |
|---|---|---|
| Prix + prix barré | `create-product` / `update-product` (`price`, `compareAtPrice`) | `compareAtPrice` renseigné UNIQUEMENT si §3.a le justifie |
| Code promo lancement | `create-discount` | code réel, date de fin réelle (`endsAt`), usage documenté dans le BRIEF |
| Bundles / cross-sell | `create-collection` + `add-to-collection` | collections = support des recommandations |
| Stock réel | `set-inventory` | jamais un chiffre décoratif |
| Palier de prix à échéance | `update-product` à la date notée | rappel DASHBOARD obligatoire |

Toujours `switch-shop` + `get-shop-info` avant d'écrire (multi-stores, CLAUDE.md).

## 3 bis. Bundles et upsells — le répertoire

Source : `wiki/sources/2026-08-12-guide-rayecom-free-debutant` §6.B et §6.D, label `asserted`. Le répertoire est utile ; sa justification déclarée — « rendre l'offre irrésistible », « le prospect doit avoir le sentiment de faire une excellente affaire » — demande une correction, voir l'encadré.

### Offres en volume

| Format | Mécanique | Où ça marche |
|---|---|---|
| 1 unité | prix de base, aucune remise | référence |
| **1+1** | deux unités au prix d'une | le plus courant |
| **2+2** | quatre unités, remise plus agressive | paniers moyens élevés |
| **2+1 offert** | la troisième unité est offerte | « offert » déclenche une perception de gain plus forte qu'une remise équivalente |
| **3+2 offert** | même logique, palier au-dessus | consommables, usage régulier |

Les offres en volume ne fonctionnent que sur des produits **réellement** consommés en plusieurs exemplaires. Proposer 3 unités d'un objet dont personne n'a besoin en triple ne monte pas le panier, ça abîme la crédibilité de l'offre.

### Offres avec cadeau

| Format | Coût réel | Condition |
|---|---|---|
| cadeau physique complémentaire au-delà d'un montant | COGS du cadeau | il doit **servir** au produit principal |
| **e-book** lié à la niche | quasi nul | il doit exister, être lisible et utile |
| cadeau + e-book | — | — |

> [!warning] « Valeur perçue » n'autorise pas « valeur affichée »
> La source recommande l'e-book parce que son « coût de production est quasi nul, mais la valeur perçue élevée ». La valeur perçue est un effet légitime d'une bonne offre. Elle devient un mensonge dès qu'on **chiffre** cette valeur sans qu'elle ait été pratiquée : annoncer « e-book d'une valeur de 47 € » alors qu'il n'a jamais été vendu 47 € est un prix de référence fictif, veto de `00_CERVEAU_MERE/04_Conformité HALAL`. Un cadeau s'annonce **offert**, sans prix inventé.

### Upsells post-achat

Deux formats, au moment où la carte est déjà sortie :

1. **Le même produit à prix réduit** — un clic, pas de ressaisie. Efficace sur les consommables.
2. **Le produit complémentaire** — il améliore le résultat du produit principal. L'argument s'écrit tout seul.

**Règle d'or de la source, à garder telle quelle** : la proposition doit sembler logique et **dans l'intérêt du client**. Un upsell forcé ou sans lien crée de la méfiance et génère des remboursements — il coûte plus qu'il ne rapporte.

**Trouver les produits complémentaires** : la section « fréquemment achetés ensemble » d'une marketplace révèle ce que le persona achète réellement autour du produit (source §8) `asserted`. C'est un signal d'usage réel, pas une supposition — il alimente aussi le § 1 du BRIEF.

### Ce que ces formats changent au calcul

Un catalogue à plusieurs bundles **n'a pas un seul seuil de rentabilité**. Le COGS et le prix moyens deviennent des **moyennes pondérées** par la répartition réelle des ventes. Deux cerveaux s'en servent et doivent utiliser la même pondération :

- média — `05_CERVEAU_META_ADS/Strategies_Achat_Media/Regles_Scaling_et_Budgets` § 2 bis ;
- CRO — `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/CRO_Panier_et_AB_Tests` § 2.

Une offre conçue ici sans transmettre sa structure de bundles rend les deux calculs faux en aval.

## 4. Skills

| Skill / outil (nom exact) | Quand |
|---|---|
| `marketing-skills:pricing-strategy` | §3.a — construction du prix, positionnement, plancher |
| `marketing-skills:marketing-psychology` | §3.b-c — leviers de valeur perçue, ancrage, aversion à la perte (dans les limites HALAL) |
| `marketing-skills:lead-magnets` | capture email pré-achat : le bonus d'entrée (guide, remise de bienvenue réelle) qui alimente la séquence de [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] §3.i |
| `marketing-skills:referral-program` | post-achat : parrainage à récompense réelle — préparé ici, activé à l'étape 9 |
| `marketing-skills:ab-test-setup` | §3.g — cadrage des variantes (exécution étape 9 par marketing) |
| MCP Shopify `create-discount` | codes promo réels avec date de fin réelle (§3.h) |

## 5. Anti-patterns halal

Réf. 04_Conformité HALAL — un cerveau qui propose une fausse urgence ou une fausse valeur a tort par définition. Chacun = NO-GO :

1. **Faux prix barré** : `compareAtPrice` jamais pratiqué (HALAL §4 + droit conso EU prix de référence 30 j).
2. **Fausse valeur de stack** : "valeur 297 €" qu'aucun marché ne justifie (HALAL §3 — chiffre sorti de nulle part).
3. **Faux compteur / fausse rareté** : liste complète §3.f (HALAL §4).
4. **"Gratuit" qui n'en est pas un** : "livraison gratuite" absorbée par un prix gonflé et présentée comme un cadeau, bonus "offert" facturé ailleurs, essai "gratuit" qui engage. Gratuit = réellement sans contrepartie cachée.
5. **Garantie vitrine** : garantie affichée qu'on n'a pas les moyens ou l'intention d'honorer (HALAL §7 — mensonge différé).
6. **Bump à l'insu** : produit ajouté au panier sans case cochée par le client.

## 6. Definition of done

- [ ] L'offre tient en **une phrase claire** : "[produit + stack] à [prix], garanti [garantie], [urgence réelle ou rien]" — dictable à [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] telle quelle.
- [ ] Prix ≥ plancher (calcul COGS + port + pub posé dans le dossier niche) et cohérent avec le prix psychologique du BRIEF.
- [ ] `prix_barre_justifie` : renseigné avec sa justification, ou vide.
- [ ] Stack : chaque bloc a une valeur justifiable ou pas de chiffre du tout ; chaque bonus traite une douleur/objection du BRIEF.
- [ ] Garantie définie (type, durée, conditions) et soutenable au prix plancher.
- [ ] `urgence_reelle` : mécanisme réel documenté (date de fin, stock vrai, palier daté) **ou "aucune"** — jamais vide, jamais flou.
- [ ] Variantes A/B notées avec hypothèse + métrique pour l'étape 9.
- [ ] Section `offre` du BRIEF écrite, chaque ligne citant son champ source ; 🗂️ DASHBOARD passé à `offre` fait → étape 4 (design).
