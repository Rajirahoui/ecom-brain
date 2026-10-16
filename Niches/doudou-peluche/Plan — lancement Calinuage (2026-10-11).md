# Lancement Calinuage : plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** amener Calinuage de la maquette figée à un store Shopify complet en brouillon, après avoir prouvé que la niche tient (sourcing certifié, plancher, panier) et rempli le persona.

**Architecture:** trois chantiers en série avec une porte entre eux. A (sourcing et plancher) rend un verdict GO ou NO-GO écrit ; B (persona) remplit le BRIEF ; C (build) ne démarre que sur GO de A et sur la boutique créée par Raji. Le build réutilise la méthode Chateliers (Admin API, sections Liquid tirées de la maquette canvas) dans un dossier propre `Niches/doudou-peluche/build-theme/`.

**Tech Stack:** Python 3 (stdlib + openpyxl), pytest, Shopify Admin GraphQL API (client_credentials), `_Scripts/cdp_headless.py` (relevés navigateur), `_Scripts/build_recherche.py`, `_Scripts/seuils_sourcing.py`, Ubersuggest MCP, TrendTrack API.

**Spec:** `Niches/doudou-peluche/BRIEF NICHE.md` (§0), maquette https://claude.ai/artifact/3tRAzJQiDX6joAobhzTzpb (figée), analyse `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-11 — Doudou-nounours et plaid/Synthèse.md`.

## Global Constraints

- Copy de la maquette reprise **mot pour mot** (validée par Raji le 11/10) ; on ne comble que ce qui manque.
- Zéro tiret cadratin dans tout texte écrit (store, vault, messages).
- Gate HALAL : aucune femme à l'image ; zéro avis, note ou chiffre inventé ; zéro urgence ou rareté fausse ; prix barré seulement s'il est vrai et daté.
- Doudou = jouet : aucun produit en ligne sans certificat CE + EN 71 transmis par le fournisseur ; aucune restriction ni recommandation d'âge (DGCCRF) : uniquement des modèles testés tous âges (0+), affichés « Dès la naissance » ; tout modèle marqué 3+ est refusé (règle du 12/10).
- Aucun délai affiché avant une commande test reçue ; délai décomposé (préparation + acheminement), identique site et flux.
- Produits en `DRAFT`, store sous mot de passe ; passage en `ACTIVE` seulement après SHIP GATE 5/5 et GO de Raji.
- Une niche = un store : aucune écriture Admin API sans vérification du domaine de la boutique Calinuage.
- Seuils : coefficient cible ×2,5 à ×5,5 sur prix livré (marge x4 visée par `seuils_sourcing.py`), panier réalisable ≥ 100 €.
- Prix TTC, rétractation 14 jours, RGPD, mentions légales.

## Review Focus

1. Le jeton Shopify par défaut pointe Chateliers (`~/.shopify-ecombrain.env`) : un build Calinuage lancé sans variable d'environnement écrirait sur le mauvais store. Attendu : refus net avant toute mutation. Test en tâche C1.
2. La conversion maquette vers Liquid réécrit la copy en silence. Attendu : chaque phrase de la maquette retrouvée telle quelle dans les sections. Test en tâche C2.
3. Un emplacement `[PRIX]`, `[âge du certificat]` ou `[délai…]` arrive en ligne. Attendu : le harnais refuse le thème. Test en tâche C5.
4. Un produit part en `ACTIVE` ou avec un `compareAtPrice` sans justification. Attendu : le harnais échoue. Test en tâche C4.
5. Un fournisseur promet un certificat sans le transmettre. Attendu : le produit reste hors catalogue, la colonne certificat vaut « à relever » et bloque le GO. Règle en tâche A2, contrôle en A4.

---

## Chantier A : sourcing et plancher (verdict GO / NO-GO)

### Task A1 : plancher de détail FR

**Files:**
- Create: `Niches/doudou-peluche/Sourcing — plancher FR (2026-10-xx).md`
- Create: `Niches/doudou-peluche/_donnees/plancher.json`

