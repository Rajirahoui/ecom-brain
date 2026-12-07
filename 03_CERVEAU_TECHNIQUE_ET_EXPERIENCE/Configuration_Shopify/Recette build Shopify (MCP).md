---
type: ressource
title: Recette build Shopify (MCP) — store complet en brouillon, full-auto
updated: 2026-07-07
tags: [ecom, build, shopify, mcp, recette]
---

# 🔧 Recette build Shopify (MCP) — étape 6 du 📖 PLAYBOOK

> LA recette exécutée à l'étape 6 : construire le store complet **en brouillon**, full-auto via les outils MCP Shopify. Une seule étape manuelle dans tout le pipeline : Raji signe le lien de création du store (6.1). Tout le reste, Claude l'exécute.
> Entrées : BRIEF NICHE + Blueprint + Copy validés. Sortie : store DRAFT complet derrière mot de passe, prêt pour la passe SEO (étape 7) puis le 05_SHIP GATE.

---

## Pré-requis (bloquants — vérifier avant de toucher au MCP)

| # | Pré-requis | Où vérifier |
|---|---|---|
| 1 | `Niches/<niche>/BRIEF NICHE.md` statut `validé` (persona + offre remplis) | [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] rempli |
| 2 | `Niches/<niche>/Blueprint store.md` complet (pages, sections, tokens) | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] |
| 3 | `Niches/<niche>/Copy.md` complet — chaque bloc mappé à une section du blueprint | sortie étape 5 |
| 4 | Images produit générées via nanobanana (`gemini_generate_image` / `gemini_edit_image`) et conformes 04_Conformité HALAL : zéro visage d'homme, aucune femme, produit fidèle jamais déformé | `Niches/<niche>/assets/` |
| 5 | Ligne DASHBOARD à jour, statut `build` | 🗂️ DASHBOARD |

Un pré-requis manque → retour à l'étape correspondante du 📖 PLAYBOOK. On ne « comblera pas pendant le build ».

---

## 6.1 — Création du store (SEULE étape manuelle)

1. `get-new-store-previews` avec une description courte de la niche (angle du BRIEF, pas de jargon interne). Générer 2-3 variantes de description si les previews sont faibles.
2. Présenter les previews à Raji : thème, produits pré-installés, rendu. `get-storefront-generation` pour suivre une génération en cours, `claim-storefront-preview` si un preview doit être réclamé.
3. **Raji signe via le lien d'inscription du preview choisi** → le store réel existe. C'est la seule action manuelle du pipeline ; tout ce qui suit est full-auto.
4. Noter immédiatement dans 🗂️ DASHBOARD : nom du store, domaine `.myshopify.com`, niche associée. **Le mapping niche ↔ store vit dans le DASHBOARD, nulle part ailleurs.**

## 6.2 — Ciblage du store (avant TOUTE écriture)

1. `switch-shop` vers le store de la niche en cours.
2. `get-shop-info` → comparer nom + domaine avec la ligne DASHBOARD. **Correspondance exacte ou on s'arrête.**
3. Règle : une niche = un store. Erreur classique à bannir : écrire des produits de la niche A sur le store de la niche B parce qu'un `switch-shop` d'une session précédente traînait. **`get-shop-info` se relance en début de chaque session de build et après tout `switch-shop`.**

## 6.3 — Produits (DRAFT systématique)

Pour chaque produit du blueprint, `create-product` avec :

| Champ | Source | Règle |
|---|---|---|
| statut | — | **DRAFT, toujours.** Jamais ACTIVE au build. |
| titre | Copy.md | mot-clé principal du BRIEF inclus |
| description | Copy.md | 100 % vraie (matière, dimensions, origine réelles) — GATE HALAL |
| prix | BRIEF section offre | prix psychologique validé étape 3 |
| compare-at (prix barré) | BRIEF `prix_barre_justifie` | **uniquement si le prix barré est vrai** (prix réellement pratiqué avant) — sinon champ vide. GATE HALAL. |
| variantes | BRIEF/blueprint | tailles/couleurs réelles du fournisseur uniquement |
| SKU | convention `<NICHE>-<PROD>-<VAR>` | unique, traçable au fournisseur |
| images | `Niches/<niche>/assets/` | URLs si hébergées ; ordre = blueprint |
| alt text | Copy.md | descriptif + mot-clé (pré-travail étape 7) |
| poids | fiche fournisseur | réel — pilote les frais de port |

