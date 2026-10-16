# Thème Liquid Calinuage : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** un thème Shopify maison, léger, qui reproduit la maquette v2 de Calinuage page par page (mobile d'abord), poussé en thème non publié sur `016bth-kb.myshopify.com`.

**Architecture :** un dossier de thème Shopify standard dans le vault (`build-theme/theme/`), écrit de zéro : layout, sections préfixées `cl-`, snippets, gabarits JSON, une feuille CSS et un fichier JS uniques portés du générateur de maquette. Les données (menus, collections, champs SEO, définitions de métachamps, pages, blog, produits DRAFT) sont posées par l'Admin API depuis des scripts Python idempotents qui appellent `boutique.verifier_boutique()` avant toute écriture. La CLI Shopify pousse le thème (`--password` = jeton client_credentials).

**Tech Stack :** Liquid (Online Store 2.0, sections et blocs), JSON templates, CSS sans framework, JavaScript sans dépendance, Shopify CLI 3.93 (`theme check`, `theme push`), Python 3 (stdlib) pour l'Admin API et les harnais, Chrome headless (`_Scripts/cdp_headless.py`) pour les contrôles visuels.

**Spec :**
- Maquette v2 (référence visuelle et copy) : `build-theme/maquette-v2/` (20 pages, générateur `site.py`, `pages_extra.py`, `cats_seo.py`) et le canvas https://claude.ai/artifact/3tRAzJQiDX6joAobhzTzpb.
- SEO : `SEO menu et collections.md` (carte requête par requête, règles de build du menu).
- Marque, persona, offre : `BRIEF NICHE.md` (§ 0 et § 4, décisions du 11/10 et du 16/10).
- Réglementation : `Étude de marché.md` § 5 (« Dès la naissance », RSGP art. 19, L221-28).

## Global Constraints

- Boutique : `016bth-kb.myshopify.com`. Jeton : `bash _Scripts/shopify_token.sh calinuage` en début de session ; identifiants dans `~/.shopify-calinuage.env`, jamais dans le vault ni dans un commit ni dans un message.
- Toute écriture Admin API passe par `boutique.charger_env("~/.shopify-calinuage.env")` puis `boutique.verifier_boutique(env, "016bth-kb.myshopify.com")`.
- Le thème actif reste Horizon. Le thème Calinuage est **non publié** ; seul Raji le publie, après SHIP GATE 5/5.
- Produits en `DRAFT`. Boutique sous mot de passe (déjà le cas : `/` redirige vers `/password`).
- Mobile d'abord : chaque section est conçue et contrôlée à 390 px avant 1440 px. Aucun défilement horizontal de page.
- Copy : textes de la maquette repris mot pour mot ; vouvoiement ; **zéro tiret cadratin** dans tout fichier du thème, des scripts et des données.
- Gate HALAL : aucun avis, chiffre, compteur, prix barré, urgence ou rareté inventés ; aucune femme sur une image ; aucune mention d'âge sur une peluche (« Dès la naissance » seulement).
- Personnalisé : mention « ni repris ni échangé (art. L221-28) » visible avant l'ajout au panier.
- Fiche produit : fabricant, responsable dans l'UE et référence affichés avant l'achat (RSGP art. 19).
- SEO : liens du méga-menu et du tiroir rendus en HTML au chargement (masqués en CSS) ; « Doudous » est un vrai lien ; une URL par groupe de requêtes ; titres de colonnes en `<p>` ; H1 de collection = requête principale ; title et meta depuis `cats_seo.py`.
- Polices auto-hébergées (woff2 dans `assets/`), **jamais** `fonts.googleapis.com` (mémoire : @import Google Fonts tue le LCP).
- Un seul propriétaire du clic « Ajouter au panier » (mémoire : deux écouteurs = produit ajouté deux fois).
- Bouton « Commander » désactivé quand le panier est vide (mémoire : checkout panier vide = lien mort).
- Tests : `python3 tests/<fichier>.py` (auto-runner maison, pas de pytest) ; `shopify theme check --path theme --fail-level error` à 0 erreur.

## Review Focus

1. Panier vide, puis ajout du même doudou deux fois rapidement : une seule ligne quantité 2, compteur juste, tiroir ouvert une fois.
2. Doudou personnalisé sans prénom, ou avec 30 caractères, emoji, accents : bouton bloqué sans prénom ; longueur coupée à la limite ; le prénom arrive intact dans les propriétés de la ligne du panier.
3. Collection sans produit publié (tous DRAFT au départ) : la page rend son H1, son texte SEO et un état vide propre, pas une grille fantôme.
4. Fiche sans image ni métachamp rempli : illustration de repli et accordéons qui n'affichent jamais de crochets bruts au client.
5. Menu sur 390 px : tiroir ouvert, défilement interne, fermeture par le voile et par Échap ; aucun lien du menu absent du HTML initial.

---

## Structure des fichiers