**Interfaces:**
- Produces: `plancher.json` = `{"requete": str, "date": "AAAA-MM-JJ", "offres": [{"vendeur": str, "marque": str|null, "titre": str, "prix": float, "url": str}]}` par requête, lu par A3 et A4.

- [ ] **Step 1 : relever le bloc Shopping et Amazon FR** pour `doudou`, `peluche`, `ours en peluche`, `doudou bebe` avec `python3 _Scripts/cdp_headless.py` (profil neuf, une navigation par page). Noter vendeur, marque, titre, prix, URL. Aucun chiffre sans page vue.
- [ ] **Step 2 : lire la hiérarchie de marques** : part des offres sans marque contre Jellycat, Kaloo, Doudou et Compagnie, Moulin Roty, Histoire d'Ours. Relever aussi ma-peluche.fr et peluche.fr (prix rendus en JS, via le navigateur headless).
- [ ] **Step 3 : écrire la note** : médiane par tier (sans marque, marque), prix le plus bas à titre identique, conclusion sur la place d'un doudou sans marque à 20-60 €.
- [ ] **Step 4 : commit** `git add "Niches/doudou-peluche" && git commit -m "docs(calinuage): plancher detail FR doudou et peluche"`

### Task A2 : sourcing certifié

**Files:**
- Create: `Niches/doudou-peluche/Sourcing — tableau produits.md`
- Create: `Niches/doudou-peluche/_donnees/sourcing.json`

**Interfaces:**
- Produces: `sourcing.json` = `[{"produit": str, "fournisseur": str, "url": str, "prix_achat": float, "port": float, "delai_affiche": str, "poids_g": int|null, "certificat_ce_en71": "transmis"|"promis"|"absent"|"à relever", "age_certificat": str|"à relever"}]`.

- [ ] **Step 1 : chercher 3 candidats par modèle** de la maquette (ourson, lapin, doudou nuage, ourson chocolat) sur AliExpress (tri par ventes, Chrome visible si la fiche est bloquée) puis 1688 si rien. Lire le titre, pas le prix.
- [ ] **Step 2 : demander les certificats** par la messagerie vendeur (CE, EN 71-1/2/3, âge). Statut `transmis` seulement à réception du document ; `promis` ne compte pas.
- [ ] **Step 3 : écrire le tableau** avec lien fournisseur direct `fr.aliexpress.com/item/<id>.html`, prix livré, poids, délai affiché, statut certificat.
- [ ] **Step 4 : commit** `git commit -m "docs(calinuage): sourcing doudous et statut des certificats"`

### Task A3 : économie unitaire et coffret ≥ 100 €

**Files:**
- Create: `Niches/doudou-peluche/build-theme/economie.py`
- Test: `Niches/doudou-peluche/build-theme/tests/test_economie.py`

**Interfaces:**
- Consumes: `sourcing.json`, `plancher.json`, `_Scripts/seuils_sourcing.prix_achat_max(prix_vente, multiple)`.
- Produces: `coefficient(prix_vente_ttc: float, achat_livre: float) -> float` (sur prix HT, TVA 20 %) et `coffret(lignes: list[dict]) -> dict` rendant `{"prix": float, "cout": float, "coefficient": float, "panier_ok": bool}`.

- [ ] **Step 1 : écrire le test**

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from economie import coefficient, coffret

def test_coefficient_sur_prix_ht():
    assert coefficient(36.0, 10.0) == 3.0

def test_coffret_sous_100_refuse():
    r = coffret([{"prix": 39.0, "cout": 9.0}, {"prix": 29.0, "cout": 7.0}])
    assert r["prix"] == 68.0 and r["panier_ok"] is False

def test_coffret_au_dessus_de_100():
    r = coffret([{"prix": 49.0, "cout": 11.0}, {"prix": 45.0, "cout": 10.0}, {"prix": 12.0, "cout": 1.5}])
    assert r["prix"] == 106.0 and r["panier_ok"] is True
    assert round(r["coefficient"], 2) == round((106.0 / 1.2) / 22.5, 2)
