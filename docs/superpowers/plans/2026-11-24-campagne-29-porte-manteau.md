# Campagne 29 (porte-manteau, réf. Maison Rivet) : plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** verdict tranché sur le porte-manteau (ligne de référence) + 20 à 30 têtes de déco fonctionnelle mesurées à la grille Google, livrées en `Synthèse.md`, `Recherche.xlsx`, `candidats.json`.

**Architecture :** pas de code nouveau. Relevés navigateur et API → fichiers bruts datés dans `_donnees/` → `rows.json` + `fiches.json` → les deux scripts existants écrivent le classeur et `candidats.json`, et les vérifient.

**Outils :** Ubersuggest MCP (locId 2250, `fr`), Playwright (SERP, Shopping, Transparency, Trends, enseignes), Chrome visible (fiches AliExpress), `curl` (`/products.json`), `_Scripts/build_recherche.py`, `_Scripts/candidats_json.py`.

**Spec :** `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-24 - Campagne 29 (porte-manteau, réf Maison Rivet)/Plan.md`

`$C` = `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-24 - Campagne 29 (porte-manteau, réf Maison Rivet)`

## Global Constraints

- Grille Google : tête ≥ 8 000 et grappe ≥ 30 000 · intention transactionnelle ou commerciale · SD ≤ 35 · creux Trends ≥ 50 · panier construit ≥ 100 € · marge nette 45-65 % · un spécialiste dans le top 3.
- Une colonne sous le seuil = `ecarte`, avec la colonne tueuse dans `raison`. Aucune réserve hors cas écrits.
- Gate HALAL avant la mesure : licite, **copie d'un modèle d'éditeur (Vitra, Eames, Thonet, HAY) = écartée**, imagerie native notée.
- Ubersuggest : ≤ 60 rapports au total (1 déjà consommé). Compteur tenu dans `$C/_donnees/quota.txt`.
- Toute mesure non nulle porte `{outil, date}`. Non relevée = `null` dans la fiche, « à relever » dans le classeur, jamais devinée.
- Morts de c6, c18, c24, c25, c26 : non rouverts sans donnée nouvelle écrite dans `raison`.
- Rien dans `Niches/`, aucune publication, aucun compte Ads touché.

## Review Focus

1. **Accents** : volume Ubersuggest relevé sans accent d'abord (`porte manteau`, `etagere`), puis accentué. Le plus grand des deux est retenu, et la forme est écrite dans la source.
2. **Prix AliExpress** : le moins cher d'une liste est souvent un accessoire (crochet seul, vis). On lit le titre avant de retenir un `cout_livre`.
3. **Panier** : la médiane se lit sur le bloc Shopping de la requête, pas sur le catalogue de Maison Rivet. G8 se juge sur l'offre construite, relevée à part.
4. **Zéro résultat** : 0 résultat AliExpress ou une SERP vide peuvent venir d'un blocage. On fait une recherche témoin banale avant de tuer la ligne, et un captcha s'écrit en clair.
5. **Trends** : 12 points seulement (le 13e est une moyenne). Deux comparatifs espacés, pas de rafale (ban 429).

---

### Task 1 : Ouvrir le dossier, sauvegarder les relevés du 24/11

**Files :**
- Create : `$C/_donnees/ubersuggest_porte_manteau_2026-11-24.json` (tête + les 40 premières suggestions du rapport déjà fait)
- Create : `$C/_donnees/maison_rivet_products_2026-11-24.json` (fusion des 2 pages, copiées depuis le scratchpad `rivet/p.json`, `rivet/p2.json`)
- Create : `$C/_donnees/maison_rivet_best_selling_2026-11-24.json` (liste ordonnée des handles)
- Create : `$C/_donnees/quota.txt` (`ubersuggest 1/60`)

- [ ] **Step 1 :** écrire les 4 fichiers.
- [ ] **Step 2 : vérifier** : `python3 -c "import json;print(len(json.load(open('$C/_donnees/maison_rivet_products_2026-11-24.json'))['products']))"` → `386`.

### Task 2 : Démontage de Maison Rivet

**Files :**
- Create : `$C/Teardown — Maison Rivet.md`, sur la trame de `04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template).md`
- Create : `$C/_donnees/transparency_maison_rivet_2026-11-24.json`, `$C/_donnees/ubersuggest_domain_maison_rivet_2026-11-24.json`

- [ ] **Step 1 :** Transparency (`adstransparency.google.com/?region=FR&domain=maison-rivet.com`) : nombre d'annonces, type (Search, Shopping), créa générique ou de marque, durée médiane de diffusion.
- [ ] **Step 2 :** Ubersuggest `domain_overview` + `domain_keywords` (2 rapports) : trafic organique, mots-clés positionnés.
- [ ] **Step 3 :** rédiger le teardown : catalogue par type, prix, best-sellers, Ads, SEO, date de lancement, et ce qui le distingue des enseignes.
- [ ] **Step 4 : vérifier** : chaque chiffre du teardown porte un outil et une date, `quota.txt` est à jour.

### Task 3 : Tête porte-manteau, instruction complète (référence)