```
build-theme/
├── theme/                      ← le thème Shopify (poussé tel quel)
│   ├── layout/theme.liquid, password.liquid
│   ├── config/settings_schema.json, settings_data.json
│   ├── locales/fr.default.json
│   ├── assets/calinuage.css, calinuage.js, fraunces-*.woff2, nunito-*.woff2
│   ├── sections/  cl-annonce, cl-entete, cl-pied, header-group.json, footer-group.json,
│   │              cl-castelet, cl-garanties, cl-moments, cl-une, cl-double, cl-coffret,
│   │              cl-preuves, cl-guides, cl-faq, cl-produit, cl-produit-perso,
│   │              cl-collection, cl-recherche, cl-panier, cl-blog, cl-article,
│   │              cl-page-securite, cl-page-aide, cl-page, cl-404, cl-motdepasse
│   ├── snippets/  cl-carte-produit, cl-illus, cl-icone, cl-fil-ariane, cl-tiroir-panier,
│   │              cl-mega-menu, cl-tiroir-menu, cl-panneau-recherche, cl-meta, cl-jsonld-produit
│   └── templates/ index.json, product.json, product.perso.json, collection.json,
│                  search.json, cart.json, blog.json, article.json, page.json,
│                  page.coffret.json, page.securite.json, page.aide.json, 404.json,
│                  password.json, list-collections.json, gift_card.liquid
├── donnees/                    ← scripts Admin API idempotents
│   ├── catalogue.py            (collections + SEO + métachamps de collection)
│   ├── navigation.py           (main-menu, footer)
│   ├── metachamps.py           (définitions produit et collection)
│   ├── pages.py                (sécurité, aide, coffret, blog conseils)
│   └── produits_dev.py         (produits DRAFT de travail)
├── outils/pousser.sh           ← jeton + theme check + push non publié
├── outils/verif_calinuage.py   ← harnais sur l'aperçu (HTTP, menus, interdits, 390 px)
└── tests/                      ← test_theme.py, test_donnees.py (auto-runner)
```

Le dossier `sections/` actuel (v1, `cl-*.liquid` générés par `convertir.py`) est remplacé : il reste dans l'historique git.

---

### Task 1 : Socle du thème, outillage et premier push

**Files :**
- Create : `theme/layout/theme.liquid`, `theme/layout/password.liquid`, `theme/config/settings_schema.json`, `theme/config/settings_data.json`, `theme/locales/fr.default.json`, `theme/assets/calinuage.css`, `theme/assets/calinuage.js`, `theme/assets/*.woff2`, `theme/templates/gift_card.liquid`, `theme/templates/index.json`, `theme/sections/cl-annonce.liquid`
- Create : `outils/pousser.sh`, `tests/test_theme.py`
- Test : `tests/test_theme.py`

**Interfaces :**
- Produces : `outils/pousser.sh [--nouveau]` qui écrit l'id du thème dans `theme/.theme_id` (ignoré par git) ; `tests/test_theme.py` expose `fichiers_theme()` et les contrôles réutilisés par toutes les tâches.

- [ ] **Step 1 : écrire le test socle (doit échouer)**

```python
# tests/test_theme.py
import json, re, subprocess, sys
from pathlib import Path

THEME = Path(__file__).resolve().parents[1] / "theme"
OBLIGATOIRES = ["layout/theme.liquid", "layout/password.liquid", "config/settings_schema.json",
                "locales/fr.default.json", "templates/index.json", "templates/gift_card.liquid"]

def fichiers_theme():
    return [p for p in THEME.rglob("*") if p.is_file() and p.suffix in {".liquid", ".json", ".css", ".js"}]

def test_fichiers_obligatoires():
    manquants = [f for f in OBLIGATOIRES if not (THEME / f).exists()]
    assert manquants == [], manquants

def test_zero_tiret_cadratin():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "\u2014" in p.read_text()]
    assert fautifs == [], fautifs

def test_pas_de_google_fonts():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "fonts.googleapis" in p.read_text()]
    assert fautifs == [], fautifs

def test_theme_check_sans_erreur():
    r = subprocess.run(["shopify", "theme", "check", "--path", str(THEME), "--output", "json",
                        "--fail-level", "error"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:]

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
```

- [ ] **Step 2 : lancer** `python3 tests/test_theme.py` ; attendu : FAIL sur `test_fichiers_obligatoires` (dossier absent).

- [ ] **Step 3 : écrire le socle**
  - `layout/theme.liquid` : `<html lang="fr">`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, `{{ content_for_header }}`, `{% render 'cl-meta' %}`, `<link rel="preload" as="font" type="font/woff2" crossorigin>` pour les 2 woff2 utilisés au-dessus de la ligne de flottaison, `{{ 'calinuage.css' | asset_url | stylesheet_tag }}`, `{% sections 'header-group' %}`, `<main id="contenu">{{ content_for_layout }}</main>`, `{% sections 'footer-group' %}`, `<script src="{{ 'calinuage.js' | asset_url }}" defer></script>`. Classe racine `.cn` sur `<body>` pour reprendre le CSS tel quel.
  - `assets/calinuage.css` : copie de la constante `CSS` de `maquette-v2/site.py` (sans la balise `<style>`), plus `@font-face` locaux (Fraunces 600 et 400 italique, Nunito 400/700/800) avec `font-display: swap`. Les woff2 viennent du dépôt Google Fonts (télécharger les fichiers latin une fois, les poser dans `assets/`).
  - `layout/password.liquid` + `sections/cl-motdepasse.liquid` + `templates/password.json` : port de `MotDePasseV2` (`pages_extra.MDP`), formulaire `{% form 'customer' %}` avec `contact[tags]=ouverture` pour l'e-mail, et `{% form 'storefront_password' %}` pour l'entrée propriétaire.
  - `sections/cl-annonce.liquid` : bandeau du haut, deux textes (`bar-d` ordinateur, `bar-m` mobile) en réglages de section.
  - `templates/gift_card.liquid` : page carte cadeau minimale (`{{ gift_card.code | format_code }}`, solde, QR) aux couleurs du thème.
  - `config/settings_schema.json` : `theme_info` (nom « Calinuage », version 1.0.0, auteur Calinuage) ; aucun réglage de couleur (les tokens sont dans le CSS).