```

- [ ] **Step 2 : lancer** `python3 -m pytest Niches/doudou-peluche/build-theme/tests/test_economie.py -v` ; attendu : échec, module absent.
- [ ] **Step 3 : écrire le module**

```python
"""Economie unitaire Calinuage : coefficient sur prix HT et coffret."""
TVA = 1.2
PANIER_MIN = 100.0

def coefficient(prix_vente_ttc, achat_livre):
    return round((prix_vente_ttc / TVA) / achat_livre, 2)

def coffret(lignes):
    prix = round(sum(l["prix"] for l in lignes), 2)
    cout = round(sum(l["cout"] for l in lignes), 2)
    return {"prix": prix, "cout": cout,
            "coefficient": (prix / TVA) / cout if cout else 0.0,
            "panier_ok": prix >= PANIER_MIN}
```

- [ ] **Step 4 : relancer** ; attendu : 3 tests verts.
- [ ] **Step 5 : appliquer** aux candidats de A2 et au coffret (doudou + plaid bébé + carte) ; consigner les chiffres dans `Sourcing — tableau produits.md`.
- [ ] **Step 6 : commit** `git commit -m "feat(calinuage): economie unitaire et coffret"`

### Task A4 : classeur et verdict

**Files:**
- Create: `Niches/doudou-peluche/_donnees/recherche_rows.json`
- Create: `Niches/doudou-peluche/Recherche.xlsx`
- Modify: `Niches/doudou-peluche/_index.md` (statut, etape_suivante)

- [ ] **Step 1 : remplir les lignes** au format de `_Scripts/build_recherche.py` (colonnes A-Q du template, colonnes ajoutées `CERTIFICAT CE EN 71`, `AGE CERTIFICAT`, `COEFFICIENT`, `PANIER COFFRET`), toute donnée absente écrite « à relever ».
- [ ] **Step 2 : générer** `python3 _Scripts/build_recherche.py "Niches/doudou-peluche/_donnees/recherche_rows.json" "Niches/doudou-peluche/Recherche.xlsx"`.
- [ ] **Step 3 : verdict binaire** dans `_index.md` : GO si au moins 3 doudous ont un certificat `transmis`, un coefficient ≥ 2,5 et un coffret `panier_ok` ; sinon NO-GO avec la colonne qui tue.
- [ ] **Step 4 : commit** `git commit -m "docs(calinuage): classeur et verdict sourcing"`

---

## Chantier B : persona (BRIEF § 1-3 et 5-8)

### Task B1 : vocabulaire exact des mères

**Files:**
- Create: `Niches/doudou-peluche/Persona — relevé terrain.md`
- Modify: `Niches/doudou-peluche/BRIEF NICHE.md` (§ 1-3, 5-8 ; mots signature et valeur 5 du § 0)

- [ ] **Step 1 : relever des verbatims datés** (avec URL) : avis Amazon FR des doudous les plus vendus, forums parents (questions « doudou perdu », « premier doudou », « doudou lavable », « à quel âge »), commentaires des pubs Meta concurrentes (TrendTrack `ads/query`, mots-clés doudou, peluche).
- [ ] **Step 2 : classer** douleurs par intensité, désirs, objections, déclencheurs d'achat (naissance, cadeau, doudou perdu).
- [ ] **Step 3 : remplir le BRIEF** : démographie, psychographie, journée type, douleurs, désirs, objections avec réponse prévue, vocabulaire exact (mots signature du § 0), awareness, angle, preuve, SEO (têtes déjà mesurées : `peluche` 33 100, `doudou` 33 100, `doudou bebe` 14 800). Arrêter la valeur 5 avec les 4 tests de `marque.md`.
- [ ] **Step 4 : contrôle copy** : chaque objection a sa réponse dans une section de la maquette ou dans un bloc à ajouter ; aucune phrase de la maquette n'est réécrite.
- [ ] **Step 5 : commit** `git commit -m "docs(calinuage): persona BRIEF 1-3 et 5-8"`

---

## Chantier C : build Shopify (après GO de A4)

### Task C0 : création du store (geste de Raji)

- [ ] **Step 1 : Raji crée le store** (compte Partner, client transfer store, décision du 26/08) et l'app custom ; il me transmet domaine `.myshopify.com`, client id et secret.
- [ ] **Step 2 : écrire** `~/.shopify-calinuage.env` (chmod 600, hors vault) avec `SHOPIFY_SHOP`, `SHOPIFY_API_VERSION`, `SHOPIFY_CLIENT_ID`, `SHOPIFY_CLIENT_SECRET`, `SHOPIFY_ACCESS_TOKEN`.
- [ ] **Step 3 : jeton** `SHOPIFY_ENV_FILE=~/.shopify-calinuage.env bash _Scripts/shopify_token.sh`.
- [ ] **Step 4 : mapping** niche ↔ store inscrit dans `🗂️ DASHBOARD.md` et `store_url` de `_index.md`.

### Task C1 : garde-fou boutique

**Files:**
- Create: `Niches/doudou-peluche/build-theme/boutique.py`
- Test: `Niches/doudou-peluche/build-theme/tests/test_boutique.py`

**Interfaces:**
- Produces: `charger_env(chemin: str) -> dict`, `graphql(env: dict, requete: str, variables: dict|None=None, transport=None) -> dict`, `verifier_boutique(env: dict, domaine_attendu: str, transport=None) -> None` (lève `MauvaiseBoutique`). Tout script d'écriture de C2-C5 appelle `verifier_boutique` avant la première mutation.

- [ ] **Step 1 : écrire le test**

```python
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import verifier_boutique, charger_env, MauvaiseBoutique

