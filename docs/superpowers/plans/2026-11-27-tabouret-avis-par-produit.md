# Tabouret de bar : avis par produit en bas de fiche — plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** chaque fiche du store tabouret affiche, tout en bas, les avis de son modèle (note, répartition, cartes, « Voir plus », « Écrire un avis »).

**Architecture:** un script pur (`_Scripts/tb_avis_fiches.py`) choisit, filtre et met en forme les avis de `refs/temu-<id>/avis.json`, puis pose un metafield JSON `tbar.avis` par produit. Une section de thème `tb-p-avis-produit` lit ce metafield. Les traductions françaises sont stockées une fois pour toutes dans le vault.

**Tech Stack:** Python 3 (stdlib), `shopify_admin.py`, Liquid (thème « Le Tabouret de Bar »), tests `uvx pytest` lancés depuis `_Scripts/`.

**Spec:** `docs/superpowers/specs/2026-11-27-tabouret-avis-par-produit-design.md`

## Global Constraints

- 30 avis au plus par fiche, score ≥ 4, texte non vide.
- Écartés : Temu, AliExpress, vendeur/vendeuse, plateforme ; couleur citée hors couleur de la fiche.
- Français d'origine mot pour mot ; autres langues traduites en français naturel, rien d'ajouté.
- Nom complet → prénom + initiale (« Mariam H. ») ; nom masqué Temu gardé.
- Aucune date, aucun pays, aucune ligne d'origine, aucun JSON-LD, aucune photo.
- Thème : copie non publiée `212551172421` seulement ; publication sur « go » de Raji.
- Section placée après `faq`, avant `barre` dans `templates/product.json` ; ancre `#avis-produit`.

## Review Focus

- Avis multilingue sans mot repérable (« Excellent 👍 ») : traité comme non français, donc traduit (une traduction identique est acceptée).
- Couleur dans un autre sens (« pieds noirs » sur un tabouret bleu) : écarté, prudence assumée.
- Fiche sans avis retenu après filtre : pas de metafield (et suppression d'un ancien metafield s'il existait).
- Texte avec guillemets, retours à la ligne, émojis : échappé par Liquid, retours à la ligne gardés.
- Somme des pourcentages ≠ 100 par arrondi : accepté, chaque barre est arrondie seule.

---

### Task 1: sélection et mise en forme des avis (pur, testé)

**Files:**
- Create: `_Scripts/tb_avis_fiches.py`
- Test: `_Scripts/test_tb_avis_fiches.py`

**Interfaces:**
- Produces:
  - `nom_affiche(nom: str) -> str`
  - `est_francais(texte: str) -> bool`
  - `familles_couleur(texte: str) -> set[str]` (familles : noir, blanc, gris, beige, vert, bleu, rouge, marron, rose, jaune, orange, creme, bordeaux, dore ; mots FR/ES/DE/EN/IT)
  - `ecarte(texte: str, couleur_fiche: str) -> bool`
  - `repartition(avis: list[dict]) -> dict[str, int]` (clés "5".."1", pourcentages arrondis)
  - `selection(avis: list[dict], couleur_fiche: str, maxi: int = 30) -> list[dict]`
  - `valeur_metafield(fiche: dict, donnees: dict, traductions: dict[str, str]) -> dict | None` → `{"repartition": {...}, "avis": [{"e": 5, "t": "...", "n": "..."}]}` ; avis non français sans traduction : absent.
  - `a_traduire(fiches: list[dict], charger: Callable[[str], dict | None], traductions: dict) -> dict[str, str]` (id → texte)

- [ ] Tests (noms et assertions) :
  - `test_nom_complet_devient_prenom_et_initiale` : `"Mariam Hovhannisyan"` → `"Mariam H."` ; `"cc***19"` → `"cc***19"` ; `"Kableu"` → `"Kableu"`.
  - `test_est_francais` : vrai pour `"Tabourets de très bonne qualité, montage facile"`, faux pour `"Sehr schön und bequem"` et `"Bueno, realmente no puedo estar más contenta"`.
  - `test_ecarte_temu_et_vendeur` : `"Merci Temu"`, `"vendeur sérieux"`, `"Recomiendo el producto y vendedor"` écartés.
  - `test_ecarte_autre_couleur` : `"ich habe Grau bestellt"` écarté pour `"Vert sapin"` ; `"très beau vert"` gardé pour `"Vert sapin"`.
  - `test_repartition_en_pourcentage` : scores [5,5,5,4] → `{"5": 75, "4": 25, "3": 0, "2": 0, "1": 0}`.
  - `test_selection_ordre_et_plafond` : score 3 exclu, texte vide exclu, français avant étranger, 30 au plus.
  - `test_valeur_metafield_sans_traduction_omet_avis_etranger` et `test_valeur_metafield_none_si_rien`.
- [ ] Run `uvx pytest -q test_tb_avis_fiches.py` → FAIL, puis implémenter, puis PASS.
- [ ] Commit.

### Task 2: traductions

**Files:**
- Create: `Niches/tabouret-de-bar/avis-fiches/a-traduire.json`, `Niches/tabouret-de-bar/avis-fiches/traductions.json`
- Modify: `_Scripts/tb_avis_fiches.py` (CLI `--a-traduire`, `--fusionner <fichier>`)

- [ ] `python3 -I tb_avis_fiches.py --a-traduire` écrit les textes à traduire (fiches actives et brouillons ayant un `temu`).
- [ ] Traduire par lots (sous-agents), fichier par lot `{id: traduction}` ; `--fusionner` contrôle : chaque id présent, texte non vide, aucun « Temu ».
- [ ] Relancer `--a-traduire` → 0 restant. Commit.

### Task 3: section de thème

**Files:**
- Create: `Niches/tabouret-de-bar/theme-src/{manuel,build}/sections/tb-p-avis-produit.liquid`
- Modify: `.../assets/tb-commun.css` (fin de fichier), `.../templates/product.json` (ordre `..., faq, avis_produit, barre`), `.../sections/tb-produit.liquid` (`href="#avis-produit"`)

- [ ] Section : lit `product.metafields.tbar.avis.value` ; rien si absent ; résumé = `tbar.note` + `tbar.nb_avis` + `render 'tb-etoiles'` + barres `repartition` ; cartes `render 'tb-etoiles', note: e` + texte `escape | newline_to_br` + nom ; 6 visibles, « Voir plus d'avis » par 6 ; formulaire contact « Écrire un avis » repris de Tildane.
- [ ] `manuel` et `build` identiques pour ces fichiers (`diff` vide). Commit.

### Task 4: envoi et contrôle

- [ ] `--push` : `metafieldsSet` `tbar.avis` (type `json`) par lots de 24 ; `metafieldsDelete` pour une fiche qui n'a plus d'avis retenus.
- [ ] `themeFilesUpsert` des 4 fichiers sur `212551172421`, puis relecture et comparaison MD5.
- [ ] Préversion : fiche vert 4,7 (247 avis) en 1536 px et 390 px ; une fiche sans avis (pas de section) ; clic « Voir plus » ; clic étoiles → `#avis-produit`.
- [ ] Journal de session + note `_index.md`, commit, push.