- [ ] **Step 4 : `outils/pousser.sh`**

```bash
#!/usr/bin/env bash
# Pousse le thème Calinuage en NON PUBLIÉ. Jamais --live, jamais --allow-live.
set -euo pipefail
ICI="$(cd "$(dirname "$0")/.." && pwd)"
bash "$ICI/../../../_Scripts/shopify_token.sh" calinuage >/dev/null
source "$HOME/.shopify-calinuage.env"
shopify theme check --path "$ICI/theme" --fail-level error
if [ "${1:-}" = "--nouveau" ] || [ ! -f "$ICI/theme/.theme_id" ]; then
  shopify theme push --path "$ICI/theme" --store "$SHOPIFY_SHOP" --password "$SHOPIFY_ACCESS_TOKEN" \
    --unpublished --theme "Calinuage v2" --json > /tmp/calinuage_push.json
  python3 -c 'import json;print(json.load(open("/tmp/calinuage_push.json"))["theme"]["id"])' > "$ICI/theme/.theme_id"
else
  shopify theme push --path "$ICI/theme" --store "$SHOPIFY_SHOP" --password "$SHOPIFY_ACCESS_TOKEN" \
    --theme "$(cat "$ICI/theme/.theme_id")"
fi
echo "Aperçu : https://$SHOPIFY_SHOP/?preview_theme_id=$(cat "$ICI/theme/.theme_id")"
```

- [ ] **Step 5 : lancer** `python3 tests/test_theme.py` ; attendu : 4/4 verts. Puis `bash outils/pousser.sh --nouveau` ; attendu : un id de thème, rôle `unpublished` (contrôle : `shopify theme list`).
- [ ] **Step 6 : commit** `git add build-theme/theme build-theme/outils build-theme/tests/test_theme.py .gitignore` (ajouter `build-theme/theme/.theme_id` au `.gitignore`), message `feat(calinuage): socle du theme maison et push non publie`.

---

### Task 2 : En-tête, méga-menu, tiroir mobile, recherche, pied de page

**Files :**
- Create : `theme/sections/cl-entete.liquid`, `theme/sections/cl-pied.liquid`, `theme/sections/header-group.json`, `theme/sections/footer-group.json`, `theme/snippets/cl-mega-menu.liquid`, `theme/snippets/cl-tiroir-menu.liquid`, `theme/snippets/cl-panneau-recherche.liquid`, `theme/snippets/cl-icone.liquid`
- Modify : `theme/assets/calinuage.js` (module `nav`)
- Create : `donnees/navigation.py`, `tests/test_donnees.py`
- Test : `tests/test_theme.py` (ajouts), `tests/test_donnees.py`

**Interfaces :**
- Consumes : `boutique.charger_env`, `boutique.verifier_boutique`, `boutique.graphql(env, requete, variables, transport)`.
- Produces : menus Shopify `main-menu` (niveau 1 : Doudous avec enfants ; Doudou lapin ; Ours en peluche ; Cadeau de naissance ; Doudou personnalisé ; Conseils) et `footer` (Boutique, Aide, Informations) ; `navigation.menus_attendus()` qui rend la liste `[(titre, url, enfants)]` lue par le harnais ; attributs `data-cl="mega|tiroir|recherche|voile"` posés sur les panneaux, lus par `calinuage.js`.

- [ ] **Step 1 : tests (doivent échouer)**

```python
# ajout dans tests/test_theme.py
def test_menus_rendus_sans_condition_js():
    """Les liens du menu sont dans le HTML : aucun {% if %} ne conditionne le panneau à un état JS."""
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    tiroir = (THEME / "snippets/cl-tiroir-menu.liquid").read_text()
    for s in (mega, tiroir):
        assert "for link in" in s and "link.url" in s
    assert 'hidden' not in mega.split("for link in")[0], "le panneau ne doit pas porter l'attribut hidden"

def test_titres_de_colonnes_en_p():
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    assert not re.search(r"<h[1-6]", mega)
```