- **Upload direct d'images** (pas d'URL publique) : `fileCreate` via `graphql_mutation` — vérifier le schéma exact via `search_docs_chunks` d'abord (règle 6.5), puis attacher les fichiers au produit.
- Vérifier chaque création : `get-product` → statut DRAFT confirmé, prix, variantes, images présentes. `search_products` en fin de passe pour lister tout ce qui existe et croiser avec le blueprint (rien en trop, rien en moins).
- `update-product` pour toute correction — jamais recréer un doublon.

## 6.4 — Collections

Les collections = les pages d'atterrissage du blueprint, pas des grilles nues (critère SEO du SHIP GATE).

1. `create-collection` pour chaque collection du blueprint : titre + texte d'intro tirés de Copy.md.
2. Peuplement : `add-to-collection` (manuel) ou règles automatiques (par tag/type produit) si le blueprint le prévoit — préférer les règles automatiques quand la niche aura des produits ajoutés plus tard.
3. Vérifier : `get-collection` (contenu, texte d'intro en place), `search_collections` pour l'inventaire complet. `update-collection` pour corriger.

## 6.5 — Pages, menus, blog (GraphQL)

Pas d'outil dédié → `graphql_mutation`. **RÈGLE ABSOLUE : jamais deviner un schéma GraphQL.** Pour chaque mutation nouvelle :

1. `search_docs_chunks` — trouver la mutation et ses exemples officiels.
2. `graphql_schema` — vérifier champs/types exacts.
3. `validate_graphql_codeblocks` — valider le bloc AVANT exécution.
4. `graphql_mutation` — exécuter. Lire `userErrors` dans la réponse, pas seulement le code HTTP.

À créer :

- **Pages légales FR/EU** (contenu = Copy.md) : mentions légales · CGV · politique de retour (rétractation 14 j EU) · politique de confidentialité (RGPD) · page livraison (délai ≤ 30 j + transparence sur-commande — GATE HALAL).
- **Pages contenu** du blueprint (à propos, FAQ, guide).
- **Menus** : menu principal + footer selon le blueprint (le footer porte les liens légaux).
- **Blog** si le blueprint en prévoit un (articles = étape 7/9, pas ici).

Les lectures de contrôle passent par `graphql_query` (même règle de validation pour toute requête non triviale).

## 6.6 — Thème

- Settings du thème (couleurs, typo, espacements) = design tokens du blueprint (cf [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]]), appliqués via `graphql_mutation` quand l'API le permet (même protocole de validation qu'en 6.5 — `search_docs_chunks` sur les capacités theme/OS 2.0 d'abord).
- Sections de la home : ordre et contenu selon le blueprint, textes de Copy.md.
- **Ce qui n'est pas faisable par API** (réglages theme editor non exposés, réorganisation fine de sections) : le lister explicitement dans `Niches/<niche>/Build — reste manuel.md` pour Raji, avec la valeur exacte à saisir. Objectif : liste la plus courte possible — tout ce qui peut passer par l'API y passe.

## 6.7 — Réglages commerce

| Réglage | Valeur | Règle |
|---|---|---|
| Livraison | délai affiché ≤ 30 j ET tenable | GATE HALAL — affiché page livraison + page produit |
| Zones d'expédition | France d'abord, EU selon BRIEF | tarifs = coûts réels fournisseur + marge port |
| TVA / prix | prix TTC, taxes incluses (marché FR/EU) | vérifier le réglage « inclure la TVA dans les prix » |
| Paiement | Shopify Payments + PayPal + paiement express | si activation manuelle requise → checklist datée pour Raji dans `Build — reste manuel.md` |
| Inventaire | `set-inventory` : **stock réel uniquement** | jamais de stock gonflé ni de fausse rareté — GATE HALAL. `get-inventory-levels` pour contrôler. |

## 6.8 — Promo de lancement

- `create-discount` : code réel (ex. `LANCEMENT10`), pourcentage tiré de la section offre du BRIEF, **date de fin réelle et respectée** (mécanisme `urgence_reelle` du BRIEF — jamais de compte à rebours bidon, GATE HALAL).
- Le code et sa date de fin partent dans Copy.md/annonce ET dans le DASHBOARD (pour que la date soit tenue).

