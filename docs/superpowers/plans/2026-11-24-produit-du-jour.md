# Produit du jour — plan d'implémentation

> **Pour l'exécutant :** skill requis : superpowers:executing-plans. Exécution dans la session principale, sans sous-agent (règle de Raji). Les étapes se cochent (`- [ ]`).

**But :** chaque jour, après l'article du robot blog, mettre en ligne un brouillon du store tabouret dont le carrousel est fait. Avant la mise en ligne : SEO contrôlé, une seule collection, maillage de cette collection à jour.

**Architecture :** un script `_Scripts/tb_produit_du_jour.py`. Il contient des fonctions pures testées : éligibilité, tri, garde-fou du jour, lecture de la grille HTML, ordre du registre. Il contient aussi des commandes Shopify qui réutilisent `tb_descriptions_seo`, `tb_produits` et `tb_copies`. La réécriture d'une description qui échoue au contrôle reste une étape de la session Claude, décrite dans la recette.

**Technique :** Python 3.12, pytest (lancé depuis `_Scripts/`), API Admin GraphQL via `shopify_admin.gql`, curl pour la vitrine.

**Spec :** `docs/superpowers/specs/2026-11-24-produit-du-jour-design.md`

## Contraintes globales

- Un produit par jour au plus. Aucun rattrapage.
- Ordre de publication : nombre de produits ACTIFS de la collection mère, croissant. À égalité, ordre du registre `Niches/tabouret-de-bar/assets/carrousels/_production-v2.md` (lignes B puis N, dans l'ordre du fichier). Un brouillon absent du registre passe en dernier, par slug.
- Éligible si toutes ces conditions sont réunies :
  - statut `DRAFT` ;
  - `mediaCount` de 12 ou plus ;
  - une fiche `fiches-produits/<slug>.json` dont le `carrousel` finit par `-v2` ;
  - un 1er tag (collection mère) présent dans `tb_collections_seo._menu()` ;
  - `porte_mot_cle(titre, mere)` vrai.
- Collection = 1er tag de la fiche (via `tb_copies.toutes_les_fiches`, qui retire les tags cédés aux copies). Jamais changée par le robot.
- Contrôle = `tb_descriptions_seo.controler(...)` + `erreurs_si_derniere(...)`, mêmes arguments que dans `tb_descriptions_seo.main`. Zéro erreur pour publier.
- Les puces d'une fiche ne se modifient jamais.
- Vitrine : `curl` sans faux User-Agent ; sur 429, attendre `retry-after` (60 s) + 5 s, 6 essais au plus. Grille paginée par 24 (`?page=N`).
- Registre : `Niches/tabouret-de-bar/blog/produits-du-jour.json`, liste de `{"date": "AAAA-MM-JJ", "slug": str|null, "handle": str|null, "collection": str|null, "maillage": "fait"|"a_refaire"|null}`.
- Commandes lancées depuis la racine du vault, avec `PYTHONIOENCODING=utf-8` et `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env`.

## Points de vigilance

1. **Vitrine bloquée (429 persistant)** : le produit est déjà actif, mais le maillage n'a pas pu se faire. Attendu : registre `maillage: "a_refaire"`, code de sortie 3. Le lendemain, `etat` liste la collection et le robot relance `mailler <collection>` avant tout nouveau produit. Test : `test_a_remailler_liste_les_collections_en_attente`.
2. **Carte produit hors grille** (recommandations, en-tête) ou doublon du même produit dans la page : seule la grille `tb-coll-grille` compte, et chaque handle n'apparaît qu'une fois. Tests : `test_ordre_html_ignore_les_liens_hors_grille`, `test_ordre_html_dedoublonne`.
3. **URL de carte dans le contexte collection** (`/collections/<h>/products/<handle>`) : le handle est extrait dans les deux formes. Test : `test_ordre_html_lit_les_deux_formes_d_url`.
4. **Journée « rien à publier »** : une ligne `slug: null` compte comme le passage du jour. Le robot ne repasse pas à chaque relance de la session. Test : `test_deja_fait_compte_une_journee_sans_produit`.
5. **Brouillon copie** (registre des copies) : une copie est une fiche à part entière avec sa propre mère. Elle reste éligible si elle remplit les conditions, et `toutes_les_fiches` la fournit déjà. Test : `test_eligibles_prend_une_copie_brouillon`.

---

### Tâche 1 : fonctions pures (choix, garde-fou, lecture de grille)

**Fichiers :**
- Créer : `_Scripts/tb_produit_du_jour.py`
- Test : `_Scripts/test_tb_produit_du_jour.py`

**Interfaces :**
- Produit :
  - `ordre_registre(md: str) -> list[str]` : les slugs des lignes `| B<n> |` et `| N<n> |`, dans l'ordre du fichier (2e colonne, sans backticks).
  - `eligibles(produits: list[dict], fiches: list[dict], menu: set[str], ordre: list[str]) -> list[dict]` :
    - `produits` = nœuds Shopify `{handle, status, mediaCount: {count}}` ;
    - renvoie des `{"slug", "handle", "titre", "collection", "actifs"}` triés selon les contraintes globales ;
    - `actifs` = nombre de produits ACTIVE dont la fiche a cette mère.
  - `deja_fait(registre: list[dict], jour: str) -> bool`.
  - `a_remailler(registre: list[dict]) -> list[str]` : collections des lignes `maillage == "a_refaire"`, sans doublon.
  - `ordre_html(html: str) -> list[str]` : handles des `<a class="pc" href=…>` situés dans `<div class="tb-coll-grille">`, dans l'ordre, sans doublon.
  - `pages_html(html: str) -> int` : plus grand `page=N` de la `nav.tb-pagination`, 1 si absente.

- [ ] **Étape 1 : écrire les tests qui échouent**

```python
import tb_produit_du_jour as p

REG = """| # | Fiche | Temu | Produit (gid) | Décor | État |
|---|---|---|---|---|---|
| B1 | `tabouret-a` | 1 | 2 | D22 | sur la fiche |
| B2 | `tabouret-b` | 1 | 2 | D23 | sur la fiche |
| N1 | `tabouret-c` | 1 | D5 | brouillon créé |
| 3 | `tabouret-lot` | 1 | D7 | en ligne |"""

def F(slug, mere, titre=None, carrousel=None):
    return {"slug": slug, "handle": "h-" + slug, "titre": titre or "Tabouret de bar velours vert",
            "tags": [mere], "carrousel": carrousel or slug + "-v2"}

def P(slug, status="DRAFT", media=12):
    return {"handle": "h-" + slug, "status": status, "mediaCount": {"count": media}}

MENU = {"tabouret-de-bar-vert", "tabouret-de-bar-velours"}

def test_ordre_registre_lit_b_puis_n_et_ignore_le_lot():
    assert p.ordre_registre(REG) == ["tabouret-a", "tabouret-b", "tabouret-c"]

def test_eligibles_collection_la_plus_vide_d_abord():
    fiches = [F("tabouret-a", "tabouret-de-bar-velours"), F("tabouret-c", "tabouret-de-bar-vert"),
              F("x1", "tabouret-de-bar-velours"), F("x2", "tabouret-de-bar-velours")]
    prods = [P("tabouret-a"), P("tabouret-c"), P("x1", "ACTIVE"), P("x2", "ACTIVE")]
    r = p.eligibles(prods, fiches, MENU, ["tabouret-a", "tabouret-b", "tabouret-c"])
    assert [e["slug"] for e in r] == ["tabouret-c", "tabouret-a"]
    assert r[0]["actifs"] == 0 and r[1]["actifs"] == 2

def test_eligibles_egalite_departagee_par_le_registre_puis_hors_registre_en_dernier():
    fiches = [F("z-hors", "tabouret-de-bar-vert"), F("tabouret-b", "tabouret-de-bar-vert"), F("tabouret-a", "tabouret-de-bar-vert")]
    r = p.eligibles([P("z-hors"), P("tabouret-b"), P("tabouret-a")], fiches, MENU, ["tabouret-a", "tabouret-b"])
    assert [e["slug"] for e in r] == ["tabouret-a", "tabouret-b", "z-hors"]

def test_eligibles_exclut_actif_moins_de_12_images_carrousel_v1_hors_menu_titre_sans_mot():
    fiches = [F("act", "tabouret-de-bar-vert"), F("img", "tabouret-de-bar-vert"),
              F("v1", "tabouret-de-bar-vert", carrousel="v1-dossier"), F("menu", "tabouret-de-bar-inconnu"),
              F("titre", "tabouret-de-bar-vert", titre="Tabouret de bar velours bleu"), F("sansprod", "tabouret-de-bar-vert")]
    prods = [P("act", "ACTIVE"), P("img", media=9), P("v1"), P("menu"), P("titre")]
    assert p.eligibles(prods, fiches, MENU, []) == []

def test_eligibles_prend_une_copie_brouillon():
    copie = F("copie-1", "tabouret-de-bar-velours") | {"copie_de": "tabouret-a"}
    assert [e["slug"] for e in p.eligibles([P("copie-1")], [copie], MENU, [])] == ["copie-1"]

def test_deja_fait_compte_une_journee_sans_produit():
    assert p.deja_fait([{"date": "2026-11-25", "slug": None}], "2026-11-25")
    assert not p.deja_fait([{"date": "2026-11-24", "slug": "a"}], "2026-11-25")

def test_a_remailler_liste_les_collections_en_attente():
    reg = [{"collection": "tabouret-de-bar-vert", "maillage": "a_refaire"},
           {"collection": "tabouret-de-bar-vert", "maillage": "a_refaire"},
           {"collection": "tabouret-de-bar-rouge", "maillage": "fait"}]
    assert p.a_remailler(reg) == ["tabouret-de-bar-vert"]

GRILLE = ('<header><a class="pc" href="/products/menu-x">x</a></header>'
          '<div class="tb-coll-grille"><a class="pc" href="/collections/tabouret-de-bar-vert/products/h-un">1</a>'
          '<a class="pc" href="/products/h-deux">2</a><a class="pc" href="/products/h-un">1 bis</a></div>'
          '<aside><a class="pc" href="/products/reco">r</a></aside>'
          '<nav class="tb-pagination"><a href="?page=2">2</a><a href="?page=3">3</a></nav>')

def test_ordre_html_lit_les_deux_formes_d_url():
    assert p.ordre_html(GRILLE)[:2] == ["h-un", "h-deux"]

def test_ordre_html_ignore_les_liens_hors_grille():
    assert "menu-x" not in p.ordre_html(GRILLE) and "reco" not in p.ordre_html(GRILLE)

def test_ordre_html_dedoublonne():
    assert p.ordre_html(GRILLE) == ["h-un", "h-deux"]

def test_pages_html():
    assert p.pages_html(GRILLE) == 3 and p.pages_html("<div></div>") == 1
```

`porte_mot_cle` (dans `tb_collections_seo`) sert à l'éligibilité. Les titres des tests sont choisis pour lui : « velours vert » porte `tabouret-de-bar-vert` mais pas un mot bleu. Si `porte_mot_cle("Tabouret de bar velours vert", "tabouret-de-bar-velours")` est faux, il faut ajuster le titre de `F` pour que chaque test garde son intention.

- [ ] **Étape 2 :** `cd _Scripts && python -m pytest test_tb_produit_du_jour.py -q`. Attendu : ÉCHEC, `ModuleNotFoundError: tb_produit_du_jour`.
- [ ] **Étape 3 : implémenter les six fonctions** dans `_Scripts/tb_produit_du_jour.py`, avec la docstring d'usage du module comme `tb_blog.py`. Pour `ordre_html` : découper sur `class="tb-coll-grille"` jusqu'à la `</div>` fermante de la grille (les cartes `a.pc` ne contiennent pas de `div` de premier niveau, à vérifier dans `snippets/tb-carte-produit.liquid`), puis `re.findall(r'class="pc" href="(?:/collections/[^/"]+)?/products/([a-z0-9-]+)')`.
- [ ] **Étape 4 :** même commande. Attendu : tous les tests passent, et `python -m pytest test_tb_blog.py test_tb_produits.py -q` reste vert.
- [ ] **Étape 5 : commit**

```bash
git add _Scripts/tb_produit_du_jour.py _Scripts/test_tb_produit_du_jour.py
git commit -m "feat(tabouret): choix du produit du jour, garde-fou quotidien, lecture de la grille vitrine"
```

### Tâche 2 : commandes Shopify (etat, choisir, controler, publier, mailler)

**Fichiers :**
- Modifier : `_Scripts/tb_produit_du_jour.py`
- Test : `_Scripts/test_tb_produit_du_jour.py`

**Interfaces :**
- Consomme les fonctions de la tâche 1, et :
  - `tb_descriptions_seo` : `controler`, `erreurs_si_derniere`, `description_rendue`, `suivants_par_collection`, `pousser`, `activer`, `publication_boutique`, `_MAILLAGE` (le cache) ;
  - `tb_produits.traiter(slug)` ;
  - `tb_copies.toutes_les_fiches()` ;
  - `tb_collections_seo` : `_menu`, `lire_semantique`, `porte_mot_cle`.
- Produit :
  - `produits_shopify() -> list[dict]` : paginé, tous les nœuds `{id handle status tags mediaCount{count}}`.
  - `erreurs_fiche(f: dict, en_ligne: set[str]) -> list[str]` : contrôle avec `suivant=None`, mère = `f["tags"][0]`. Il doit passer que le produit soit dernier ou non.
  - `ordre_vitrine_html(collection: str) -> list[str]` : toutes les pages, gestion des 429 (contraintes globales). Lève `VitrineBloquee` après 6 essais.
  - `mailler(collection: str) -> list[str]` : lit l'ordre, remplit `tds._MAILLAGE["suivant"]` pour cette collection via `suivants_par_collection({collection: ordre}, mere)`, puis pousse `description_rendue(f)` pour chaque fiche ACTIVE de la collection. Renvoie les handles poussés.
  - `publier(slug: str, jour: str) -> dict` : refuse (`RuntimeError`) si `deja_fait`, si le slug n'est pas éligible ou si `erreurs_fiche` est non vide. Ensuite :
    - `tb_produits.traiter(slug)`, avec `ordres_collections` neutralisé (`lambda cols: {}`), comme `scratchpad/creer_brouillons.py` le 22-11 ;
    - `activer` ;
    - `mailler` (sur `VitrineBloquee` : `maillage: "a_refaire"`) ;
    - vérification : `GET /products/<handle>` 200, tags Shopify de collection == `[mere]` ;
    - ligne au registre.
  - CLI `main(argv) -> int` : `etat | choisir | controler <slug> | publier <slug> | mailler <collection>`. Codes : 0 ok, 1 erreur de contrôle, 3 maillage à refaire. `choisir` sans éligible écrit la ligne `slug: null` du jour.

- [ ] **Étape 1 : écrire les tests qui échouent** (Shopify simulé avec `monkeypatch`, aucun appel réseau)

```python
def test_publier_refuse_un_deuxieme_produit_le_meme_jour(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    (tmp_path / "r.json").write_text('[{"date": "2026-11-25", "slug": "a"}]', encoding="utf-8")
    with pytest.raises(RuntimeError, match="déjà"):
        p.publier("b", "2026-11-25")

def test_publier_refuse_une_fiche_qui_rate_le_controle(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    monkeypatch.setattr(p, "_elig_par_slug", lambda: {"b": {"slug": "b", "handle": "h-b", "collection": "c"}})
    monkeypatch.setattr(p, "erreurs_fiche", lambda f, en_ligne: ["mots : 138 (220 à 500)"])
    monkeypatch.setattr(p, "_fiche", lambda slug: {"slug": slug})
    monkeypatch.setattr(p, "_en_ligne", lambda: set())
    with pytest.raises(RuntimeError, match="mots"):
        p.publier("b", "2026-11-25")
    assert not (tmp_path / "r.json").exists() or "b" not in (tmp_path / "r.json").read_text(encoding="utf-8")

def test_mailler_chaine_les_actifs_dans_l_ordre_de_la_vitrine(monkeypatch):
    pousses = []
    monkeypatch.setattr(p, "ordre_vitrine_html", lambda c: ["h-un", "h-deux", "h-trois"])
    monkeypatch.setattr(p, "_pousser_fiche", lambda f, suivant: pousses.append((f["handle"], suivant)))
    monkeypatch.setattr(p, "_fiches_actives_de", lambda c: [F("un", c), F("deux", c), F("trois", c)])
    assert p.mailler("tabouret-de-bar-vert") == ["h-un", "h-deux", "h-trois"]
    assert pousses == [("h-un", "h-deux"), ("h-deux", "h-trois"), ("h-trois", None)]
```

Ces tests fixent trois points d'accroche internes, à garder tels quels pour les simulations : `_elig_par_slug() -> dict[str, dict]`, `_fiche(slug) -> dict`, `_en_ligne() -> set[str]`, `_fiches_actives_de(collection) -> list[dict]` et `_pousser_fiche(f, suivant: str | None) -> None`. `_pousser_fiche` rend la description avec `rendre(f["description_html"], suivant, titre_du_suivant)` puis `insecables`, et l'envoie par `pousser`.

- [ ] **Étape 2 :** `cd _Scripts && python -m pytest test_tb_produit_du_jour.py -q`. Attendu : les 3 nouveaux tests échouent (`AttributeError`).
- [ ] **Étape 3 : implémenter** les fonctions et la CLI ci-dessus dans `_Scripts/tb_produit_du_jour.py`.
- [ ] **Étape 4 :** même commande. Attendu : tous les tests passent.
- [ ] **Étape 5 : essai réel en lecture seule.** `python -I _Scripts/tb_produit_du_jour.py choisir`. Attendu : 30 éligibles, en tête une fiche de `tabouret-de-bar-vert`, `tabouret-de-bar-bleu-canard` ou `tabouret-de-bar-bois-et-metal` (1 actif chacune), avec ses erreurs de contrôle. Puis `python -I _Scripts/tb_produit_du_jour.py etat`. Attendu : rien publié aujourd'hui, aucune collection à remailler.
- [ ] **Étape 6 : commit**

```bash
git add _Scripts/tb_produit_du_jour.py _Scripts/test_tb_produit_du_jour.py
git commit -m "feat(tabouret): commandes Shopify du produit du jour (publier, mailler, etat)"
```

### Tâche 3 : étape 12 de la recette et rendez-vous quotidien

**Fichiers :**
- Modifier : `Niches/tabouret-de-bar/blog/Recette robot blog.md` (ajouter l'étape 12 après l'étape 11, et une ligne dans le bandeau)
- Créer : `Niches/tabouret-de-bar/blog/produits-du-jour.json` (contenu `[]`)

- [ ] **Étape 1 : écrire l'étape 12** à partir du déroulé du design (§ « Déroulé »), avec les commandes exactes de la tâche 2 :
  - remailler d'abord les collections `a_refaire` ;
  - puis `etat` → `choisir` → réécriture si erreurs → `publier` ;
  - réécriture : puces intactes, repère du produit suivant conservé, `copywriting`, `copy-qa-voice` (0 signal), jeu des devinettes (`tb_devinettes.py prep-fiches`).
  - Ajouter : « S'il n'y a aucun éligible, ne rien faire. »
- [ ] **Étape 2 : rendez-vous quotidien.**
  - `CronList` dans la session.
  - Si un cron du robot blog existe, vérifier que son texte renvoie à la recette entière : il fera alors l'étape 12.
  - Sinon, le noter dans le compte rendu à Raji. Ce rendez-vous vit dans la session du PC qui l'a posé.
- [ ] **Étape 3 : commit**

```bash
git add "Niches/tabouret-de-bar/blog/Recette robot blog.md" Niches/tabouret-de-bar/blog/produits-du-jour.json
git commit -m "docs(tabouret): étape 12 du robot blog, un produit par jour"
```

### Tâche 4 : premier passage réel (2026-11-24)

L'article du jour est déjà en ligne (n° 2). Le premier produit part donc aujourd'hui.

- [ ] **Étape 1 :** dérouler l'étape 12 de la recette : `choisir`, réécriture de la description du 1er éligible si besoin, puis `publier`.
- [ ] **Étape 2 : vérifier en ligne.**
  - `/products/<handle>` répond 200 ;
  - le produit apparaît dans la grille de sa collection, et dans aucune autre ;
  - le produit qui le précède dans la grille le lie ;
  - registre, `📜 Journal sessions` et `_index.md` sont à jour.
- [ ] **Étape 3 :** relancer `publier` sur un 2e éligible. Attendu : refus « déjà publié aujourd'hui ».
- [ ] **Étape 4 : commit**

```bash
git add -A Niches/tabouret-de-bar/fiches-produits Niches/tabouret-de-bar/blog "📜 Journal sessions.md" Niches/tabouret-de-bar/_index.md
git commit -m "feat(tabouret): premier produit du jour en ligne"
```