```python
# tests/test_donnees.py
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import navigation

def test_menu_principal_suit_la_carte_seo():
    titres = [t for t, _, _ in navigation.menus_attendus()["main-menu"]]
    assert titres == ["Doudous", "Doudou lapin", "Ours en peluche", "Cadeau de naissance",
                      "Doudou personnalisé", "Conseils"]
    doudous = navigation.menus_attendus()["main-menu"][0]
    assert doudous[1] == "/collections/doudou"
    assert [e[0] for e in doudous[2]] == ["Doudou bébé", "Doudou personnalisé", "Doudou lapin",
                                          "Ours en peluche", "Doudou plat"]

def test_une_url_par_ancre():
    vu = {}
    for t, u, enfants in navigation.menus_attendus()["main-menu"]:
        for tt, uu, _ in [(t, u, None)] + list(enfants):
            vu.setdefault(uu, set()).add(tt)
    variantes_permises = {"/collections/cadeau-naissance": {"Cadeau de naissance", "Idées de cadeau de naissance"},
                          "/collections/doudou": {"Doudous", "Doudou bébé"}}
    for u, t in vu.items():
        assert len(t) == 1 or t <= variantes_permises.get(u, set()), (u, t)

def test_ecriture_refuse_une_autre_boutique():
    from boutique import MauvaiseBoutique
    def faux(env, q, v):
        return {"data": {"shop": {"myshopifyDomain": "vzfbgt-k0.myshopify.com"}}}
    try:
        navigation.poser({"SHOPIFY_SHOP": "x"}, transport=faux)
    except MauvaiseBoutique:
        return
    raise AssertionError("navigation.poser a écrit sans vérifier la boutique")
```
(même auto-runner `if __name__ == "__main__"` que `test_theme.py`)