## 6.9 — Mode brouillon (état de sortie de l'étape 6)

État obligatoire à la fin du build :

- [ ] Tous les produits en **DRAFT** (contrôle : `search_products` + `get-product` par échantillon)
- [ ] Store **sous mot de passe** (protection storefront active)
- [ ] Rien d'indexable, rien d'achetable publiquement

**Bascule live — étape 8 uniquement, APRÈS SHIP GATE 5/5 GO + GO explicite de Raji :**

1. `bulk-update-product-status` → ACTIVE sur les produits validés.
2. Retirer le mot de passe du store.
3. DASHBOARD → statut `live`, date notée.

Aucune de ces deux actions ne s'exécute à l'étape 6, jamais.

---

## Étape 10 — Feedback loop (analytics → wiki)

À J+7 et J+30 après le live, `run-analytics-query` (ShopifyQL). Exemples concrets :

```shopifyql
FROM sessions SHOW sessions, conversion_rate GROUP BY day SINCE -30d
```
```shopifyql
FROM sales SHOW total_sales, orders, average_order_value GROUP BY day SINCE -30d
```
```shopifyql
FROM sales SHOW total_sales, net_quantity GROUP BY product_title SINCE -30d ORDER BY total_sales DESC LIMIT 10
```
```shopifyql
FROM sessions SHOW sessions, conversion_rate GROUP BY referrer_source SINCE -30d ORDER BY sessions DESC
```

Compléter par `list-orders` / `get-order` (détail commandes) et `list-customers` (récurrence). Export des résultats → `raw/` (fichier daté) → ingest wiki (mode INTELLIGENCE, cf CLAUDE.md · index) : offre qui convertit, top produits, source de trafic gagnante. Le store N+1 part plus intelligent.

---

## Erreurs courantes (à bannir)

| Erreur | Conséquence | Parade |
|---|---|---|
| Écrire sur le mauvais store | produits de la niche A pollués chez B, nettoyage pénible | `get-shop-info` avant toute écriture + après chaque `switch-shop` ; croiser avec le mapping 🗂️ DASHBOARD |
| Schéma GraphQL deviné | mutation qui échoue ou écrit à moitié, `userErrors` ignorées | toujours `search_docs_chunks` → `graphql_schema` → `validate_graphql_codeblocks` avant `graphql_mutation` |
| Produit créé ACTIVE par accident | produit visible/achetable avant SHIP GATE | statut DRAFT explicite à chaque `create-product` + contrôle `search_products` en fin de passe |
| Compare-at fictif | prix barré mensonger = GATE HALAL violé | compare-at seulement si `prix_barre_justifie` du BRIEF est rempli et vrai |
| Stock inventé | fausse rareté = GATE HALAL violé | `set-inventory` = stock réel fournisseur uniquement |
| Oubli du mapping DASHBOARD | session suivante ne sait plus quel store = quelle niche | noter store + domaine dans le DASHBOARD dès 6.1, avant tout build |
| Doublon de produit au lieu d'update | catalogue incohérent | `search_products` avant création ; correction = `update-product` |

---

## Vérification de bout en bout (avant de déclarer l'étape 6 finie)

1. Store en mode brouillon : passer le mot de passe via le navigateur (skill `playwright-cli`).
2. Parcours complet : home → collection → page produit → ajout panier → checkout jusqu'à l'écran de paiement (commande test Shopify si activée — puis l'annuler).
3. Screenshots à chaque écran (mobile + desktop) → `Niches/<niche>/screenshots/` — ils servent de pièces au 05_SHIP GATE (étape 8).
4. Contrôler pendant le parcours : frais de port annoncés avant checkout, délai ≤ 30 j visible, pages légales accessibles depuis le footer, zéro lien mort, zéro placeholder.
5. MAJ 🗂️ DASHBOARD (statut `build` → `seo`) + entrée 📜 Journal sessions. Étape suivante : passe SEO (📖 PLAYBOOK étape 7).

---

## Depuis une maquette validée

> Suivie par la tâche Mac de Cortex quand Raji a validé `Niches/<niche>/maquette/v<N>/` (recette : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant)]]). Les 6.1 à 6.9 restent vraies ; cette section dit comment les appliquer quand la maquette tient lieu de blueprint. Sortie : un thème non publié, des produits en `DRAFT`, le store sous mot de passe. Jamais de publication ni de produit `ACTIVE` : c'est le SHIP GATE et le GO de Raji.