def faux_transport(domaine):
    def t(env, requete, variables):
        return {"data": {"shop": {"name": "x", "myshopifyDomain": domaine}}}
    return t

def test_refuse_chateliers():
    env = {"SHOPIFY_SHOP": "vzfbgt-k0.myshopify.com", "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2025-07"}
    with pytest.raises(MauvaiseBoutique):
        verifier_boutique(env, "calinuage-test.myshopify.com", transport=faux_transport("vzfbgt-k0.myshopify.com"))

def test_accepte_calinuage():
    env = {"SHOPIFY_SHOP": "calinuage-test.myshopify.com", "SHOPIFY_ACCESS_TOKEN": "t", "SHOPIFY_API_VERSION": "2025-07"}
    verifier_boutique(env, "calinuage-test.myshopify.com", transport=faux_transport("calinuage-test.myshopify.com"))

def test_refuse_env_par_defaut(tmp_path):
    with pytest.raises(MauvaiseBoutique):
        charger_env(str(Path.home() / ".shopify-ecombrain.env"))
```

- [ ] **Step 2 : lancer** `python3 -m pytest Niches/doudou-peluche/build-theme/tests/test_boutique.py -v` ; attendu : échec, module absent.
- [ ] **Step 3 : écrire le module**

```python
"""Acces Admin API Calinuage, avec refus de toute autre boutique."""
import json
import urllib.request
from pathlib import Path

ENV_INTERDIT = Path.home() / ".shopify-ecombrain.env"   # boutique Chateliers


class MauvaiseBoutique(RuntimeError):
    pass


def charger_env(chemin):
    p = Path(chemin).expanduser()
    if p.resolve() == ENV_INTERDIT.resolve():
        raise MauvaiseBoutique("Ce fichier pointe la boutique Chateliers, pas Calinuage.")
    env = {}
    for ligne in p.read_text().splitlines():
        if "=" in ligne and not ligne.lstrip().startswith("#"):
            k, v = ligne.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def _http(env, requete, variables):
    url = f"https://{env['SHOPIFY_SHOP']}/admin/api/{env['SHOPIFY_API_VERSION']}/graphql.json"
    corps = json.dumps({"query": requete, "variables": variables or {}}).encode()
    req = urllib.request.Request(url, data=corps, headers={
        "Content-Type": "application/json",
        "X-Shopify-Access-Token": env["SHOPIFY_ACCESS_TOKEN"]})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def graphql(env, requete, variables=None, transport=None):
    return (transport or _http)(env, requete, variables)