- [ ] **Step 2 : lancer les deux fichiers** ; attendu : FAIL (fichiers et module absents).
- [ ] **Step 3 : implémenter**
  - `cl-entete.liquid` : port de la constante `HEADER` de `site.py` ; le niveau 1 vient de `linklists['main-menu'].links`, les enfants de « Doudous » vont dans `cl-mega-menu` (colonnes = `link.links`, titre de colonne = `link.title` en `<p class="mtitle">`), la carte coffret est un bloc de section (image, titre, lien). Le chevron est un `<button aria-controls="mega-doudous" aria-expanded="false">` distinct du lien. Badge panier = `{{ cart.item_count }}`.
  - `cl-tiroir-menu.liquid` : même `linklists['main-menu']`, sous-liste des enfants dans `<ul id="sous-doudous" class="msubl">`, rendue toujours, ouverte par classe.
  - `cl-panneau-recherche.liquid` : `<form action="{{ routes.search_url }}" role="search">` avec `name="q"` et `type=product,article` + 4 puces réglables.
  - `cl-pied.liquid` : colonnes depuis `linklists['footer']` (un niveau 1 = une colonne, ses enfants = liens), accordéon mobile par classe `on`.
  - `calinuage.js` module `nav` : ouvrir/fermer méga (clic chevron, survol, Échap), tiroir (burger, voile, Échap, piège de focus simple), panneau recherche (focus sur l'input), accordéons du pied ; met à jour `aria-expanded`.
  - `donnees/navigation.py` : `menus_attendus()` (données en dur, copiées de `SEO menu et collections.md` § Menu) et `poser(env, transport=None)` : `verifier_boutique` puis `menuCreate` / `menuUpdate` (recherche par handle) ; les `url` pointent `/collections/<handle>`, `/blogs/conseils`, `/pages/<handle>`.
- [ ] **Step 4 : lancer les tests** ; attendu : tout vert. Puis `python3 donnees/navigation.py` (pose réelle) et `bash outils/pousser.sh`.
- [ ] **Step 5 : contrôle visuel** à 390 et 1440 px sur l'aperçu (voir Task 10 pour le cookie d’aperçu et le mot de passe) : tiroir, méga, recherche, pied.
- [ ] **Step 6 : commit** `feat(calinuage): entete, mega-menu, tiroir mobile et pied`.

---

### Task 3 : Données du catalogue (collections, SEO, métachamps)

**Files :**
- Create : `donnees/catalogue.py`, `donnees/metachamps.py`
- Modify : `tests/test_donnees.py`
- Test : `tests/test_donnees.py`

**Interfaces :**
- Consumes : `maquette-v2/cats_seo.py` (`CATS`, `ORDRE`) comme source unique des textes SEO.
- Produces : collections Shopify aux handles `doudou`, `doudou-personnalise`, `doudou-lapin`, `ours-en-peluche`, `doudou-plat`, `cadeau-naissance`, `cadeau-naissance-garcon`, `coffret-naissance` ; `seo { title description }` depuis `CATS[k]["title"]`, `["meta"]` ; métachamps de collection `cl.intro` (single_line_text), `cl.seo_h2` (single_line_text), `cl.seo_texte` (rich_text_field), `cl.faq` (json : liste `{q, a}`) ; métachamps produit `cl.trait`, `cl.certificat_reference`, `cl.matiere`, `cl.dimensions`, `cl.entretien`, `cl.fabricant`, `cl.reference_modele`, `cl.animal`, `cl.format` (single_line_text) et `cl.tous_ages` (boolean).

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_collections_depuis_cats_seo():
    import catalogue
    c = catalogue.collections_attendues()
    assert set(c) == {"doudou", "doudou-personnalise", "doudou-lapin", "ours-en-peluche",
                      "doudou-plat", "cadeau-naissance", "cadeau-naissance-garcon", "coffret-naissance"}
    assert c["doudou"]["title"] == "Doudou bébé, tous nos doudous"
    assert c["doudou-lapin"]["seo"]["title"].endswith("| Calinuage")
    assert all(len(x["seo"]["description"]) <= 160 for x in c.values())

def test_aucun_crochet_dans_les_textes_publies():
    import catalogue
    for h, x in catalogue.collections_attendues().items():
        for champ in ("title", "intro", "seo_h2"):
            assert "[" not in x.get(champ, ""), (h, champ)

def test_metachamps_definis():
    import metachamps
    noms = {(d["ownerType"], d["key"]) for d in metachamps.definitions()}
    for k in ("trait", "certificat_reference", "matiere", "dimensions", "entretien", "fabricant",
              "reference_modele", "animal", "format", "tous_ages"):
        assert ("PRODUCT", k) in noms, k
    for k in ("intro", "seo_h2", "seo_texte", "faq"):
        assert ("COLLECTION", k) in noms, k
```

- [ ] **Step 2 : lancer** ; attendu : FAIL (modules absents).
- [ ] **Step 3 : implémenter**
  - `catalogue.py` : `collections_attendues()` construit le dict depuis `cats_seo.CATS` (+ `coffret-naissance` écrit à la main : title « Coffret naissance », meta tirée de `CollectionCadeauV2`), `poser(env)` : `verifier_boutique`, puis pour chaque handle `collectionCreate` ou `collectionUpdate` avec `ruleSet` (collections automatiques : `doudou` = `product_type` contient « Doudou » ; `doudou-lapin` = tag `animal:lapin` ; `ours-en-peluche` = tag `animal:ours` ; `doudou-plat` = tag `format:plat` ; `doudou-personnalise` = tag `format:perso` ; `cadeau-naissance` = tag `cadeau` ; `cadeau-naissance-garcon` = tag `cadeau-garcon` ; `coffret-naissance` = `product_type` « Coffret »), puis `metafieldsSet` (FAQ en JSON, texte en rich text). Les FAQ qui contiennent des crochets (délai, lettres) sont **omises** à la pose et reviennent quand la donnée existe.
  - `metachamps.py` : `definitions()` + `poser(env)` via `metafieldDefinitionCreate` (ignorer l'erreur « taken »), `pin: true`, accès storefront `PUBLIC_READ`.
- [ ] **Step 4 : tests verts**, puis `python3 donnees/metachamps.py && python3 donnees/catalogue.py` ; contrôle par requête `collections(first: 20) { nodes { handle title seo { title } } }`.
- [ ] **Step 5 : commit** `feat(calinuage): collections SEO et metachamps par API`.

---

### Task 4 : Carte produit, collection et filtres mobiles

**Files :**
- Create : `theme/snippets/cl-carte-produit.liquid`, `theme/snippets/cl-illus.liquid`, `theme/snippets/cl-fil-ariane.liquid`, `theme/sections/cl-collection.liquid`, `theme/templates/collection.json`, `theme/templates/list-collections.json`
- Modify : `theme/assets/calinuage.js` (module `filtres`, `tri`, `ajout-rapide`)
- Test : `tests/test_theme.py`

**Interfaces :**
- Consumes : métachamps `cl.trait`, `cl.animal`, `cl.format` (Task 3), `collection.metafields.cl.*`.
- Produces : `{% render 'cl-carte-produit', produit: product %}` (utilisé par l'accueil, la recherche, le panier) ; `{% render 'cl-illus', animal: ..., forme: ... %}` (repli quand le produit n'a pas d'image).

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_collection_h1_et_bloc_seo():
    s = (THEME / "sections/cl-collection.liquid").read_text()
    assert "<h1" in s and "collection.title" in s
    assert "collection.metafields.cl.seo_h2" in s and "collection.metafields.cl.faq" in s
    assert "collection.products_count == 0" in s or "paginate.items == 0" in s, "état vide attendu"

def test_carte_sans_prix_barre_ni_compteur():
    s = (THEME / "snippets/cl-carte-produit.liquid").read_text()
    assert "compare_at_price" not in s
    assert not re.search(r"(?i)vendus|en stock|plus que", s)
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter** en portant `collection()` de `site.py` :
  - fil d'Ariane, H1 = `collection.title`, intro = `collection.metafields.cl.intro` ;
  - onglets (liste des collections du menu `main-menu` > Doudous) ;
  - filtres : **filtres natifs Shopify** (`collection.filters`, à activer dans l'app Search & Discovery sur les tags `animal:` et l'option Coloris) ; panneau ordinateur en puces, feuille du bas mobile identique à la maquette ; tri = `<details>` stylé comme `.sortbtn`/`.sortpop` qui pose `?sort_by=` ;
  - grille 2 colonnes mobile / 4 ordinateur, `{% paginate collection.products by 24 %}` ;
  - état vide « Aucun doudou pour ce choix » + bouton ;
  - bloc SEO : `cl.seo_h2`, `cl.seo_texte`, « À découvrir aussi » (autres collections du menu), FAQ en `<details>` (accessible sans JS) ;
  - bannière coffret en bloc de section.
  - carte : image `product.featured_media` (`image_url: width: 600`, `loading="lazy"`, `width`/`height`) ou `cl-illus` ; pastille « Dès la naissance » si `cl.tous_ages`, « Brodé au prénom » si `cl.format == 'perso'` ; trait en italique ; prix `product.price | money` ; bouton + = `<form action="{{ routes.cart_add_url }}">` avec `id` de la première variante disponible (ajout rapide intercepté par le module panier, Task 7).
- [ ] **Step 4 : tests verts, push, contrôle 390 px** de `/collections/doudou` (état vide tant que tout est DRAFT : c'est le cas Review Focus 3).
- [ ] **Step 5 : commit** `feat(calinuage): carte produit et collections`.

---

### Task 5 : Accueil (castelet et sections)

**Files :**
- Create : `theme/sections/cl-castelet.liquid`, `cl-garanties.liquid`, `cl-moments.liquid`, `cl-une.liquid`, `cl-double.liquid`, `cl-coffret.liquid`, `cl-preuves.liquid`, `cl-guides.liquid`, `cl-faq.liquid` ; Modify : `theme/templates/index.json`
- Test : `tests/test_theme.py`

**Interfaces :**
- Consumes : `cl-carte-produit` (Task 4), images d’ambiance téléversées dans Fichiers (`visuels/ambiance/*.jpg`, Task 9).
- Produces : sections réutilisables par les pages (`cl-faq`, `cl-preuves`, `cl-double`).

- [ ] **Step 1 : test de copy (doit échouer)**

```python
COPY_ACCUEIL = ["Le tout premier ami de votre enfant.",
                "Des doudous tout doux, choisis un par un, avec leur preuve de sécurité écrite sur chaque fiche.",
                "Un doudou pour chaque étape", "Les doudous qu'on serre fort",
                "Un pour la maison, son jumeau pour la crèche", "Le coffret naissance, prêt à offrir",
                "Chaque doudou porte sa preuve"]

def test_copy_accueil_reprise():
    tout = (THEME / "templates/index.json").read_text() + "".join(
        (THEME / f"sections/{n}.liquid").read_text() for n in
        ["cl-castelet", "cl-moments", "cl-une", "cl-double", "cl-coffret", "cl-preuves"])
    manquantes = [p for p in COPY_ACCUEIL if p not in tout and p.replace("'", "\\u0027") not in tout]
    assert manquantes == [], manquantes
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter** chaque section en portant le corps correspondant de `maquette-v2/sources/AccueilV2.dc.html` (accueil v2) et la constante `CASTELET` de `site.py` ; toute la copy en réglages de section avec la valeur de la maquette en `default`, puis recopiée dans `index.json`. Les états interactifs de la maquette (`{{s...}}`) deviennent : FAQ en `<details>`, coffret = lien vers `/pages/coffret-naissance`, traits = métachamp. Animations : CSS existant (rideaux `castL/castR`, `reveal`, `breathe`) ; `prefers-reduced-motion` conservé.
- [ ] **Step 4 : tests verts, push**, contrôle 390 px : CTA au-dessus de la ligne de flottaison, castelet sous les boutons, aucun débordement.
- [ ] **Step 5 : commit** `feat(calinuage): accueil et castelet`.

---

### Task 6 : Fiche produit et fiche personnalisée

**Files :**
- Create : `theme/sections/cl-produit.liquid`, `theme/sections/cl-produit-perso.liquid`, `theme/snippets/cl-jsonld-produit.liquid`, `theme/templates/product.json`, `theme/templates/product.perso.json`
- Modify : `theme/assets/calinuage.js` (modules `galerie`, `perso`)
- Test : `tests/test_theme.py`

**Interfaces :**
- Consumes : métachamps produit (Task 3), module panier (Task 7) via l'événement `cl:ajout` (`document.dispatchEvent(new CustomEvent('cl:ajout', {detail: formData}))`).
- Produces : le formulaire `<form data-cl-ajout>` que **seul** le module panier écoute.

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_fiche_affiche_fabricant_avant_achat():
    s = (THEME / "sections/cl-produit.liquid").read_text()
    i_fab = s.find("cl.fabricant"); i_btn = s.find("data-cl-ajout")
    assert 0 <= i_fab and 0 <= i_btn
    assert "Attention" in s and "dès la naissance" in s.lower()

def test_perso_proprietes_et_mention_L221_28():
    s = (THEME / "sections/cl-produit-perso.liquid").read_text()
    for prop in ('name="properties[Prénom]"', 'name="properties[Écriture]"', 'name="properties[Fil]"'):
        assert prop in s, prop
    assert "L221-28" in s and s.find("L221-28") < s.find("data-cl-ajout")
    assert 'maxlength="{{ section.settings.lettres_max }}"' in s

def test_jsonld_sans_avis():
    s = (THEME / "snippets/cl-jsonld-produit.liquid").read_text()
    assert "aggregateRating" not in s and "review" not in s.lower()
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter**
  - `cl-produit` : port de `FicheV2` (sources + transformations `fiche()` de `site.py`, retouche de Raji comprise : titre 42 px, sans la phrase sous le titre) ; galerie = `product.media` (`image_url: width: 1200`, vignettes), repli `cl-illus` ; coloris = option `Coloris` (pastilles liées aux variantes) ; formule « Seul / En double » = option `Formule` de la variante (le second doudou porte l'avantage réel dans le prix de la variante, jamais de prix barré) ; « Qui est X ? » = `cl.trait` ; accordéons depuis métachamps, **masqués quand le métachamp est vide** (Review Focus 4) ; mention « Attention : dès la naissance » et bloc fabricant/responsable UE avant le bouton ; barre fixe mobile.
  - `cl-produit-perso` : port de `pages_extra.PERSO` ; champs `properties[Prénom]` (`maxlength` = réglage `lettres_max`, défaut 12, ajusté à la réponse du fournisseur), `properties[Écriture]`, `properties[Fil]` ; aperçu SVG en direct (module `perso` : texte nettoyé, sans HTML) ; bouton `disabled` tant que le prénom est vide (attribut réel, pas seulement visuel) ; encadré L221-28 avant le bouton.
  - `cl-jsonld-produit` : `Product` + `Offer` (prix, devise, disponibilité, `itemCondition` neuf), sans note ni avis.
- [ ] **Step 4 : tests verts, push**, contrôle sur un produit DRAFT en aperçu (Task 10 crée les produits de travail) : bouton bloqué sans prénom, prénom de 30 caractères coupé à 12, emoji refusé à l'aperçu sans casser la page (Review Focus 2).
- [ ] **Step 5 : commit** `feat(calinuage): fiche produit et fiche personnalisee`.

---

### Task 7 : Panier (tiroir et page)

**Files :**
- Create : `theme/snippets/cl-tiroir-panier.liquid`, `theme/sections/cl-panier.liquid`, `theme/templates/cart.json`
- Modify : `theme/assets/calinuage.js` (module `panier`), `theme/sections/cl-entete.liquid` (rendu du tiroir)
- Test : `tests/test_theme.py`

**Interfaces :**
- Consumes : `<form data-cl-ajout>` et l'événement `cl:ajout` (Task 6), boutons + des cartes (Task 4).
- Produces : `panier.ajouter(formData)`, `panier.rafraichir()` (Section Rendering API : `/?sections=cl-tiroir-panier`), compteur `[data-cl-compteur]`.

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_un_seul_ecouteur_d_ajout():
    js = (THEME / "assets/calinuage.js").read_text()
    assert js.count("addEventListener('submit'") + js.count('addEventListener("submit"') == 1

def test_commander_desactive_si_vide():
    for f in ("snippets/cl-tiroir-panier.liquid", "sections/cl-panier.liquid"):
        s = (THEME / f).read_text()
        assert "cart.item_count == 0" in s and "disabled" in s, f

def test_proprietes_affichees_dans_le_panier():
    s = (THEME / "snippets/cl-tiroir-panier.liquid").read_text()
    assert "item.properties" in s and "item.product.title" in s
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter** : un écouteur `submit` délégué sur `document` (filtre `form[data-cl-ajout], form[action$="/cart/add"]`), `fetch('/cart/add.js')` avec verrou anti double clic (bouton `aria-busy`, ignoré tant que la requête court : Review Focus 1), puis `rafraichir()` et ouverture du tiroir ; erreurs 422 affichées dans le tiroir ; quantités et retrait par `/cart/change.js` ; « Livraison offerte sur toute la commande » ; propriétés de ligne affichées (Prénom, Écriture, Fil) ; suggestion plaid = collection `coffret-naissance` ou produit réglable ; page panier = port de `PanierV2` (barre fixe mobile).
- [ ] **Step 4 : tests verts, push**, contrôle : ajout double clic rapide = 1 ligne qty 2 ; panier vide = « Commander » désactivé.
- [ ] **Step 5 : commit** `feat(calinuage): tiroir panier et page panier`.

---

### Task 8 : Pages de contenu, blog, recherche, 404

**Files :**
- Create : `theme/sections/cl-page-securite.liquid`, `cl-page-aide.liquid`, `cl-page.liquid`, `cl-blog.liquid`, `cl-article.liquid`, `cl-recherche.liquid`, `cl-404.liquid`, `theme/templates/page.json`, `page.securite.json`, `page.aide.json`, `page.coffret.json`, `blog.json`, `article.json`, `search.json`, `404.json`
- Create : `donnees/pages.py`
- Test : `tests/test_theme.py`, `tests/test_donnees.py`

**Interfaces :**
- Consumes : `cl-carte-produit`, `cl-faq`, `cl-preuves`, `cl-coffret`.
- Produces : pages Shopify `securite-doudou`, `aide`, `coffret-naissance`, blog `conseils` (articles : « Comment choisir le premier doudou de bébé » publié ; les 5 autres en brouillon jusqu'à rédaction).

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_contact_par_formulaire_shopify():
    s = (THEME / "sections/cl-page-aide.liquid").read_text()
    assert "{% form 'contact' %}" in s

def test_recherche_etat_vide():
    s = (THEME / "sections/cl-recherche.liquid").read_text()
    assert "search.results_count == 0" in s and "routes.search_url" in s

def test_pages_attendues():
    import pages
    assert {p["handle"] for p in pages.pages_attendues()} >= {"securite-doudou", "aide", "coffret-naissance"}
    assert all("\u2014" not in p["body"] for p in pages.pages_attendues())
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter** en portant `SECU`, `AIDE`, `COFF`, `GUIDE`, `LEGAL`, `P404` de `gen_pages.py` et `BLOG`, `RECH` de `pages_extra.py` ; pages légales = `shop.policies` (CGV, confidentialité, remboursement) rendues par `cl-page` avec la mise en page `LegalV2`, contenu posé par `shopPolicyUpdate` à la SHIP GATE (hors de ce plan) ; contact = `{% form 'contact' %}` avec message de confirmation ; coffret = page avec composer qui ajoute le produit coffret + propriétés (`Doudou`, `Plaid`, `Message`) via le module panier.
- [ ] **Step 4 : tests verts**, `python3 donnees/pages.py`, push, contrôle 390 px des 7 gabarits.
- [ ] **Step 5 : commit** `feat(calinuage): pages, blog, recherche et 404`.

---

### Task 9 : Produits de travail en DRAFT et images

**Files :**
- Create : `donnees/produits_dev.py`, `donnees/images.py`
- Test : `tests/test_donnees.py`

**Interfaces :**
- Consumes : métachamps (Task 3), sourcing `_donnees/sourcing-seo/selection_finale.json`.
- Produces : produits DRAFT : « Plume, doudou plat lapin » (sourcing L1, 1005005829547122), 4 doudous personnalisés (lapin, lion, panda, oie ; gabarit `product.perso`, prix 29,90 €), 1 coffret ; tags `animal:*`, `format:*`, `cadeau` ; images d'ambiance téléversées par `fileCreate`.

- [ ] **Step 1 : tests (doivent échouer)**

```python
def test_produits_restent_en_brouillon():
    import produits_dev
    assert all(p["status"] == "DRAFT" for p in produits_dev.produits_attendus())

def test_perso_au_bon_gabarit_et_prix():
    import produits_dev
    perso = [p for p in produits_dev.produits_attendus() if "format:perso" in p["tags"]]
    assert len(perso) == 4
    assert all(p["templateSuffix"] == "perso" and p["prix"] == "29.90" for p in perso)

def test_aucune_mention_d_age():
    import produits_dev, re
    for p in produits_dev.produits_attendus():
        assert not re.search(r"\b\d+\s*(mois|ans)\b|\b3\+|0-3", p["descriptionHtml"]), p["title"]
```

- [ ] **Step 2 : lancer** ; attendu : FAIL.
- [ ] **Step 3 : implémenter** `productSet` avec `id` quand le produit existe déjà (mémoire : productSet n'est pas idempotent sans id ; retrouver par handle), statut `DRAFT`, métachamps texte **laissés vides** quand la donnée fournisseur manque (la fiche les masque) ; `images.py` téléverse `visuels/ambiance/*.jpg` en PNG ou JPG (jamais webp, mémoire) et renvoie les URLs CDN utilisées par les sections.
- [ ] **Step 4 : tests verts**, pose réelle, contrôle par requête `products(query: "status:draft")`.
- [ ] **Step 5 : commit** `feat(calinuage): produits de travail en brouillon`.

---

### Task 10 : Harnais sur l'aperçu et passe mobile

**Files :**
- Create : `outils/verif_calinuage.py`
- Test : le harnais lui-même (contrôle négatif obligatoire)

**Interfaces :**
- Consumes : `theme/.theme_id`, `SHOPIFY_STOREFRONT_PASSWORD` dans `~/.shopify-calinuage.env` (à demander à Raji : Boutique en ligne, Préférences, mot de passe), `_Scripts/cdp_headless.py`.
- Produces : `python3 outils/verif_calinuage.py [--negatif]` : code 0 si tout passe.

- [ ] **Step 1 : écrire le harnais** : ouvre `/password`, soumet le mot de passe, pose `preview_theme_id`, **contrôle que l'id servi dans `Shopify.theme.id` est bien celui du thème Calinuage** (mémoire : l'aperçu sans cookie sert le thème en ligne), puis pour chaque URL (`/`, `/collections/doudou`, `/collections/doudou-personnalise`, une fiche, une fiche perso, `/cart`, `/search?q=lapin`, `/search?q=zzz`, `/pages/securite-doudou`, `/pages/aide`, `/pages/coffret-naissance`, `/blogs/conseils`, `/404-test`) : HTTP 200 (404 pour la dernière), lire le code HTTP avant de conclure (mémoire : 429 lu comme page vide) ; dans le HTML initial : tous les liens de `navigation.menus_attendus()` présents ; aucune chaîne interdite (le tiret cadratin U+2014, `fonts.googleapis`, `[PRIX`, `[âge`, `ne convient pas`, `vendus`, `aggregateRating`) ; puis Chrome à 390 px : `scrollWidth == 390`, CTA principal atteint par hit-test (`elementFromPoint`, mémoire : `.click()` ment).
- [ ] **Step 2 : contrôle négatif** : `--negatif` injecte une chaîne interdite dans une copie locale de la page d'accueil et vérifie que le harnais échoue (mémoire : un contrôle qui ne contrôle rien reste vert).
- [ ] **Step 3 : lancer sur l'aperçu** ; corriger jusqu'à 0 échec ; captures 390 et 1440 de chaque gabarit dans `build-theme/captures/2026-10-xx/`.
- [ ] **Step 4 : Lighthouse local** (`npx lighthouse@12`, mémoire : PSI simulé trompe) sur l'accueil et une fiche, mobile : noter LCP et CLS, corriger ce qui dépasse 2,5 s et 0,1.
- [ ] **Step 5 : commit** `test(calinuage): harnais apercu et passe mobile` ; lien d'aperçu donné à Raji.

---

## Hors de ce plan (après le thème)

- Contenu légal réel (entité, adresse, e-mail) et `shopPolicyUpdate` : à la SHIP GATE.
- Vrais produits : à l'arrivée des certificats (messages vendeurs en attente).
- Publication du thème : geste de Raji, après SHIP GATE 5/5.
- Merchant Center : étape 7b.