1. **Arrêts, sans rien écrire** : le dossier `maquette/v<N>/` manque, le `BRIEF NICHE.md` manque, ou le store relié n'est pas celui de la niche. `switch-shop` puis `get-shop-info` avant toute écriture (6.2).
2. **Images d'ambiance d'abord**, par [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)]] : une référence par image, produit gardé 1:1, gate HALAL (aucune femme), rangées dans `Niches/<niche>/assets/`. Une référence manquante : le cadre reste un aplat, on le signale.
3. **Thème** : si un thème `Cortex maquette v*` ou des produits `DRAFT` de cette niche existent déjà (version validée précédente), les mettre à jour au lieu d'en créer de nouveaux (`productSet` n'est pas idempotent : passer l'id). Sinon `themeDuplicate` du thème Horizon du store, attendre `processing` à `false` (la copie est asynchrone, tout fichier poussé avant est écrasé), renommer en `Cortex maquette v<N>`. Ne jamais écrire sur le thème `MAIN`.
4. **Toutes les planches de la toile** (`canvas.json`, depuis le 30/11) : une planche de page devient un template ou ses sections, une planche de composant (menu ouvert, tiroir panier, barre d'achat collante, pied de page) devient un snippet, chaque page légale devient une page Shopify. **Sections** : découpées depuis les `.dc.html` par équilibrage des `div`, une section par bloc de la maquette. Mêmes pièges que la build par API (assets servis minifiés, `themeFilesUpsert` plafonné et visible au second push, section écrite avant son template JSON, nettoyage de copy jamais sur du code).
5. **Produits** : `productSet` en `DRAFT`, prix, variantes et photos réels du fournisseur (6.3). Chaque photo fournisseur est regardée avant le push : une photo montrant une femme est écartée (veto HALAL). Un visage d'homme reste permis, jamais présenté comme client.
6. **Pages et politiques** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Pages légales (gabarits FR)]]. Store sous mot de passe (6.9).
6 bis. **Maquette calquée** (la consigne nomme le relevé `Niches/<niche>/teardown/<domaine>/<date>/`) : ses captures servent de références de mise en scène pour l'img2img, avec nos vraies photos comme produit. Avant chaque push du thème : `python3 _Scripts/maquette_store.py verifier-theme <dossier local du thème> --calque <relevé>`. Refus : un fichier de `teardown/` copié dans le thème, une référence à `teardown/`, une capture du concurrent (même octets), son nom ou son domaine. Un refus se corrige, il ne se contourne pas.
7. **Fin** : une ligne « Aperçu : https://<boutique>.myshopify.com/?preview_theme_id=<id> » (le domaine myshopify, jamais le domaine public), les captures du rendu réel `apercu-ordinateur.webp` (1440) et `apercu-telephone.webp` (390) déposées dans `$CORTEX_RELAIS_SORTIE` (Cortex les montre sur la carte), et la liste de ce qu'il reste au SHIP GATE (`00_CERVEAU_MERE/05_SHIP GATE`).
8. **Perf après le code** : sur le Chrome du relais (port 9444, session admin Shopify ouverte), mesurer l'aperçu puis une page `/products/<un handle>` de l'aperçu :
   ```
   npx -y lighthouse@12 "<aperçu>" --port=9444 --disable-storage-reset --only-categories=performance --output=json --output-path="$TMPDIR/cortex-perf-accueil.json" --quiet
   npx -y lighthouse@12 "<aperçu produit>" --port=9444 --disable-storage-reset --only-categories=performance --output=json --output-path="$TMPDIR/cortex-perf-produit.json" --quiet
   python3 _Scripts/maquette_store.py perf --accueil "$TMPDIR/cortex-perf-accueil.json" --produit "$TMPDIR/cortex-perf-produit.json" --apercu "<aperçu>" --sortie "$CORTEX_RELAIS_SORTIE/toile/perf.json"
   ```
   - Seuils : LCP 2,5 s au plus (accueil et produit), page produit 2 Mo au plus, zéro erreur console.
   - L'aperçu s'ouvre sur la page de mot de passe : taper le mot de passe du store dans ce Chrome (carte de garde-fou), puis relancer les deux mesures. S'il y tombe encore, `perf.json` dit `a_mesurer` et la porte Perf reste « inconnu ».
   - Ne rien corriger de ce que la mesure relève : Raji choisit dans Cortex.