def verifier_boutique(env, domaine_attendu, transport=None):
    rep = graphql(env, "{ shop { name myshopifyDomain } }", transport=transport)
    domaine = rep["data"]["shop"]["myshopifyDomain"]
    if domaine != domaine_attendu:
        raise MauvaiseBoutique(f"Boutique servie {domaine}, attendue {domaine_attendu}.")
```

- [ ] **Step 4 : relancer** ; attendu : 3 tests verts.
- [ ] **Step 5 : commit** `git commit -m "feat(calinuage): garde-fou boutique avant toute ecriture"`

### Task C2 : maquette vers sections Liquid

**Files:**
- Create: `Niches/doudou-peluche/build-theme/maquette/` (Main.dc.html, Fiche.dc.html lus depuis l'artifact par `Artifact action:"read"` avec `path`)
- Create: `Niches/doudou-peluche/build-theme/convertir.py`
- Create: `Niches/doudou-peluche/build-theme/sections/cl-accueil.liquid`, `cl-fiche.liquid`, `cl-header.liquid`, `cl-footer.liquid`
- Test: `Niches/doudou-peluche/build-theme/tests/test_convertir.py`

**Interfaces:**
- Produces: `phrases_maquette(html: str) -> list[str]` (textes visibles de la maquette) et `convertir(html: str, page: str) -> str` (section Liquid : tokens de palette en variables CSS `--cl-*`, boucles `sc-for` en `{% for %}` sur collections et produits Shopify, emplacements `[PRIX]` remplacés par `{{ product.price | money }}`).

- [ ] **Step 1 : écrire le test**

```python
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from convertir import phrases_maquette, convertir

RACINE = Path(__file__).resolve().parents[1]

def test_copy_maquette_conservee_mot_pour_mot():
    html = (RACINE / "maquette/Main.dc.html").read_text()
    liquid = (RACINE / "sections/cl-accueil.liquid").read_text()
    for phrase in ["Le tout premier ami de votre enfant.", "Chaque doudou porte sa preuve",
                   "Le coffret naissance, prêt à offrir", "Un doudou pour chaque étape"]:
        assert phrase in liquid
    manquantes = [p for p in phrases_maquette(html) if p not in liquid and "[" not in p]
    assert manquantes == []

def test_aucun_residu_de_maquette():
    for f in (RACINE / "sections").glob("cl-*.liquid"):
        t = f.read_text()
        assert "{{t." not in t and "<sc-for" not in t and "<x-dc" not in t
        assert "—" not in t
