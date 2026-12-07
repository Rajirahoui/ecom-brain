---
type: methode
title: Teardown concurrents — la recette complète (FR + international)
cerveau: TECHNIQUE
updated: 2026-11-30
tags: [teardown, concurrents, funnel, carousel, ads, benchmark]
aliases:
  - Teardown
  - Recette teardown
---

# 🔬 Teardown concurrents (recette)

> **Quand** : étape 1b du pipeline — juste après le GO d'intake (étape 1), avant le BRIEF. Une seule passe par niche.
> **Pourquoi si tôt** : les livrables nourrissent l'aval — bundles/prix → offre (étape 3), structures/patterns → blueprint (étape 4), carousels/angles → ads (étape 9). Un scrape, trois usages, zéro re-passe.
> **Entrées** : mots-clés têtes de la niche (grille d'intake, étape 1) + accès TrendTrack + VPN.
> **Sorties** : § 6 — wiki (patterns cumulatifs) + `Niches/<niche>/` (application).
> Hub : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE|Cerveau TECHNIQUE]]. Gabarit de capture : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]].

---

## 0. Règles transverses (avant de scraper quoi que ce soit)

1. **On adapte des structures, on ne contrefait pas.** Ordre de sections, mécanique d'offre, concept de carousel = adaptables. Textes copiés mot à mot, images d'autrui, logo/nom approchant = contrefaçon, gate HALAL, interdit.
2. **On note les patterns de preuve sociale, on n'en invente jamais.** Voir 10 concurrents afficher 4,8★ ne nous autorise aucun avis tant qu'on n'en a pas de vrais.
3. **Mécaniques d'urgence relevées ≠ adoptées.** Compteurs et stocks mensongers sont notés comme pattern marché puis rejetés — seule l'urgence réelle passe le gate.
4. **Anti-ban Playwright** (soft-ban Google déjà subi) : 8-15 s entre requêtes SERP · max ~10 requêtes SERP par pays par session · consentement accepté une fois par session · arrêt immédiat si captcha → on repasse plus tard, on ne force pas.
5. Toute donnée relevée = **datée + sourcée (URL)**. Un teardown vieillit ; la date fait partie de la donnée.

## 1. Bloc A — Identifier les 10 concurrents FR

| # | Source | Méthode | Sortie |
|---|---|---|---|
| 5 | SERP Google FR | `mcp ubersuggest serp_analysis` sur 2-3 mots-clés têtes (locId 2250) ; domaines récurrents sur ≥2 mots-clés d'abord | 5 domaines |
| 5 | TrendTrack | API Bearer (`~/.trendtrack.env`) : shops de la niche triés trafic + dépense pub + croissance (quota : shops/query = 20) | 5 domaines |

**Exclusions** : marketplaces (Amazon, Cdiscount, Etsy, ManoMano…) — structures non comparables à un store mono-marque. Doublons SERP∩TrendTrack = un seul slot, compléter avec le suivant.

**Sortie** : tableau 10 lignes — domaine, source, mots-clés/métriques d'entrée, date.

## 2. Bloc B — Funnel A→Z par concurrent FR (checklist fixe, rien d'oublié)

Playwright, mobile 375 px d'abord (le desktop en second). Par concurrent, **dans cet ordre**, une [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)|grille]] remplie par site :