**Files :**
- Create : `$C/_donnees/serp_porte_manteau_2026-11-24.json`, `shopping_porte_manteau_2026-11-24.json`, `plancher_porte_manteau_2026-11-24.json`, `trends_porte_manteau_2026-11-24.json`, `aliexpress_porte_manteau_2026-11-24.json`
- Create : `$C/_donnees/fiches.json` (première fiche, `reference: true`)

**Interfaces :**
- Produit : la fiche `porte-manteau` au schéma de l'en-tête de `_Scripts/candidats_json.py` (21 clés de `MESURES`, `grille` Google sur 10, `vetos`, `concurrents`, Maison Rivet compris).

- [ ] **Step 1 :** SERP top 10 de `porte manteau` et `porte manteau mural` : catégorie de chaque domaine (enseigne, marketplace, spécialiste). Position de Maison Rivet.
- [ ] **Step 2 :** bloc Shopping des deux têtes : liste des prix, Q1, médiane, Q3.
- [ ] **Step 3 :** plancher IKEA, Action, Gifi, Amazon FR : prix le plus bas comparable, mural et sur pied.
- [ ] **Step 4 :** Trends 12 mois, `porte manteau` contre `arbre a chat` comme repère : valeur du creux.
- [ ] **Step 5 :** panier construit : 2 offres ≥ 100 € (ex. portant métal, sur pied bois, lot mural + patères), chacune avec son prix rayon relevé.
- [ ] **Step 6 :** AliExpress en Chrome visible : équivalents des 5 best-sellers de Maison Rivet, coût livré FR, poids et délai, copies d'éditeur écartées.
- [ ] **Step 7 :** remplir la fiche, noter la grille, rendre le verdict. Si la grille tue la ligne alors que Maison Rivet vend, la `raison` le dit en toutes lettres : « contradiction à trancher par Raji ».
- [ ] **Step 8 : vérifier** : la fiche porte les 21 clés, chaque mesure non nulle a sa source, `verdict` ∈ {retenu, reserve, ecarte}.

### Task 4 : Vivier, criblage de 20 à 30 têtes

**Files :**
- Create : `$C/_donnees/criblage_2026-11-24.json` : `[{tete, volume, sd, cpc, intention, forme (sans/avec accent), passe (bool), motif}]`

- [ ] **Step 1 :** construire la liste candidate dans l'ordre de la spec : types du catalogue Maison Rivet, boutiques mono-niche vues aux Tasks 2-3, puis les pressenties de `Plan.md` § 6 B. Retirer les morts des campagnes passées.
- [ ] **Step 2 :** gate HALAL et anti-doublon, ligne par ligne, avant tout rapport.
- [ ] **Step 3 :** Ubersuggest sur chaque survivante (≤ 45 rapports, `quota.txt` tenu).
- [ ] **Step 4 : vérifier** : 20 à 30 entrées, chaque `passe: false` a son `motif` (V1, intention, SD).

### Task 5 : Instruction des têtes qui passent le criblage

**Files :**
- Modify : `$C/_donnees/fiches.json` (une fiche par tête criblée, les mortes au criblage comprises)
- Create : `$C/_donnees/<slug>_serp_shopping_2026-11-2x.json` par tête instruite

- [ ] **Step 1 :** pour chaque survivante, dans l'ordre et en s'arrêtant au premier seuil raté : SERP (spécialiste en top 3), Shopping et panier construit, plancher, Trends, AliExpress, marge.
- [ ] **Step 2 :** verdict binaire, colonne tueuse dans `raison`, `rang` 1 à 5 pour les retenues.
- [ ] **Step 3 : vérifier** : une fiche par entrée du criblage, aucune fiche sans `verdict`.

### Task 6 : Clôture

**Files :**
- Create : `$C/_donnees/rows.json` (format `lignes[{A..Q, cpc_ubersuggest, frais_variables_ht}]`, `canal: "google"`)
- Create : `$C/Recherche.xlsx`, `$C/candidats.json`, `$C/Synthèse.md` (frontmatter `type: synthese`, `canal: google`, `marche: FR`, `campagne: 29`, verdict en une ligne, Top 5, porte-manteau en référence)
- Modify : `📜 Journal sessions.md` (append daté)

- [ ] **Step 1 :** `python3 _Scripts/build_recherche.py "$C/_donnees/rows.json" "$C/Recherche.xlsx"`
- [ ] **Step 2 :** `python3 _Scripts/candidats_json.py construire "$C"` puis `python3 _Scripts/candidats_json.py verifier "$C"` → aucune ligne `faute:`, code 0.
- [ ] **Step 3 : vérifier 0 case vide** : ouvrir `Recherche.xlsx` avec openpyxl, onglet « Recherche Produit », plage des données A..dernière colonne → `0 vide`.
- [ ] **Step 4 :** rédiger `Synthèse.md`, puis ajouter l'entrée au journal.
- [ ] **Step 5 : commit**

```bash
git add "$C" "📜 Journal sessions.md" docs/superpowers/plans/2026-11-24-campagne-29-porte-manteau.md
git commit -m "research(c29): porte-manteau reference (Maison Rivet) and functional decor sweep"
```