---

## Mise en ligne (tâche Cortex)

> Suivie par la tâche `mise_en_ligne` de Cortex, lancée depuis l'onglet Contrôles après SHIP GATE 5/5 et le GO écrit de Raji. Seul endroit où un thème se publie, où des produits passent `ACTIVE` et où le mot de passe tombe.

Avant tout, sans rien écrire : `switch-shop` puis `get-shop-info` ; un store qui n'est pas celui de la niche (mapping dans `🗂️ DASHBOARD.md`) arrête tout. Trois gestes, dans cet ordre, chacun relu avant d'être fait (« Reprendre » ne refait rien de fait) :

1. **Thème** : lire `theme(id: "gid://shopify/OnlineStoreTheme/<theme>") { role }`. `MAIN` : déjà fait. Sinon `theme_publish`, puis relire jusqu'à `MAIN`.
2. **Produits** : lire `products(first: 100, query: "status:draft") { nodes { id title } }`, toutes les pages (100 par page : le connecteur refuse au-delà). Aucun : déjà fait. Sinon tous en `ACTIVE` en un seul appel `bulk-update-product-status` (une carte, qui les liste), puis relire jusqu'à zéro `DRAFT`.
3. **Mot de passe** : lire `onlineStore { passwordProtection { enabled } }`. `false` : déjà fait. L'API Admin ne le retire pas : dans le Chrome du relais, ouvrir `https://admin.shopify.com/store/<handle>/online_store/preferences`, décocher la protection, enregistrer, relire jusqu'à `false`. Le garde-fou demande une carte pour toute action sur cette page.

- Après le 3 seulement : `statut: live` et `live_depuis: <AAAA-MM-JJ>` dans le frontmatter de `Niches/<niche>/_index.md`. Rien d'autre dans le vault.
- Un geste échoue ou une carte est refusée : s'arrêter, dire lequel, ne rien écrire dans le vault. Le store n'est pas public tant que le 3 n'est pas fait.
- Livrable : une ligne par geste, « fait » ou « déjà fait ».

---

## Retouche (tâche Cortex)

> Suivie par la tâche `code` d'une niche déjà en ligne (Cortex la marque `retouche`), puis par la tâche `publier_theme`. Le store est public : la retouche se code sur une copie, jamais sur le thème en ligne.

**Coder la retouche** (tâche `code`) :
- Jamais d'écriture dans le thème `MAIN`, ni sur les produits, ni sur le mot de passe.
- Avant toute écriture : lire `themes(first: 50) { nodes { id role } }`. À 19 thèmes ou plus, s'arrêter avec « Le store a déjà N thèmes, Shopify en garde 20 : supprime un thème non publié dans Shopify avant la retouche. »
- `themeDuplicate` du thème `MAIN`, nommé « Retouche v<version> » (champ de retour `newTheme`).
- Relire `theme(id) { processing }` jusqu'à `false` avant de pousser : la copie continue après la réponse et écraserait les fichiers poussés.
- Pousser le code de la version dans cette copie, puis relire la taille distante des fichiers poussés.
- Aperçu, Perf et `perf.json` comme pour un build (§ Depuis une maquette validée).
- Ne rien publier : la publication est la tâche `publier_theme`, avec sa carte.