```

- [ ] **Step 2 : lancer** ; attendu : échec.
- [ ] **Step 3 : écrire `convertir.py`** en reprenant les helpers d'équilibrage de `Niches/arbre-a-chat/build-theme/builder_common.py` (`balance_divs`, `remove_row`), puis générer les quatre sections.
- [ ] **Step 4 : relancer** ; attendu : verts. Toute phrase de la maquette absente est remise, jamais reformulée.
- [ ] **Step 5 : commit** `git commit -m "feat(calinuage): sections Liquid depuis la maquette figee"`

### Task C3 : thème non publié

**Files:**
- Create: `Niches/doudou-peluche/build-theme/pousser_theme.py`

- [ ] **Step 1 :** `verifier_boutique(env, domaine)` puis `themeCreate` (nom « Calinuage v1 », rôle UNPUBLISHED) depuis le thème par défaut, attendre la fin de copie (piège : `themeDuplicate` est asynchrone, lister les fichiers avant de pousser).
- [ ] **Step 2 :** `themeFilesUpsert` des sections, de `templates/index.json` et `templates/product.json`, des polices Fraunces et Nunito auto-hébergées (piège LCP : aucun `fonts.googleapis` dans le thème).
- [ ] **Step 3 : vérifier** en relisant chaque fichier poussé (`theme.files`, paginé au-delà de 250) et en comparant le checksum local.
- [ ] **Step 4 : commit** `git commit -m "feat(calinuage): theme v1 non publie"`

### Task C4 : produits en brouillon

**Files:**
- Create: `Niches/doudou-peluche/build-theme/produits.py`
- Test: `Niches/doudou-peluche/build-theme/tests/test_produits.py`

**Interfaces:**
- Consumes: `sourcing.json` (seuls les certificats `transmis`), Copy (maquette + BRIEF).
- Produces: `entree_produit(ligne: dict) -> dict` (entrée `productSet` : `status: "DRAFT"`, aucun `compareAtPrice`, métachamps `cl.age_certificat`, `cl.norme`, `cl.matiere`, `cl.entretien`).

- [ ] **Step 1 : écrire le test**

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from produits import entree_produit

LIGNE = {"titre": "Nuage, l'ourson tout doux", "prix": 39.0, "certificat_ce_en71": "transmis",
         "age_certificat": "dès la naissance", "matiere": "polyester", "entretien": "30 °C"}

def test_draft_sans_prix_barre():
    e = entree_produit(LIGNE)
    assert e["status"] == "DRAFT"
    assert all("compareAtPrice" not in v for v in e["variants"])

def test_refuse_sans_certificat():
    import pytest
    with pytest.raises(ValueError):
        entree_produit({**LIGNE, "certificat_ce_en71": "promis"})
```

- [ ] **Step 2 : lancer** ; attendu : échec.
- [ ] **Step 3 : écrire `produits.py`** (refus si certificat différent de `transmis`, `status` forcé à `DRAFT`, métachamps depuis la ligne), puis `productSet` avec `id` à la relance (piège : `productSet` n'est pas idempotent sans `id`).
- [ ] **Step 4 : relancer** ; attendu : verts. Contrôle live : chaque produit en `DRAFT`, aperçu par `onlineStorePreviewUrl`.
- [ ] **Step 5 : commit** `git commit -m "feat(calinuage): produits en brouillon avec preuves"`

### Task C5 : pages, politiques et harnais

**Files:**
- Create: `Niches/doudou-peluche/build-theme/verif_calinuage.py`
- Test: `Niches/doudou-peluche/build-theme/tests/test_verif.py`

**Interfaces:**
- Produces: `controles(html_pages: dict[str, str]) -> list[str]` (liste des échecs ; vide = vert).

- [ ] **Step 1 : écrire le test**

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verif_calinuage import controles

def test_emplacement_refuse():
    assert controles({"/": "<p>[PRIX] €</p>"})

def test_tiret_cadratin_refuse():
    assert controles({"/": "<p>doux — sûr</p>"})

def test_avis_invente_refuse():
    assert controles({"/products/nuage": '<span class="note">4,9/5</span>'})

def test_page_propre():
    assert controles({"/": "<h1>Le tout premier ami de votre enfant.</h1>"}) == []
```

- [ ] **Step 2 : lancer** ; attendu : échec.
- [ ] **Step 3 : écrire `verif_calinuage.py`** : refuse `[` suivi d'un mot d'emplacement (`PRIX`, `âge`, `délai`, `référence`), le tiret cadratin, toute note ou nombre d'avis, tout délai chiffré tant que `delai_constate` est vide, et vérifie le mot de passe storefront actif.
- [ ] **Step 4 : pages** : `shopPolicyUpdate` (CGV, retours 14 jours, mentions légales avec l'entité de `00_CERVEAU_MERE/01_Constantes_Operateur`), page « Sécurité de nos doudous », livraison sans délai tant que la commande test n'est pas reçue.
- [ ] **Step 5 : relancer** le test, puis le harnais sur le store servi ; attendu : 0 échec.
- [ ] **Step 6 : commit** `git commit -m "feat(calinuage): harnais gate et pages legales"`

---

## Après le plan

Passe SEO (étape 7), commande test (délai constaté), puis SHIP GATE 5/5 et GO de Raji avant tout `ACTIVE`.