1. **Home** — ordre exact des sections, above-the-fold (promesse, visuel, CTA), éléments de réassurance et leur position, navigation (nb d'entrées, logique).
2. **Collection phare** — tri par défaut, badges (« best-seller », « -20 % »), filtres, densité de grille.
3. **Fiche produit** — ordre des blocs (galerie → titre → prix → variantes → CTA → réassurance → description → preuve → FAQ…), prix barré, **bundle proposé et sa mécanique** (x2/x3, dégressif, lot), garantie, délai annoncé, preuve sociale (type, volume, emplacement — pattern noté, jamais copié).
4. **Ajout panier → panier** — upsells in-cart, cross-sells, **seuil de livraison offerte** et sa barre de progression, codes promo visibles.
5. **Checkout (sans payer, arrêt avant paiement)** — nb d'étapes, champs demandés, réassurance paiement, options de livraison et prix.
6. **Synthèse offre** — prix psychologique pratiqué, bundle le plus poussé, mécanique de remise dominante, mécanique d'urgence (réelle ou mensongère — noter laquelle).

Screenshots : home + fiche produit + panier par concurrent → `Niches/<niche>/teardown/screenshots/`.

**Limite assumée** : upsells post-achat invisibles sans acheter. Option achat test (15-40 €) chez 1-2 leaders : décision par niche, jamais par défaut.

## 3. Bloc C — Créas pub des 10 FR (carousels surtout)

Sources publiques, Playwright :
- **Meta Ad Library** (facebook.com/ads/library) — par page/domaine, filtre France.
- **Google Ads Transparency Center** (adstransparency.google.com) — même filtre.

Par concurrent, relever les pubs **actives** et surtout les **anciennes encore actives** (longévité ≥ 2-3 mois = proxy « rentable » — personne ne paie 3 mois une pub qui perd).

Par carousel : **structure slide par slide** — rôle de chaque slide (hook / problème / bénéfice / preuve / offre / CTA), texte posé sur l'image (mot à mot, comme donnée), type de visuel (produit seul, contexte, avant/après, infographie), format, angle général, nb de slides. Grille dans le [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)|gabarit]] § C.

## 4. Bloc D — Benchmark international (US · UK · DE · IT · ES)

Les marchés matures ont 6-12 mois d'avance : leurs patterns gagnants arrivent en France ensuite. On va les chercher à la source.

1. **Traduire le mot-clé tête** dans la langue du pays — jamais littéralement seul : valider avec `mcp ubersuggest google_suggestions` (locId du pays) ou l'autocomplete Google in-country via Playwright. Le vrai terme de recherche ≠ la traduction du dictionnaire (« maroquinerie homme » → *men's leather bag*, pas *men's leather goods store*).
2. **SERP via VPN + Playwright** : basculer le VPN sur le pays (switch manuel — si le VPN a une CLI, noter la commande ici), Google en `hl`/`gl` du pays, relever le top organique + shopping ads. Garde-fous anti-ban § 0.4.
3. **Top 3 par pays** (marketplaces exclues, mêmes règles que bloc A) = 15 concurrents internationaux max.
4. **Test des 10 % — le déclencheur d'adaptation libre.** Par concurrent international : `mcp ubersuggest domain_top_countries` → part du trafic venant de France.
   - **< 10 % FR → non déployé en France** : le marché FR n'a jamais vu ses structures, carousels, angles → **adaptation libre** (dans les limites du § 0.1 — structures et concepts, jamais copie 1:1 des assets).
   - **≥ 10 % FR → présent en France** : traité comme concurrent direct → inspiration + différenciation obligatoire.
5. **Capture légère** (pas de funnel complet) : home + fiche produit + créas Ad Library/Transparency du pays. Relever aussi le **langage marketing** — formules de promesse, ton, angles culturels (la réassurance allemande ≠ l'émotion italienne).

**Sortie** : top 3 par pays avec tag `<10% FR` / `≥10% FR`, grilles légères, carousels relevés.

## 5. Bloc E — Agrégation

Sur l'ensemble FR (10 complets) + international (≤15 légers) :

| Fréquence du pattern | Statut | Décision |
|---|---|---|
| ≥ 6/10 FR | **standard marché** | adopté au blueprint (sauf conflit HALAL/Brand) |
| 3-5/10 FR | courant | arbitré au blueprint selon le BRIEF |
| ≤ 2/10 FR | différenciateur | évalué : avantage réel ou bizarrerie ? |
| International `<10% FR` uniquement | **inédit en France** | candidat prioritaire à l'adaptation |

Même logique pour les carousels : structures récurrentes (ex. hook problème → 3 bénéfices → preuve → offre) = base ; structures inédites `<10% FR` = candidats différenciants.

## 6. Sorties (double destination, rien ailleurs)

**Wiki (mode INTELLIGENCE — format et conventions : `wiki/_SCHEMA`)** :
- 1 note teardown par concurrent (FR et international).
- 1 note « patterns marché <niche> » agrégée.
- 1 note « structures carousel <niche> » — les concepts, cross-niches réutilisables.
- Données par pays archivées (mots-clés localisés, top 3, tags 10 %) — servira une expansion Shopify Markets future.

**Niche (`Niches/<niche>/teardown/`)** :
- `Patterns marché.md` — consommé par l'offre (étape 3) et le blueprint (étape 4) ; chaque adoption citera son pattern source.
- `Brief carousels.md` — structures gagnantes + textes types + angles, consommé à l'étape 9.
- `screenshots/` — preuves datées.

**Génération des carousels de NOTRE produit (étape 9, pas ici)** : Raji choisit 2-3 concepts dans `Brief carousels.md` → génération `nanobanana` avec notre produit, slide par slide selon la structure choisie — **gate HALAL sur chaque image : zéro visage d'homme visible, aucune femme, produit fidèle**, zéro claim inventé sur les textes. Rien ne se génère avant le choix de Raji.

### 6 bis. Relevé d'une boutique à calquer (tâche Cortex, depuis le 2026-11-30)

Quand Raji choisit « Calquer une boutique » dans une demande de maquette, Cortex propose une tâche de relevé sur **une** boutique. Elle suit les règles du § 0 (anti-ban : règle 4) et écrit une sortie structurée, lue ensuite par la maquette et par les contrôles de copie :

- Dossier : `Niches/<niche>/teardown/<domaine>/<AAAA-MM-JJ>/`. Un relevé de moins de 30 jours est réutilisé, pas refait.
- Pages : accueil, collection phare, fiche produit phare, panier. Chaque page en 390 puis en ordinateur (1440). Arrêt avant le paiement : jamais l'adresse ni la carte.
- Captures : `<page>-390.webp` et `<page>-ordinateur.webp` (page : accueil, collection, produit, panier).
- `sections.json`, au schéma fixe ci-dessous, relu tel quel par Cortex (onglet Calquer, bibliothèque de sections) :

  ```json
  { "marque": "Nom affiché",
    "pages": { "accueil": [ { "id": "hero", "nom": "Hero", "role": "accroche", "angle": "…", "promesse": "…", "mecanique": "…" } ] } }
  ```

  - `marque` : le nom affiché par la boutique, non vide.
  - `pages` : un objet dont les clés sont prises parmi `accueil`, `collection`, `produit`, `panier` (au moins une) ; chaque page porte ses sections dans l'ordre, de 1 à 40.
  - Chaque section a exactement les clés `id`, `nom`, `role`, `angle`, `promesse`, `mecanique`. `id` : minuscules, chiffres et tirets, 40 caractères au plus, unique dans sa page. `nom` : non vide, 60 caractères au plus. `angle`, `promesse`, `mecanique` : textes de 300 caractères au plus, vides permis.
  - `role`, un seul parmi :
    - `accroche` : bannière d'ouverture, promesse principale ;
    - `produits` : grille ou carrousel de produits ;
    - `benefices` : pourquoi l'acheter ;
    - `preuve` : labels, presse, chiffres sourcés ;
    - `avis` : avis ou témoignages clients, notes, compteurs d'avis (jamais repris par la maquette) ;
    - `offre` : prix, lot, remise, garantie mise en avant ;
    - `reassurance` : livraison, retours, paiement, service ;
    - `faq` : questions fréquentes ;
    - `histoire` : la marque, l'atelier ;
    - `contenu` : guide, conseils, vidéo ;
    - `navigation` : menu, fil d'Ariane, pied de page ;
    - `autre`.
  - Vérifier avec `python3 _Scripts/maquette_store.py verifier-releve Niches/<niche>/teardown/<domaine>/<date>/` jusqu'à zéro faute, avant la copie vers `$CORTEX_RELAIS_SORTIE/toile/`.
- `textes.json` : les textes relevés, datés et sourcés (page, section, date). C'est une donnée de contrôle : la maquette n'en reprend jamais 8 mots de suite.
- `ecarts.json` : ce qui ne passe pas le gate HALAL ou le droit d'auteur (photos, avis, compteurs, fausse urgence, image avec une femme), avec la raison.
- Les mêmes fichiers sont copiés dans `$CORTEX_RELAIS_SORTIE/toile/` : Cortex les garde dans son bucket privé, ils ne vont jamais dans un thème.

Valider le relevé lance la maquette calquée (`Design_et_UX/Recette maquette store (Assistant)`).

Contrôle de la maquette calquée : `python3 _Scripts/maquette_store.py verifier <maquette> --calque Niches/<niche>/teardown/<domaine>/<date>/`. Faute : 8 mots de suite repris de `textes.json` (casse, ponctuation et espaces ignorés), une planche qui référence `teardown/`, le nom (`marque`) ou le domaine du concurrent, une note, un nombre d'avis ou un compteur sans source. Cortex refait les deux premiers contrôles de copie (8 mots, nom ou domaine) côté serveur, et Valider reste bloqué tant qu'il en reste un.

## 7. Definition of done

- [ ] 10 concurrents FR identifiés (5 SERP + 5 TrendTrack), marketplaces exclues, tableau daté.
- [ ] 10 grilles funnel complètes (6 points), screenshots archivés.
- [ ] Créas relevées sur les 10 FR, carousels décomposés slide par slide, longévité notée.
- [ ] 5 pays balayés : mot-clé localisé validé, top 3, test des 10 % fait sur chacun, capture légère + créas.
- [ ] Agrégation § 5 produite : standards / courants / différenciateurs / inédits `<10% FR`.
- [ ] Doubles sorties écrites : wiki (notes) + `Niches/<niche>/teardown/` (Patterns marché, Brief carousels, screenshots).
- [ ] Zéro violation § 0 : pas de copie 1:1, pas d'avis relevés-réutilisés, urgences mensongères notées-rejetées.

## 8. Anti-patterns

1. **Scraper sans grille** — « je regarde et je note ce qui me frappe ». Ce qui frappe ≠ ce qui revient. La grille d'abord.
2. **Copier le n°1 au lieu d'agréger les 10.** Le n°1 a peut-être raison malgré sa page, pas grâce à elle. Seule la récurrence fait le pattern.
3. **Prendre une pub récente pour une pub gagnante.** Sans longévité, une créa n'a rien prouvé.
4. **Traduire le mot-clé littéralement** et analyser la mauvaise SERP du pays.
5. **Sauter le test des 10 %** et « s'inspirer fort » d'un site que tout le marché FR connaît déjà.
6. **Générer les carousels pendant le teardown** — la génération attend le choix de Raji, étape 9.
7. **Forcer après un captcha** — c'est la route vers le ban qui coûte toutes les sessions suivantes.