**Publier un thème** (tâche `publier_theme`, « Publier la retouche » ou « Remettre l'ancien ») :
- Avant tout, sans rien écrire : `switch-shop` puis `get-shop-info`, comme pour la mise en ligne.
- Lire l'id du thème `MAIN`, puis `theme(id) { role processing }` du thème demandé. Introuvable ou `processing: true` : s'arrêter et le dire. Déjà `MAIN` : déjà fait.
- Sinon `theme_publish` (la carte de garde-fou attend l'accord de Raji), puis relire jusqu'à `MAIN`.
- Écrire « Ancien thème : <id numérique du MAIN lu avant> » sur sa propre ligne : c'est ce que « Remettre l'ancien » republie.
- Ne jamais supprimer l'ancien thème.

---

## Microsoft Clarity

> Mesure du comportement (défilement, clics morts, clics de rage, retours rapides), lue par Cortex dans l'onglet En ligne. Rien n'est collecté avant l'accord du visiteur.

- Un projet Clarity par store.
- Jeton : dans Clarity, Paramètres, Exportation de données, « Générer un jeton ». Raji le colle dans Cortex, Réglages, ligne Microsoft Clarity, avec l'ID du projet.
- Dans Clarity, Paramètres, Configuration : cookies désactivés par défaut.
- Jamais l'app Clarity de l'App Store Shopify : sa doc ne gère ni le bandeau cookies ni la Customer Privacy API.
- Réglage de thème `cx_clarity` (type texte, libellé « Clarity : ID du projet ») dans `config/settings_schema.json`. Raji y colle l'ID dans Personnaliser. Une retouche duplique le thème, et le réglage suit.
- Snippet `snippets/cx-clarity.liquid`, rendu dans `layout/theme.liquid` juste avant `</body>`. Il ne charge Clarity qu'une fois l'analyse acceptée dans le bandeau (Customer Privacy API de Shopify, `loadFeatures` version `1.0`) :

```liquid
{%- if settings.cx_clarity != blank -%}
<script>
(function () {
  var id = {{ settings.cx_clarity | json }}, fait = false;
  function charger() {
    if (fait) return; fait = true;
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, "clarity", "script", id);
    window.clarity("consentv2", { ad_Storage: "denied", analytics_Storage: "granted" });
  }
  function verifier() { var p = window.Shopify && window.Shopify.customerPrivacy; if (p && p.analyticsProcessingAllowed()) charger(); }
  document.addEventListener("visitorConsentCollected", function (e) { if (e.detail && e.detail.analyticsAllowed) charger(); });
  if (window.Shopify && window.Shopify.loadFeatures) window.Shopify.loadFeatures([{ name: "consent-tracking-api", version: "1.0" }], function (err) { if (!err) verifier(); });
})();
</script>
{%- endif -%}
```

- Vérification : refuser le bandeau puis recharger, aucune requête vers `clarity.ms` dans l'onglet Réseau. Accepter : `clarity.ms/tag/` part.
- Un store déjà en ligne reçoit le snippet à sa prochaine retouche.

---

## Brouillon sans tap : pousser_brouillon.py

> Suivi par la tâche Mac de Cortex (chantier `brouillon`). Contrat JSON et arrêts : `02_CERVEAU_CREATION_ET_CONVERSION/Recette métiers (Assistant)` § 7, en texte (autre cerveau). Décision de Raji du 2026-11-23 : ce script est le **seul** chemin d'écriture Shopify sans tap ; le MCP Shopify, une mutation GraphQL à la main, `curl` ou tout autre script restent interdits dans ce chantier.

```
python3 _Scripts/pousser_brouillon.py <niche> fiches|images|pages|faq [--ecrire] [--seul <handle>] [--theme <gid>]
```

- **Entrées** : `Niches/<niche>/offre.json`, `copy.json`, `images-<handle>.json`, déjà validés par `verifier_metier.py`.
- **À blanc par défaut** : toutes les lectures, aucune mutation. `--ecrire` écrit. `--seul <handle>` limite à un produit.
- **Quoi** : `fiches` crée le produit en `DRAFT` quand le handle n'existe pas, le remplit sinon (jamais un second produit) ; `images` pose les médias dans l'ordre avec les alt de `copy.json` ; `pages` crée des pages non publiées ; `faq` écrit la FAQ en métachamp.
- **Refus** (code 1, ligne `refus: <raison>`, trace dans `Niches/<niche>/brouillon.json`) : boutique du jeton différente du `store_url` de `_index.md` ; mot de passe de la vitrine non confirmé ; un produit `ACTIVE` existe ; thème cible `MAIN` ou inconnu ; copy refusée par `_Scripts/regles_copy.py`. Une lecture à `null` est un refus, jamais un passage.
- **Jamais** : `status: ACTIVE`, prix barré, remise, publication de produit ou de thème, page publiée. Les documents de mutation sont des constantes du script.
- **Sauvegarde datée** avant toute écriture : `Niches/<niche>/brouillon/backup-<AAAA-MM-JJTHHMM>.json`, relecture après, diff dans `brouillon.json`.
- Un refus est dit tel quel dans le compte rendu ; on ne le contourne pas par un autre outil. Passage en ligne : étape 8 uniquement (6.9).
