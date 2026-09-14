# Thème GMC minimal, plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** livrer à Raji un thème d'aperçu « GMC minimal 2026-09-14 », copie du thème en ligne sans bloc formules, sans bump, sans mention « offert », vérifié par harnais, avec un veilleur qui coupe les remises automatiques à la seconde où il le publie.

**Architecture:** le thème en ligne n'est jamais modifié. Un duplicata reçoit 12 substitutions lues et poussées par l'Admin API (`gmc_minimal.py`), chaque substitution affirmant son nombre d'occurrences et ses bornes par équilibrage de balises. Un harnais (`verif_gmc_theme.py`) lit les 20 fiches via `preview_theme_id`, puis le live après bascule. Un veilleur (`veilleur_bascule.py`) sonde le thème MAIN et lance `remises_gmc.py --desactiver` à la bascule. Deux scripts de push existants reçoivent un garde fou (`garde_gmc.py`).

**Tech Stack:** Python 3 stdlib, `build-theme/shopify.py` (`gql`), Admin GraphQL 2025-07, `pytest` pour les fonctions pures, `verif_ajout_panier.py` (Chrome headless CDP) pour l'ajout au panier.

**Spec:** `docs/superpowers/specs/2026-09-14-theme-gmc-minimal-design.md`

## Global Constraints

- Le thème en ligne `199887847807` n'est jamais écrit. Tout script qui écrit refuse un thème de rôle `MAIN` ou dont le nom ne commence pas par `GMC minimal`.
- Les fichiers se lisent depuis le thème cible par l'API, jamais depuis `build-theme/sections/`.
- Chaque substitution affirme son nombre d'occurrences ; bornes par équilibrage de balises ; garde fou de volume par fichier.
- Après tout `themeFilesUpsert` : relecture distante du contenu, égalité exacte.
- Zéro tiret cadratin dans tout ce qui s'écrit (code, vault, messages). Puces d'une ligne.
- Storefront : espacement 1,2 s entre pages, 429 rejoué, un Chrome neuf par run headless.
- `theme.files` pagine à 250.
- Commits : `git commit --only <chemins>` sur la branche `fiche-produit-socle`, jamais de fichiers indexés laissés en attente. Signature `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>`.
- Tous les chemins ci dessous sont relatifs à `Niches/arbre-a-chat/build-theme/` sauf mention contraire. Les tests se lancent depuis ce dossier : `python3 -m pytest -q <fichier>`.

---

### Task 0 : empreintes d'un thème, duplicata, gel annoncé

**Files:**
- Create: `empreintes_theme.py`
- Create: `test_empreintes_theme.py`
- Create: `backup-gmc-2026-09-14/empreintes-live.json` (produit par le script)

**Interfaces:**
- Produces: `empreintes(theme_id) -> dict[str, tuple[str, int]]` (filename vers (checksumMd5, size)), `diff(a, b) -> (modifies, seulement_a, seulement_b)` listes triées, `gid(brut) -> str`. Consommés par les tâches 1, 6, 7.

- [ ] **Step 1 : écrire le test de `diff`**

```python
# test_empreintes_theme.py
from empreintes_theme import diff, gid

def test_diff_separe_modifies_et_absents():
    a = {"x": ("m1", 1), "y": ("m2", 2), "z": ("m3", 3)}
    b = {"x": ("m1", 1), "y": ("mX", 2), "w": ("m4", 4)}
    assert diff(a, b) == (["y"], ["z"], ["w"])

def test_diff_identique_rend_trois_listes_vides():
    a = {"x": ("m1", 1)}
    assert diff(a, dict(a)) == ([], [], [])

def test_gid_accepte_id_nu_et_gid():
    assert gid("42") == "gid://shopify/OnlineStoreTheme/42"
    assert gid(42) == "gid://shopify/OnlineStoreTheme/42"
    assert gid("gid://shopify/OnlineStoreTheme/42") == "gid://shopify/OnlineStoreTheme/42"
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_empreintes_theme.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'empreintes_theme'`

- [ ] **Step 3 : écrire le module**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Empreintes checksumMd5 de tous les fichiers d'un theme, paginees (theme.files
plafonne a 250 par page : sans pagination un audit rate la fin du theme).
Usage :
    python3 empreintes_theme.py <id theme> [sortie.json]     # releve, JSON sur stdout ou fichier
    python3 empreintes_theme.py --diff <id A> <id B>          # fichiers qui different
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

GID = "gid://shopify/OnlineStoreTheme/{}"
PAGE = """query($id: ID!, $after: String) {
  theme(id: $id) { id name role files(first: 250, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { filename size checksumMd5 } } } }"""


def gid(brut):
    brut = str(brut)
    return brut if brut.startswith("gid://") else GID.format(brut)


def empreintes(theme_id):
    """filename -> (checksumMd5, size), tous les fichiers, toutes les pages."""
    out, cursor = {}, None
    while True:
        r = gql(PAGE, {"id": gid(theme_id), "after": cursor})
        if "errors" in r:
            raise RuntimeError(r["errors"])
        t = r["data"]["theme"]
        if t is None:
            raise RuntimeError(f"theme {theme_id} introuvable")
        f = t["files"]
        for n in f["nodes"]:
            out[n["filename"]] = (n["checksumMd5"], n["size"])
        if not f["pageInfo"]["hasNextPage"]:
            break
        cursor = f["pageInfo"]["endCursor"]
    return out


def diff(a, b):
    """(modifies, seulement dans a, seulement dans b), chaque liste triee."""
    modifies = sorted(k for k in a if k in b and a[k][0] != b[k][0])
    return modifies, sorted(set(a) - set(b)), sorted(set(b) - set(a))


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--diff":
        a, b = empreintes(argv[1]), empreintes(argv[2])
        m, sa, sb = diff(a, b)
        print(f"{len(a)} fichiers dans {argv[1]}, {len(b)} dans {argv[2]}")
        print(f"modifies ({len(m)}) :", *m, sep="\n  ")
        print(f"seulement dans {argv[1]} ({len(sa)}) :", *sa, sep="\n  ")
        print(f"seulement dans {argv[2]} ({len(sb)}) :", *sb, sep="\n  ")
        return 0
    e = empreintes(argv[0])
    texte = json.dumps(e, ensure_ascii=False, indent=1, sort_keys=True)
    if len(argv) > 1:
        Path(argv[1]).parent.mkdir(parents=True, exist_ok=True)
        Path(argv[1]).write_text(texte, encoding="utf-8")
        print(f"{len(e)} fichiers, ecrits dans {argv[1]}")
    else:
        print(texte)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4 : lancer, constater le vert**

Run: `python3 -m pytest -q test_empreintes_theme.py`
Expected: `3 passed`

- [ ] **Step 5 : prévenir les sessions voisines, puis dupliquer**

Message aux sessions `ecom-brain-04` et `ecom-brain-81` (outil `SendMessage`), texte : « Je copie le thème en ligne 199887847807 à HH:MM pour un thème GMC minimal que Raji publiera lui même. Je ne pousse rien sur le live. Si tu pousses sur le live après HH:MM, signale-moi le fichier : je le rejoue sur le thème GMC. » Puis :

Run: `python3 apercu_theme.py "GMC minimal 2026-09-14"`
Expected: dernière ligne = id numérique du thème GMC, à noter comme `<GMC>`. Dans la même minute :

Run: `python3 empreintes_theme.py 199887847807 backup-gmc-2026-09-14/empreintes-live.json && python3 empreintes_theme.py --diff 199887847807 <GMC>`
Expected: `modifies (0)`, deux listes « seulement » vides. Sinon la copie n'est pas finie ou le live a bougé : attendre 30 s et rejouer le diff.

- [ ] **Step 6 : commit**

```bash
git add empreintes_theme.py test_empreintes_theme.py backup-gmc-2026-09-14/empreintes-live.json
git commit --only empreintes_theme.py test_empreintes_theme.py backup-gmc-2026-09-14/empreintes-live.json -m "feat(arbre-a-chat): empreintes d'un theme paginees, releve du live avant copie GMC"
```

---

### Task 1 : `gmc_minimal.py`, les 12 substitutions

**Files:**
- Create: `gmc_minimal.py`
- Create: `test_gmc_minimal.py`
- Create: `backup-gmc-2026-09-14/<fichier avec / remplacé par __>` (5 originaux, produits par le script)

**Interfaces:**
- Consumes: `shopify.gql`, `empreintes_theme.gid`.
- Produces: fonctions pures `fin_element(texte, debut, balise) -> int`, `retirer_elements(texte, ouverture, balise, attendu, contenant=None) -> str`, `retirer_if_autour_label(texte, ouverture_if, fermeture_if, attendu, ancre=None) -> str`, `remplacer(texte, avant, apres, attendu) -> str`, `transformer(filename, texte) -> str` (dispatch par fichier), constantes `FICHIERS` (liste des 5 noms) et `PLAFOND_LIGNES`. La tâche 3 réutilise `FICHIERS` pour le diff attendu.

- [ ] **Step 1 : écrire les tests des fonctions pures**

```python
# test_gmc_minimal.py
import pytest
from gmc_minimal import (fin_element, retirer_elements, retirer_if_autour_label,
                         remplacer, transformer, FICHIERS, PLAFOND_LIGNES)

FICHE = """avant
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'desk' -%}
      </div>
      <form method="post" action="/cart/add" class="ch-add-form">
        <input type="hidden" name="id" class="ch-var-input" value="1">
        {%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}
        <label data-ch-bloc="bump" style="x">
          <input type="checkbox" class="ch-bump" data-variant="2">
          <span><span>Ajouter l'herbe</span></span>
        </label>
        {%- endif -%}
        <button data-ch-bloc="achat" type="submit">Ajouter</button>
      </form>
    <div data-ch-bloc="formules">
      {%- render 'ch-formules', product: product, section: section, instance: 'mob' -%}
    </div>
    <form method="post" action="/cart/add" class="ch-add-form">
      <input type="hidden" name="id" class="ch-var-input" value="1">
      {%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}
      <label data-ch-bloc="bump" style="y">
        <input type="checkbox" class="ch-bump" data-variant="2">
      </label>
      {%- endif -%}
      <button data-ch-bloc="achat" type="submit">Ajouter</button>
    </form>
apres
"""

def test_fin_element_equilibre_les_div_imbriques():
    t = '<div a><div b>x</div><div c></div></div>fin'
    assert t[fin_element(t, 0, "div"):] == "fin"

def test_fin_element_refuse_un_element_jamais_ferme():
    with pytest.raises(ValueError):
        fin_element("<div><div></div>", 0, "div")

def test_retirer_elements_affirme_le_compte():
    with pytest.raises(ValueError, match="1 occurrence"):
        retirer_elements('<div data-x="1">a</div>', '<div data-x="1">', "div", 2)

def test_retirer_elements_contenant_ne_touche_que_la_cible():
    t = '<div class="l">un</div><div class="l">guide offert</div><div class="l">trois</div>'
    r = retirer_elements(t, '<div class="l">', "div", 1, contenant="guide")
    assert r == '<div class="l">un</div><div class="l">trois</div>'

def test_transformer_fiche_produit_retire_formules_et_bump():
    r = transformer("sections/ch-fiche-produit.liquid", FICHE)
    assert 'data-ch-bloc="formules"' not in r
    assert "render 'ch-formules'" not in r
    assert 'data-ch-bloc="bump"' not in r
    assert 'class="ch-bump"' not in r
    assert "herbe_v.available" not in r
    assert r.count('data-ch-bloc="achat"') == 2
    assert r.count('name="id"') == 2
    assert r.startswith("avant") and r.rstrip().endswith("apres")

def test_transformer_fiche_produit_refuse_un_compte_inattendu():
    with pytest.raises(ValueError):
        transformer("sections/ch-fiche-produit.liquid", FICHE.replace("instance: 'mob'", "instance: 'x'", 1)
                    .replace('<div data-ch-bloc="formules">\n      {%- render', '<div>\n      {%- render', 1))

MASSIF = """a
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'desk' -%}
      </div>

      <!-- Bump -->
      {% if herbe_v and herbe_v.available %}
      <label style="b">
        <input type="checkbox" class="ch-bump" data-variant="2">
        <span>x</span>
      </label>
      {% endif %}

      <div style="c">
        <form method="post" action="/cart/add" class="ch-add-form"><input type="hidden" name="id" value="1"></form>
      <div data-ch-bloc="formules">
        {%- render 'ch-formules', product: product, section: section, instance: 'mob' -%}
      </div>

      <!-- Bump -->
      {% if herbe_v and herbe_v.available %}
      <label style="d">
        <input type="checkbox" class="ch-bump" data-variant="2">
      </label>
      {% endif %}

      <!-- Achat -->
z
"""

def test_transformer_massif_retire_les_deux_bumps_avec_leur_ancre():
    r = transformer("sections/ch-fiche.liquid", MASSIF)
    assert "<!-- Bump -->" not in r
    assert "herbe_v.available" not in r
    assert 'class="ch-bump"' not in r
    assert 'data-ch-bloc="formules"' not in r
    assert "<!-- Achat -->" in r and 'class="ch-add-form"' in r

HEADER = """x
    <div style="position: relative; height: 96px; overflow: hidden; flex-shrink: 0;">
      <img src="s.jpg" alt="Arbre">
      <div style="position: absolute; inset: 0;"></div>
      <div style="position: relative; height: 100%;">
        <div style="font-size: 15px;">Chaque arbre = <a href="/pages/guide-7-premiers-jours">le guide des 7 premiers jours offert</a></div>
        <div style="display: flex;">
          <span style="font-size: 12px;">Lisible en ligne, envoyé avec chaque arbre</span>
        </div>
      </div>
    </div>
    <div style="padding: 14px 24px 12px 24px;">
      <span>Livraison offerte, elle est déjà comptée dans votre total</span>
    </div>
y
"""

def test_transformer_header_retire_le_bandeau_entier_et_garde_la_livraison():
    r = transformer("sections/ch-header.liquid", HEADER)
    assert "7 premiers jours offert" not in r
    assert "Lisible en ligne" not in r
    assert "Livraison offerte, elle est déjà comptée" in r

PANIER = """<div class="ch-pan-reass-l"><svg></svg><span><a href="/pages/retours">14 jours</a>, retour possible</span></div>
          <div class="ch-pan-reass-l">
            <svg></svg>
            <span><a href="/pages/guide-7-premiers-jours">Le guide des 7 premiers jours</a>, offert avec chaque arbre</span>
          </div>
          <div class="ch-pan-reass-l"><span>Paiement</span></div>
"""

def test_transformer_panier_retire_la_seule_ligne_du_guide():
    r = transformer("sections/ch-panier.liquid", PANIER)
    assert "offert avec chaque arbre" not in r
    assert r.count('class="ch-pan-reass-l"') == 2

GUIDE = "<div>GUIDE OFFERT, À LIRE EN LIGNE</div> ... <div>GUIDE OFFERT AVEC CHAQUE ARBRE</div>"

def test_transformer_guide7_reecrit_les_deux_kickers():
    r = transformer("sections/ch-guide7.liquid", GUIDE)
    assert r.count("GUIDE À LIRE EN LIGNE") == 2 and "OFFERT" not in r

def test_remplacer_affirme_le_compte():
    with pytest.raises(ValueError):
        remplacer("a b a", "a", "c", 1)
    assert remplacer("a b a", "a", "c", 2) == "c b c"

def test_les_cinq_fichiers_ont_un_plafond():
    assert set(FICHIERS) == set(PLAFOND_LIGNES)
    assert len(FICHIERS) == 5

def test_transformer_refuse_un_fichier_inconnu():
    with pytest.raises(KeyError):
        transformer("sections/ch-accueil.liquid", "x")
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_gmc_minimal.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'gmc_minimal'`

- [ ] **Step 3 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire d'un theme GMC minimal tout ce qui vend plus que le produit seul.
Douze substitutions sur cinq fichiers (spec 2026-09-14 § 2) :
  ch-fiche-produit.liquid : 2 blocs formules, 2 bumps herbe a chat
  ch-fiche.liquid (Massif) : 2 blocs formules, 2 bumps herbe a chat
  ch-header.liquid         : le bandeau image du tiroir « guide ... offert »
  ch-panier.liquid         : la ligne « guide ... offert avec chaque arbre »
  ch-guide7.liquid         : deux kickers « GUIDE OFFERT » -> « GUIDE À LIRE EN LIGNE »
Les fichiers sont LUS SUR LE THEME CIBLE (jamais la copie locale), chaque
substitution affirme son nombre d'occurrences, les bornes se trouvent par
equilibrage de balises (incident du 03/09 : une regex gourmande a emporte
428 lignes), et un plafond de lignes perdues par fichier refuse toute derive.
Le script refuse un theme MAIN et un theme dont le nom ne commence pas par
« GMC minimal ».
Usage :
    python3 gmc_minimal.py --theme <id>            # dry-run : comptes et lignes perdues
    python3 gmc_minimal.py --theme <id> --ecrire   # pousse, sauvegarde, relit
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from empreintes_theme import gid  # noqa: E402

RACINE = Path(__file__).parent
SAUVEGARDE = RACINE / "backup-gmc-2026-09-14"
PREFIXE_NOM = "GMC minimal"

FICHIERS = [
    "sections/ch-fiche-produit.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-header.liquid",
    "sections/ch-panier.liquid",
    "sections/ch-guide7.liquid",
]
# Lignes qu'un fichier a le droit de perdre, au plus. Au dela, on n'ecrit pas.
PLAFOND_LIGNES = {
    "sections/ch-fiche-produit.liquid": 60,
    "sections/ch-fiche.liquid": 60,
    "sections/ch-header.liquid": 15,
    "sections/ch-panier.liquid": 6,
    "sections/ch-guide7.liquid": 0,
}
# Ce qui ne doit plus exister dans le fichier apres transformation.
INTERDITS = {
    "sections/ch-fiche-produit.liquid": ['data-ch-bloc="formules"', "render 'ch-formules'",
                                         'data-ch-bloc="bump"', 'class="ch-bump"'],
    "sections/ch-fiche.liquid": ['data-ch-bloc="formules"', "render 'ch-formules'",
                                 "<!-- Bump -->", 'class="ch-bump"'],
    "sections/ch-header.liquid": ["7 premiers jours offert", "Lisible en ligne, envoyé avec chaque arbre"],
    "sections/ch-panier.liquid": ["offert avec chaque arbre"],
    "sections/ch-guide7.liquid": ["GUIDE OFFERT"],
}

OUVERTURE_FORMULES = '<div data-ch-bloc="formules">'
IF_BUMP_PRODUIT = "{%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}"
ENDIF_BUMP_PRODUIT = "{%- endif -%}"
ANCRE_BUMP_MASSIF = "<!-- Bump -->"
IF_BUMP_MASSIF = "{% if herbe_v and herbe_v.available %}"
ENDIF_BUMP_MASSIF = "{% endif %}"
OUVERTURE_BANDEAU = '<div style="position: relative; height: 96px; overflow: hidden; flex-shrink: 0;">'
OUVERTURE_REASS = '<div class="ch-pan-reass-l">'


def fin_element(texte, debut, balise):
    """Index juste apres la balise fermante qui equilibre l'element ouvert a `debut`."""
    ouvre = re.compile(r"<" + balise + r"\b")
    ferme = re.compile(r"</" + balise + r"\s*>")
    profondeur, pos = 0, debut
    while True:
        mo = ouvre.search(texte, pos)
        mf = ferme.search(texte, pos)
        if not mf:
            raise ValueError(f"<{balise}> ouvert a {debut} jamais ferme")
        if mo and mo.start() < mf.start():
            profondeur += 1
            pos = mo.end()
        else:
            profondeur -= 1
            pos = mf.end()
            if profondeur == 0:
                return pos


def _positions(texte, marqueur, attendu, contenant=None, balise=None):
    positions = [m.start() for m in re.finditer(re.escape(marqueur), texte)]
    if contenant is not None:
        positions = [p for p in positions
                     if contenant in texte[p:fin_element(texte, p, balise)]]
    if len(positions) != attendu:
        raise ValueError(f"{marqueur!r}"
                         + (f" contenant {contenant!r}" if contenant else "")
                         + f" : {len(positions)} occurrence(s), {attendu} attendue(s)")
    return positions


def retirer_elements(texte, ouverture, balise, attendu, contenant=None):
    """Retire chaque element `balise` dont la balise ouvrante est exactement `ouverture`
    (et dont le contenu porte `contenant`, si donne). Affirme le nombre."""
    for debut in reversed(_positions(texte, ouverture, attendu, contenant, balise)):
        texte = texte[:debut] + texte[fin_element(texte, debut, balise):]
    return texte


def retirer_if_autour_label(texte, ouverture_if, fermeture_if, attendu, ancre=None):
    """Retire `{% if %}<label>...</label>{% endif %}`, depuis l'ancre qui precede le if
    quand il y en a une. Entre le if et le label, et entre </label> et le endif :
    des blancs seulement, sinon on refuse (le bloc n'a pas la forme attendue)."""
    marqueur = ancre or ouverture_if
    for debut in reversed(_positions(texte, marqueur, attendu)):
        i_if = texte.index(ouverture_if, debut)
        if texte[debut + len(marqueur):i_if].strip():
            raise ValueError(f"{marqueur!r} n'est pas suivi directement du if")
        i_label = texte.index("<label", i_if)
        if texte[i_if + len(ouverture_if):i_label].strip():
            raise ValueError("du contenu entre le if et le <label>")
        fin_label = fin_element(texte, i_label, "label")
        i_endif = texte.index(fermeture_if, fin_label)
        if texte[fin_label:i_endif].strip():
            raise ValueError("du contenu entre </label> et le endif")
        texte = texte[:debut] + texte[i_endif + len(fermeture_if):]
    return texte


def remplacer(texte, avant, apres, attendu):
    n = texte.count(avant)
    if n != attendu:
        raise ValueError(f"{avant!r} : {n} occurrence(s), {attendu} attendue(s)")
    return texte.replace(avant, apres)


def _fiche_produit(t):
    t = retirer_elements(t, OUVERTURE_FORMULES, "div", 2)
    return retirer_if_autour_label(t, IF_BUMP_PRODUIT, ENDIF_BUMP_PRODUIT, 2)


def _massif(t):
    t = retirer_elements(t, OUVERTURE_FORMULES, "div", 2)
    return retirer_if_autour_label(t, IF_BUMP_MASSIF, ENDIF_BUMP_MASSIF, 2, ancre=ANCRE_BUMP_MASSIF)


def _header(t):
    return retirer_elements(t, OUVERTURE_BANDEAU, "div", 1, contenant="7 premiers jours offert")


def _panier(t):
    return retirer_elements(t, OUVERTURE_REASS, "div", 1, contenant="offert avec chaque arbre")


def _guide7(t):
    t = remplacer(t, "GUIDE OFFERT AVEC CHAQUE ARBRE", "GUIDE À LIRE EN LIGNE", 1)
    return remplacer(t, "GUIDE OFFERT, À LIRE EN LIGNE", "GUIDE À LIRE EN LIGNE", 1)


TRANSFORMATIONS = {
    "sections/ch-fiche-produit.liquid": _fiche_produit,
    "sections/ch-fiche.liquid": _massif,
    "sections/ch-header.liquid": _header,
    "sections/ch-panier.liquid": _panier,
    "sections/ch-guide7.liquid": _guide7,
}


def transformer(filename, texte):
    """Applique la transformation du fichier, puis verifie plafond de lignes et interdits."""
    apres = TRANSFORMATIONS[filename](texte)
    perdues = texte.count("\n") - apres.count("\n")
    if perdues > PLAFOND_LIGNES[filename]:
        raise ValueError(f"{filename} : {perdues} lignes perdues, plafond {PLAFOND_LIGNES[filename]}")
    restes = [m for m in INTERDITS[filename] if m in apres]
    if restes:
        raise ValueError(f"{filename} : encore present apres transformation : {restes}")
    return apres


# ---- acces au theme ----------------------------------------------------------

THEME = "query($id: ID!) { theme(id: $id) { id name role } }"
LIRE = """query($id: ID!, $f: [String!]) { theme(id: $id) { files(filenames: $f, first: 20) {
  nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
POUSSER = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename } userErrors { filename code message } } }"""


def theme_cible(brut):
    r = gql(THEME, {"id": gid(brut)})
    t = r.get("data", {}).get("theme")
    if not t:
        raise SystemExit(f"ARRET : theme {brut} introuvable ({r.get('errors')})")
    if t["role"] == "MAIN":
        raise SystemExit("ARRET : ce theme est EN LIGNE, ce script ne l'ecrit jamais")
    if not t["name"].startswith(PREFIXE_NOM):
        raise SystemExit(f"ARRET : nom {t['name']!r}, attendu un nom commencant par {PREFIXE_NOM!r}")
    print(f"theme cible : {t['name']}  {t['id']}  ({t['role']})")
    return t["id"]


def lire(theme_gid, noms):
    r = gql(LIRE, {"id": theme_gid, "f": noms})
    out = {n["filename"]: n["body"]["content"] for n in r["data"]["theme"]["files"]["nodes"]}
    absents = [n for n in noms if n not in out]
    if absents:
        raise SystemExit(f"ARRET : absents du theme cible : {absents}")
    return out


def main(argv):
    if "--theme" not in argv:
        print(__doc__)
        return 2
    brut = argv[argv.index("--theme") + 1]
    ecrire = "--ecrire" in argv
    tgid = theme_cible(brut)
    originaux = lire(tgid, FICHIERS)
    nouveaux = {}
    for f in FICHIERS:
        nouveaux[f] = transformer(f, originaux[f])
        print(f"  {f:36} {len(originaux[f]):>7} -> {len(nouveaux[f]):>7} octets, "
              f"{originaux[f].count(chr(10)) - nouveaux[f].count(chr(10))} lignes perdues")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0

    SAUVEGARDE.mkdir(exist_ok=True)
    for f in FICHIERS:
        (SAUVEGARDE / f.replace("/", "__")).write_text(originaux[f], encoding="utf-8")
    print(f"\noriginaux sauvegardes dans {SAUVEGARDE.name}/")

    files = [{"filename": f, "body": {"type": "TEXT", "value": nouveaux[f]}} for f in FICHIERS]
    r = gql(POUSSER, {"id": tgid, "files": files})
    d = r["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    confirmes = {x["filename"] for x in d["upsertedThemeFiles"]}
    manques = [f for f in FICHIERS if f not in confirmes]
    if manques:
        print("ARRET : accepte sans confirmation pour", manques)
        return 1

    relus = lire(tgid, FICHIERS)
    ecarts = [f for f in FICHIERS if relus[f] != nouveaux[f]]
    if ecarts:
        print("ARRET : relecture distante differente du contenu pousse :", ecarts)
        return 1
    print("relecture distante : 5/5 fichiers identiques au contenu pousse")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4 : lancer les tests, constater le vert**

Run: `python3 -m pytest -q test_gmc_minimal.py`
Expected: `13 passed`

- [ ] **Step 5 : dry-run sur le thème GMC**

Run: `python3 gmc_minimal.py --theme <GMC>`
Expected : 5 lignes de tailles, lignes perdues attendues autour de 30 (fiche produit), 34 (Massif), 8 (header), 4 (panier), 0 (guide7), puis `dry-run : rien pousse`. Une `ValueError` sur un compte = le live n'a pas la forme relevée le 14/09 à 19 h : lire le fichier sur le thème GMC et adapter la constante concernée, jamais le compte attendu.

- [ ] **Step 6 : écrire, relire**

Run: `python3 gmc_minimal.py --theme <GMC> --ecrire`
Expected: `relecture distante : 5/5 fichiers identiques au contenu pousse`, code 0. Puis :

Run: `python3 empreintes_theme.py --diff 199887847807 <GMC>`
Expected: `modifies (5)` = exactement les cinq fichiers de `FICHIERS`, listes « seulement » vides.

- [ ] **Step 7 : commit**

```bash
git add gmc_minimal.py test_gmc_minimal.py backup-gmc-2026-09-14/
git commit --only gmc_minimal.py test_gmc_minimal.py backup-gmc-2026-09-14/ -m "feat(arbre-a-chat): theme GMC minimal, 12 substitutions affirmees sur 5 fichiers"
```

---

### Task 2 : `remises_gmc.py`

**Files:**
- Create: `remises_gmc.py`
- Create: `test_remises_gmc.py`

**Interfaces:**
- Produces: `TITRES` (les 4 titres), `etat() -> dict[str, tuple[str, str]]` (titre vers (gid, status)), `basculer(action) -> int` avec `action` dans `{"desactiver", "reactiver"}`, `verifier_titres(vus) -> None` (lève si l'ensemble diffère). CLI : `--etat`, `--desactiver`, `--reactiver`. Consommé par la tâche 6 (veilleur) et la tâche 7.

- [ ] **Step 1 : test de la garde sur les titres**

```python
# test_remises_gmc.py
import pytest
from remises_gmc import verifier_titres, TITRES, statut_attendu

def test_les_quatre_titres_exacts_passent():
    verifier_titres(set(TITRES))

def test_un_titre_en_trop_arrete():
    with pytest.raises(ValueError, match="CH-REMISE-X"):
        verifier_titres(set(TITRES) | {"CH-REMISE-X"})

def test_un_titre_manquant_arrete():
    with pytest.raises(ValueError, match="CH-REMISE-PIECES"):
        verifier_titres(set(TITRES) - {"CH-REMISE-PIECES"})

def test_statut_attendu_par_action():
    assert statut_attendu("desactiver") == "INACTIVE"
    assert statut_attendu("reactiver") == "ACTIVE"
    with pytest.raises(KeyError):
        statut_attendu("supprimer")
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_remises_gmc.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'remises_gmc'`

- [ ] **Step 3 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Coupe ou remet les quatre remises automatiques CH-REMISE-* (une par famille).
Pendant la revue Merchant Center, le theme GMC minimal n'annonce plus aucune
formule : la remise tomberait au panier sans avoir ete annoncee, et la page
Notre histoire promet des promotions avec une fin. On les desactive A LA
BASCULE du theme, pas avant (avant, le theme en ligne afficherait des
economies qui ne tombent plus). Reversible : --reactiver.
Usage :
    python3 remises_gmc.py --etat
    python3 remises_gmc.py --desactiver
    python3 remises_gmc.py --reactiver
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

TITRES = ["CH-REMISE-ARBRES", "CH-REMISE-GRIFFOIRS", "CH-REMISE-MURAUX", "CH-REMISE-PIECES"]
STATUTS = {"desactiver": "INACTIVE", "reactiver": "ACTIVE"}
MUTATIONS = {"desactiver": "discountAutomaticDeactivate", "reactiver": "discountAutomaticActivate"}

LIRE = """{ automaticDiscountNodes(first: 50) { nodes { id automaticDiscount {
  ... on DiscountAutomaticBxgy { title status }
  ... on DiscountAutomaticBasic { title status }
  ... on DiscountAutomaticFreeShipping { title status } } } } }"""


def statut_attendu(action):
    return STATUTS[action]


def verifier_titres(vus):
    """Les CH-REMISE-* vues doivent etre exactement les quatre : un titre en trop
    est une regle inconnue qu'on ne touche pas sans la comprendre, un titre
    manquant est une regle supprimee ou renommee."""
    vus = {t for t in vus if t.startswith("CH-REMISE-")}
    ecart = vus ^ set(TITRES)
    if ecart:
        raise ValueError(f"titres CH-REMISE-* inattendus ou manquants : {sorted(ecart)}")


def etat():
    r = gql(LIRE)
    out = {}
    for n in r["data"]["automaticDiscountNodes"]["nodes"]:
        d = n["automaticDiscount"] or {}
        if d.get("title", "").startswith("CH-REMISE-"):
            out[d["title"]] = (n["id"], d["status"])
    verifier_titres(out)
    return out


def basculer(action):
    mutation = MUTATIONS[action]
    q = "mutation($id: ID!) { %s(id: $id) { automaticDiscountNode { id } userErrors { field message } } }" % mutation
    avant = etat()
    print("avant :", {t: s for t, (_, s) in sorted(avant.items())})
    for titre in TITRES:
        gid_, _ = avant[titre]
        r = gql(q, {"id": gid_})
        d = r.get("data", {}).get(mutation) or {}
        if r.get("errors") or d.get("userErrors"):
            print(f"ERREUR sur {titre} :", r.get("errors") or d["userErrors"])
            return 1
    apres = etat()
    print("apres :", {t: s for t, (_, s) in sorted(apres.items())})
    mauvais = [t for t, (_, s) in apres.items() if s != statut_attendu(action)]
    if mauvais:
        print(f"ARRET : statut different de {statut_attendu(action)} pour {mauvais}")
        return 1
    print(f"4/4 remises en {statut_attendu(action)}")
    return 0


def main(argv):
    if "--etat" in argv:
        for t, (g, s) in sorted(etat().items()):
            print(f"  {t:22} {s:9} {g}")
        return 0
    for action in STATUTS:
        if f"--{action}" in argv:
            return basculer(action)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4 : tests verts, puis lecture réelle**

Run: `python3 -m pytest -q test_remises_gmc.py`
Expected: `4 passed`

Run: `python3 remises_gmc.py --etat`
Expected: 4 lignes, toutes `ACTIVE`, ids `2635089478015`, `2635089609087`, `2635089641855`, `2635089674623`. Aucune mutation lancée ici : la désactivation appartient au veilleur (tâche 6).

- [ ] **Step 5 : commit**

```bash
git add remises_gmc.py test_remises_gmc.py
git commit --only remises_gmc.py test_remises_gmc.py -m "feat(arbre-a-chat): couper ou remettre les quatre remises CH-REMISE-* d'un geste"
```

---

### Task 3 : `verif_gmc_theme.py`, le harnais

**Files:**
- Create: `verif_gmc_theme.py`
- Create: `test_verif_gmc_theme.py`

**Interfaces:**
- Consumes: de `verif_gmc_prix.py` : `HANDLES`, `BASE`, `ouvreur()`, `charger(ouvre, url)`, `theme_rendu(html)`, `prix_catalogue()`, `prix_jsonld(html)`, `prix_cta(html)`, `barres_non_cachees(html)`. De `shopify.py` : `gql`.
- Produces: fonctions pures `offerts_hors_livraison(html) -> list[str]` (contextes de 40 caractères autour de chaque « offert » qui n'est pas « offerte »), `defauts_fiche(html) -> list[str]`, `defauts_page(html) -> list[str]`. CLI : `--theme <id>` (aperçu, cookie posé) ou `--live` (thème MAIN lu par l'API, aucun cookie). Sortie `ok` / `ECHEC` par contrôle, code 1 si un seul échoue.

- [ ] **Step 1 : tests des fonctions pures**

```python
# test_verif_gmc_theme.py
from verif_gmc_theme import offerts_hors_livraison, defauts_fiche, defauts_page

def test_offerte_et_OFFERTE_sont_tolerees():
    assert offerts_hors_livraison("LIVRAISON OFFERTE ... Livraison offerte, ... ch-pan-offerte") == []

def test_offert_offerts_et_OFFERT_sont_releves():
    hits = offerts_hors_livraison("guide offert ; deux offerts ; GUIDE OFFERT AVEC")
    assert len(hits) == 3

def test_defauts_fiche_vide_sur_une_fiche_propre():
    html = ('<form class="ch-add-form"><input name="id" value="1">'
            '<s class="ch-cta-barre" hidden></s><span class="ch-cta-prix">249,00</span></form>'
            ' Livraison offerte <style>.ch-bump{border:0}</style>')
    assert defauts_fiche(html) == []

def test_defauts_fiche_releve_chaque_marqueur():
    html = ('<input name="ch-formule"><div data-ch-bloc="formules"></div><label data-ch-bloc="bump">'
            '<input class="ch-bump"></label><s class="ch-cta-barre">1</s> économie guide offert')
    d = defauts_fiche(html)
    assert any("ch-formule" in x for x in d)
    assert any('data-ch-bloc="formules"' in x for x in d)
    assert any('data-ch-bloc="bump"' in x for x in d)
    assert any('class="ch-bump"' in x for x in d)
    assert any("barre" in x for x in d)
    assert any("économi" in x for x in d)
    assert any("offert" in x for x in d)
    assert any("ch-add-form" in x for x in d) and any('name="id"' in x for x in d)

def test_defauts_page_ne_voit_que_les_promesses():
    assert defauts_page("Livraison offerte en France") == []
    assert defauts_page("le guide des 7 premiers jours offert") != []
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_verif_gmc_theme.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'verif_gmc_theme'`

- [ ] **Step 3 : écrire le harnais**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controles du theme GMC minimal (spec 2026-09-14 § 6), sur les 20 fiches publiques
puis sur la racine, le panier et la page du guide.
Aperçu : le porte-cookies pose le cookie sur la racine avec ?preview_theme_id=,
puis chaque page est lue avec le meme porte-cookies et doit declarer cet id dans
Shopify.theme (sinon on lit le theme en ligne sans le savoir).
Live : aucun cookie, l'id attendu est celui du theme MAIN lu par l'Admin API.
Usage :
    python3 verif_gmc_theme.py --theme <id>
    python3 verif_gmc_theme.py --live
"""
import re
import sys
import time
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from verif_gmc_prix import (HANDLES, BASE, ouvreur, charger, theme_rendu,  # noqa: E402
                            prix_catalogue, prix_jsonld, prix_cta, barres_non_cachees)

MARQUEURS_FICHE = ['name="ch-formule"', 'data-ch-bloc="formules"', 'data-ch-bloc="bump"',
                   'class="ch-bump"', "économi"]
REQUIS_FICHE = ['class="ch-add-form"', 'name="id"']
PAGES = [("/", "racine (tiroir panier servi dans le header)"),
         ("/cart", "page panier"),
         ("/pages/guide-7-premiers-jours", "page du guide")]
ECHECS = []


def offerts_hors_livraison(html):
    """Chaque « offert » qui n'est pas suivi d'un e : « offert », « offerts », « OFFERT »
    sont des promesses ; « offerte » / « OFFERTE » est la livraison, vraie."""
    return [html[max(0, m.start() - 20):m.end() + 20].replace("\n", " ")
            for m in re.finditer(r"(?i)offert(?!e)", html)]


def defauts_fiche(html):
    d = [f"marqueur present : {m}" for m in MARQUEURS_FICHE if m in html]
    d += [f"requis absent : {m}" for m in REQUIS_FICHE if m not in html]
    d += [f"barre non cache : {t}" for t in barres_non_cachees(html)]
    d += [f"offert : {c}" for c in offerts_hors_livraison(html)]
    return d


def defauts_page(html):
    return [f"offert : {c}" for c in offerts_hors_livraison(html)]


def exiger(cond, msg):
    print(("  ok    " if cond else "  ECHEC ") + msg)
    if not cond:
        ECHECS.append(msg)
    return cond


def theme_main():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    return n["id"].rsplit("/", 1)[-1], n["name"]


def main(argv):
    if "--theme" in argv:
        theme_id, mode = argv[argv.index("--theme") + 1], "apercu"
    elif "--live" in argv:
        theme_id, nom = theme_main()
        mode = "live"
        print(f"theme EN LIGNE : {nom} ({theme_id})")
    else:
        print(__doc__)
        return 2

    ouvre = ouvreur()
    racine_url = f"{BASE}/?preview_theme_id={theme_id}" if mode == "apercu" else f"{BASE}/"
    racine = charger(ouvre, racine_url)
    print(f"controle 8, racine : theme rendu {theme_rendu(racine)}")
    if not exiger(theme_rendu(racine) == theme_id, f"la racine rend le theme {theme_id}"):
        print("ARRET : sans le bon theme, aucun autre controle n'a de sens")
        return 1

    flux = prix_catalogue()
    exiger(set(flux) == set(HANDLES),
           f"le flux et paliers.py portent les memes {len(HANDLES)} handles (ecart {set(flux) ^ set(HANDLES)})")

    for handle in HANDLES:
        time.sleep(1.2)
        print(f"\n{handle}")
        try:
            html = charger(ouvre, f"{BASE}/products/{handle}")
        except urllib.error.HTTPError as e:
            exiger(False, f"page injoignable : HTTP {e.code}")
            continue
        exiger(theme_rendu(html) == theme_id, "theme rendu conforme")
        defauts = defauts_fiche(html)
        for d in defauts:
            exiger(False, d)
        if not defauts:
            exiger(True, "controles 1 a 4 et 7 : aucun marqueur, requis presents")
        if handle not in flux:
            exiger(False, "absent du flux /products.json")
            continue
        try:
            jl, ctas = prix_jsonld(html), prix_cta(html)
        except AssertionError as e:
            exiger(False, f"lecture des prix : {e}")
            continue
        exiger(jl == flux[handle], f"controle 5, JSON-LD {jl} = flux {flux[handle]}")
        exiger(all(c == flux[handle] for c in ctas), f"controle 6, bouton {ctas} = flux {flux[handle]}")

    for chemin, libelle in PAGES:
        time.sleep(1.2)
        print(f"\n{libelle}")
        try:
            html = charger(ouvre, f"{BASE}{chemin}")
        except urllib.error.HTTPError as e:
            exiger(False, f"page injoignable : HTTP {e.code}")
            continue
        exiger(theme_rendu(html) == theme_id, "theme rendu conforme")
        defauts = defauts_page(html)
        if chemin == "/cart":
            defauts += ["guide dans le panier"] if "guide des 7 premiers jours" in html.lower() else []
        if chemin == "/":
            defauts += ["bandeau du tiroir"] if "7 premiers jours offert" in html else []
        if chemin.endswith("guide-7-premiers-jours"):
            defauts += ["OFFERT en majuscules"] if "OFFERT" in html else []
        for d in defauts:
            exiger(False, d)
        if not defauts:
            exiger(True, "aucune promesse d'offert")

    print(f"\n{len(ECHECS)} echec(s)")
    for e in ECHECS:
        print("  -", e)
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4 : tests verts**

Run: `python3 -m pytest -q test_verif_gmc_theme.py`
Expected: `5 passed`

- [ ] **Step 5 : preuve que le harnais mord : le lancer sur le thème EN LIGNE via son id d'aperçu**

Run: `python3 verif_gmc_theme.py --theme 199887847807`
Expected: le cookie d'aperçu sur le thème MAIN est accepté par Shopify ; des `ECHEC` sur `ch-formule`, `data-ch-bloc="formules"`, `class="ch-bump"`, « offert » sur chaque fiche, sur la racine et le panier. Code 1. Si Shopify refuse le `preview_theme_id` du MAIN (racine rend un autre id), noter le fait et considérer la preuve faite par les tests unitaires du step 4.

- [ ] **Step 6 : le harnais sur le thème GMC**

Run: `python3 verif_gmc_theme.py --theme <GMC>`
Expected: `0 echec(s)`, code 0. Tout `offert :` restant affiche son contexte : s'il vient d'un métachamp produit (description, bandes), le noter dans le rapport et le traiter par `productUpdate` sur ce produit après accord de Raji, jamais en assouplissant le contrôle.

- [ ] **Step 7 : commit**

```bash
git add verif_gmc_theme.py test_verif_gmc_theme.py
git commit --only verif_gmc_theme.py test_verif_gmc_theme.py -m "test(arbre-a-chat): harnais du theme GMC minimal, 11 controles sur apercu ou live"
```

---

### Task 4 : ajout au panier réel sur le thème GMC

**Files:**
- Aucun fichier créé. Utilise `verif_ajout_panier.py <url> <desktop|mobile> 0 0 <GMC>` (existant).

**Interfaces:**
- Consumes: `verif_ajout_panier.py`, Chrome headless local, `preview_theme_id`.

- [ ] **Step 1 : quatre runs, un Chrome neuf chacun (le script le fait)**

```bash
python3 verif_ajout_panier.py https://chateliers.com/products/arbre-a-chat-170-cm-multi-niveaux desktop 0 0 <GMC>
python3 verif_ajout_panier.py https://chateliers.com/products/arbre-a-chat-170-cm-multi-niveaux mobile 0 0 <GMC>
python3 verif_ajout_panier.py https://chateliers.com/products/le-massif desktop 0 0 <GMC>
python3 verif_ajout_panier.py https://chateliers.com/products/le-massif mobile 0 0 <GMC>
```
Expected pour chacun : ligne `### <tag>  theme=<GMC>`, puis `VERDICT : OK` (1 article, quantité 1, tiroir ouvert, badge 1, aucune navigation). Un `KO` sur « pas de vol » seul, avec panier juste, se relance une fois (animation manquée par le throttle) ; un `KO` sur le nombre d'articles est un vrai défaut, à instruire avec `systematic-debugging` avant toute livraison.

- [ ] **Step 2 : noter les quatre verdicts dans le rapport de tâche (aucun commit)**

---

### Task 5 : garde fou des scripts de push

**Files:**
- Create: `garde_gmc.py`
- Create: `test_garde_gmc.py`
- Modify: `push_sections.py` (fonctions `theme_principal`, `theme_cible`, `main`)
- Modify: `pousser_sections.py` (fonction `main`, un drapeau `--forcer`)

**Interfaces:**
- Produces: `est_theme_gmc(nom) -> bool`, `fichiers_interdits(nom_theme, fichiers) -> list[str]` avec `fichiers` itérable de `(filename, contenu)`, `MARQUEURS` (tuple de 3 chaînes), `PREFIXE_GMC = "GMC minimal"`.

- [ ] **Step 1 : tests**

```python
# test_garde_gmc.py
from garde_gmc import est_theme_gmc, fichiers_interdits, MARQUEURS

def test_seul_un_theme_gmc_minimal_est_garde():
    assert est_theme_gmc("GMC minimal 2026-09-14")
    assert not est_theme_gmc("Chantiers fiche 2026-09-12")
    assert not est_theme_gmc(None)

def test_les_trois_marqueurs_bloquent_vers_un_theme_gmc():
    fichiers = [("sections/a.liquid", 'x data-ch-bloc="formules" y'),
                ("sections/b.liquid", 'x class="ch-bump" y'),
                ("sections/c.liquid", "x {%- render 'ch-formules', product: product -%} y"),
                ("sections/d.liquid", "propre")]
    assert fichiers_interdits("GMC minimal 2026-09-14", fichiers) == ["sections/a.liquid", "sections/b.liquid", "sections/c.liquid"]

def test_rien_ne_bloque_vers_un_autre_theme():
    fichiers = [("sections/a.liquid", 'data-ch-bloc="formules"')]
    assert fichiers_interdits("Chantiers fiche 2026-09-12", fichiers) == []

def test_trois_marqueurs_exactement():
    assert len(MARQUEURS) == 3
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_garde_gmc.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'garde_gmc'`

- [ ] **Step 3 : écrire le module**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garde fou : les sections locales de build-theme/ restent la version complete
(bloc formules, bump). Une fois le theme « GMC minimal » en ligne, un push par
defaut (theme MAIN) les y reinjecterait sans aucune erreur. Les deux scripts
de push refusent donc, vers un theme dont le nom commence par ce prefixe, tout
fichier portant un des trois marqueurs, sauf --forcer."""

PREFIXE_GMC = "GMC minimal"
MARQUEURS = ('data-ch-bloc="formules"', 'class="ch-bump"', "render 'ch-formules'")


def est_theme_gmc(nom):
    return bool(nom) and nom.startswith(PREFIXE_GMC)


def fichiers_interdits(nom_theme, fichiers):
    """fichiers : iterable de (filename, contenu). Les filenames a refuser."""
    if not est_theme_gmc(nom_theme):
        return []
    return [f for f, contenu in fichiers if any(m in contenu for m in MARQUEURS)]
```

- [ ] **Step 4 : tests verts**

Run: `python3 -m pytest -q test_garde_gmc.py`
Expected: `4 passed`

- [ ] **Step 5 : brancher `push_sections.py`**

Dans `push_sections.py` : `theme_principal()` et `theme_cible()` rendent désormais `(id, name)` ; `main()` appelle la garde avant la mutation.

```python
# en tete, apres `from shopify import gql`
from garde_gmc import fichiers_interdits  # noqa: E402

def theme_principal():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    print(f"theme : {n['name']}  {n['id']}")
    return n["id"], n["name"]


def theme_cible():
    """Le theme vise par --theme=<gid ou id>, sinon le theme MAIN. Rend (id, nom)."""
    for a in sys.argv[1:]:
        if a.startswith("--theme="):
            v = a.split("=", 1)[1]
            gid = v if v.startswith("gid://") else f"gid://shopify/OnlineStoreTheme/{v}"
            r = gql("query($id:ID!){ theme(id:$id){ id name role } }", {"id": gid})
            n = r["data"]["theme"]
            assert n["role"] != "MAIN", "refus : --theme vise le theme en ligne"
            print(f"theme : {n['name']}  {n['id']}  ({n['role']})")
            return n["id"], n["name"]
    return theme_principal()
```

et dans `main()`, remplacer la ligne `tid, echecs, pousses = theme_cible(), [], 0` par :

```python
    tid, nom = theme_cible()
    interdits = fichiers_interdits(nom, [(p["filename"], p["body"]["value"]) for p in payload])
    if interdits and "--forcer" not in sys.argv:
        print(f"ARRET : le theme {nom!r} est un theme GMC minimal, ces fichiers y remettraient "
              f"formules ou bump : {interdits}. Relire garde_gmc.py, ou --forcer en connaissance de cause.")
        return 1
    echecs, pousses = [], 0
```

- [ ] **Step 6 : brancher `pousser_sections.py`**

Après `from pathlib import Path` (ou l'import équivalent en tête) :

```python
sys.path.insert(0, str(Path(__file__).parent))
from garde_gmc import fichiers_interdits  # noqa: E402
```

Dans `main(argv)`, juste après `creer, argv = extraire_creer(argv)` :

```python
    forcer = "--forcer" in argv
    argv = [a for a in argv if a != "--forcer"]
```

Et juste avant `files = [{"filename": ch, ...` :

```python
    nom = gql("query($id:ID!){ theme(id:$id){ name } }", {"id": theme})["data"]["theme"]["name"]
    interdits = fichiers_interdits(nom, [(ch, (RACINE / ch).read_text(encoding="utf-8")) for ch in chemins])
    if interdits and not forcer:
        print(f"ARRET : le theme {nom!r} est un theme GMC minimal, ces fichiers y remettraient "
              f"formules ou bump : {interdits}. Relire garde_gmc.py, ou --forcer en connaissance de cause.")
        return 1
```

- [ ] **Step 7 : preuve sur le vrai thème, sans rien pousser**

Run: `python3 push_sections.py --theme=<GMC> --dry-run sections/ch-fiche-produit.liquid`
Expected: `mode simulation, rien pousse` (le dry-run sort avant la garde ; c'est voulu, la garde protège l'écriture).

Run: `python3 push_sections.py --theme=<GMC> sections/ch-fiche-produit.liquid`
Expected: `ARRET : le theme 'GMC minimal 2026-09-14' est un theme GMC minimal, ces fichiers y remettraient formules ou bump : ['sections/ch-fiche-produit.liquid']`, code 1, et `python3 empreintes_theme.py --diff 199887847807 <GMC>` rend toujours `modifies (5)`.

Run: `python3 pousser_sections.py --theme <GMC> sections/ch-fiche-produit.liquid`
Expected: même `ARRET`, code 1, diff inchangé.

- [ ] **Step 8 : commit**

```bash
git add garde_gmc.py test_garde_gmc.py push_sections.py pousser_sections.py
git commit --only garde_gmc.py test_garde_gmc.py push_sections.py pousser_sections.py -m "feat(arbre-a-chat): les scripts de push refusent formules et bump vers un theme GMC minimal"
```

---

### Task 6 : `veilleur_bascule.py`, diff d'avant livraison, livraison à Raji

**Files:**
- Create: `veilleur_bascule.py`
- Create: `test_veilleur_bascule.py`
- Create: `veilleur_bascule.log` (produit à l'exécution, non versionné : ajouter la ligne `veilleur_bascule.log` au `.gitignore` de `build-theme/` s'il existe, sinon le créer)

**Interfaces:**
- Consumes: `empreintes_theme.empreintes`, `empreintes_theme.diff`, `gmc_minimal.FICHIERS`, `remises_gmc.basculer("desactiver")`, `shopify.gql`.
- Produces: `ecarts_inattendus(modifies, seulement_a, seulement_b, attendus) -> list[str]`, `verdict(main_id, gmc, ancien) -> str` dans `{"attente", "bascule", "inattendu"}`. CLI : `veilleur_bascule.py <GMC> <ancien> [--intervalle 30] [--duree 43200]`. Codes : 0 bascule traitée sans écart, 2 bascule traitée avec écarts listés, 3 durée expirée, 4 MAIN inattendu, 1 remises non coupées.

- [ ] **Step 1 : tests**

```python
# test_veilleur_bascule.py
from veilleur_bascule import ecarts_inattendus, verdict

def test_verdict():
    assert verdict("2", "2", "1") == "bascule"
    assert verdict("1", "2", "1") == "attente"
    assert verdict("9", "2", "1") == "inattendu"

def test_ecarts_ignore_les_cinq_fichiers_attendus():
    attendus = ["sections/a.liquid", "sections/b.liquid"]
    assert ecarts_inattendus(["sections/a.liquid", "sections/b.liquid"], [], [], attendus) == []
    e = ecarts_inattendus(["sections/a.liquid", "sections/z.liquid"], ["x.json"], ["y.json"], attendus)
    assert e == ["modifie : sections/z.liquid", "seulement ancien : x.json", "seulement GMC : y.json"]
```

- [ ] **Step 2 : lancer, constater l'échec**

Run: `python3 -m pytest -q test_veilleur_bascule.py`
Expected: FAIL, `ModuleNotFoundError: No module named 'veilleur_bascule'`

- [ ] **Step 3 : écrire le veilleur**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Attend que Raji publie le theme GMC minimal, puis fait ce qui doit suivre la
bascule a la seconde : couper les quatre remises automatiques (avant, le theme
en ligne annoncait des economies ; apres, plus rien ne les annonce) et relever
les fichiers qui different entre l'ancien theme et le nouveau au dela des cinq
attendus (un push tiers arrive entre la copie et la bascule).
Usage :
    python3 veilleur_bascule.py <id GMC> <id ancien> [--intervalle 30] [--duree 43200]
Codes : 0 bascule traitee, 2 bascule traitee avec ecarts, 3 duree expiree,
        4 theme MAIN inattendu, 1 remises non coupees.
"""
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from empreintes_theme import empreintes, diff  # noqa: E402
from gmc_minimal import FICHIERS  # noqa: E402
from remises_gmc import basculer  # noqa: E402

JOURNAL = Path(__file__).parent / "veilleur_bascule.log"


def log(msg):
    ligne = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  {msg}"
    print(ligne, flush=True)
    with JOURNAL.open("a", encoding="utf-8") as f:
        f.write(ligne + "\n")


def verdict(main_id, gmc, ancien):
    if main_id == gmc:
        return "bascule"
    if main_id == ancien:
        return "attente"
    return "inattendu"


def ecarts_inattendus(modifies, seulement_a, seulement_b, attendus):
    return ([f"modifie : {m}" for m in modifies if m not in attendus]
            + [f"seulement ancien : {m}" for m in seulement_a]
            + [f"seulement GMC : {m}" for m in seulement_b])


def theme_main():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    return n["id"].rsplit("/", 1)[-1], n["name"]


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    gmc, ancien = argv[0], argv[1]
    intervalle = int(argv[argv.index("--intervalle") + 1]) if "--intervalle" in argv else 30
    duree = int(argv[argv.index("--duree") + 1]) if "--duree" in argv else 43200
    debut = time.time()
    log(f"veilleur lance : GMC {gmc}, ancien {ancien}, toutes les {intervalle} s, {duree} s au plus")
    while time.time() - debut < duree:
        try:
            main_id, nom = theme_main()
        except Exception as e:  # reseau ou jeton : on note et on reessaie
            log(f"lecture MAIN impossible : {e!r}")
            time.sleep(intervalle)
            continue
        v = verdict(main_id, gmc, ancien)
        if v == "inattendu":
            log(f"MAIN inattendu : {nom} ({main_id}). Arret, rien fait.")
            return 4
        if v == "bascule":
            log(f"BASCULE VUE : {nom} ({main_id}) est en ligne")
            code = basculer("desactiver")
            log(f"remises : {'4/4 INACTIVE' if code == 0 else 'ECHEC, code ' + str(code)}")
            if code != 0:
                return 1
            m, sa, sb = diff(empreintes(ancien), empreintes(gmc))
            ecarts = ecarts_inattendus(m, sa, sb, FICHIERS)
            log(f"diff ancien/GMC : {len(m)} modifies, attendus {len(FICHIERS)}")
            for e in ecarts:
                log(f"ECART : {e}")
            log("termine" if not ecarts else "termine avec ecarts a rejouer")
            return 0 if not ecarts else 2
        time.sleep(intervalle)
    log("duree expiree sans bascule, rien fait")
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4 : tests verts**

Run: `python3 -m pytest -q test_veilleur_bascule.py`
Expected: `2 passed`

- [ ] **Step 5 : diff d'avant livraison, relance du harnais, message aux sessions**

Run: `python3 empreintes_theme.py --diff 199887847807 <GMC>`
Expected: `modifies (5)`, les cinq de `FICHIERS`, listes « seulement » vides. Un sixième fichier = push tiers depuis la copie : lire le fichier sur le live et sur le GMC, rejouer la modification tierce sur le GMC par substitution ciblée (jamais copier le fichier live entier s'il fait partie des cinq), puis relancer `verif_gmc_theme.py --theme <GMC>`.

Puis lancer le veilleur en arrière plan (outil Bash, `run_in_background: true`) :

Run: `python3 veilleur_bascule.py <GMC> 199887847807`
Expected: première ligne `veilleur lance : ...` dans `veilleur_bascule.log`.

- [ ] **Step 6 : commit, puis livraison**

```bash
git add veilleur_bascule.py test_veilleur_bascule.py
git commit --only veilleur_bascule.py test_veilleur_bascule.py -m "feat(arbre-a-chat): veilleur de bascule, coupe les remises quand le theme GMC passe en ligne"
```

Message à Raji, en une ligne par élément : lien d'aperçu `https://chateliers.com/?preview_theme_id=<GMC>` ; lien admin `https://admin.shopify.com/store/vzfbgt-k0/themes/<GMC>` ; résultats du harnais (11 contrôles, 20 fiches) et des 4 ajouts au panier ; consigne « Boutique en ligne, Thèmes, GMC minimal 2026-09-14, Publier, dans la foulée » ; ce que le veilleur fera à la seconde de la publication ; retour arrière en deux gestes.

---

### Task 7 : après la bascule

Déclenchée par la fin du veilleur (notification de la commande en arrière plan) ou par un « publié » de Raji.

**Files:**
- Modify: `pousser_sections.py` (constante `THEME_LIVE`)
- Modify: `Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md` (nouveau § 7)
- Modify: `Niches/arbre-a-chat/_index.md` (`etape_suivante`, `updated`)
- Modify: `🗂️ DASHBOARD.md` (« Prochaine action », nouvelle ligne en tête)
- Modify: `📜 Journal sessions.md` (entrée datée)

- [ ] **Step 1 : lire le journal du veilleur**

Run: `tail -20 veilleur_bascule.log`
Expected: `BASCULE VUE`, `remises : 4/4 INACTIVE`, `diff ancien/GMC : 5 modifies`, `termine`. Si `termine avec ecarts a rejouer` : chaque `ECART : modifie : <fichier>` est un push tiers arrivé entre la copie et la bascule ; lire le fichier sur l'ancien thème et sur le GMC, reporter la modification tierce sur le GMC (désormais MAIN) par substitution ciblée avec compte affirmé, puis relancer les contrôles du step 3. Si le veilleur a rendu 3 (expiré) ou n'a pas tourné : `python3 remises_gmc.py --desactiver` à la main, puis `python3 empreintes_theme.py --diff 199887847807 <GMC>`.

- [ ] **Step 2 : remises**

Run: `python3 remises_gmc.py --etat`
Expected: 4 × `INACTIVE`.

- [ ] **Step 3 : harnais sur le live**

Run: `python3 verif_gmc_theme.py --live && python3 verif_gmc.py`
Expected: `theme EN LIGNE : GMC minimal 2026-09-14 (<GMC>)`, `0 echec(s)`, puis les 12 contrôles GMC existants au même état qu'avant la bascule (11 verts, le 12e non mesuré si throttle, comme le 14/09 à 19 h).

- [ ] **Step 4 : `THEME_LIVE` et sessions voisines**

Run: `grep -n 'THEME_LIVE = "199887847807"' pousser_sections.py`
Expected: 1 ligne. Puis remplacer par `THEME_LIVE = "<GMC>"` (une occurrence, affirmée par `grep -c`), et vérifier : `python3 pousser_sections.py` sans argument rend l'usage, code 1.

Message aux sessions `ecom-brain-04` et `ecom-brain-81` : « Le thème GMC minimal <GMC> est EN LIGNE depuis HH:MM, l'ancien 199887847807 est UNPUBLISHED et sert de retour arrière. `pousser_sections.py` vise <GMC>. Les sections locales de build-theme/ portent encore formules et bump : `push_sections.py` et `pousser_sections.py` refusent désormais ces fichiers vers ce thème (garde_gmc.py). »

- [ ] **Step 5 : vault**

`Registre des retraits GMC (2026-09-14)` : ajouter en fin de fichier un § 7 « Thème GMC minimal, 14/09 au soir » avec : la table des 12 substitutions (fichier, avant, après, nombre) reprise de la spec § 2 ; les 4 remises passées `INACTIVE` avec leurs ids ; « Pour remettre : `publier_theme.py --publier 199887847807` puis `remises_gmc.py --reactiver`, dans cet ordre, puis `THEME_LIVE` de `pousser_sections.py` sur `199887847807` » ; les sauvegardes `backup-gmc-2026-09-14/`.

`_index.md` : `updated: 2026-09-14`, `etape_suivante` préfixée par « THEME GMC MINIMAL EN LIGNE le 14/09 (id <GMC>, ancien 199887847807 en retour arriere) : formules, bump herbe a chat et guide offert retires, 4 remises CH-REMISE-* INACTIVE, 11 controles verts sur le live, ajout au panier verifie en headless. Sections locales encore completes : garde_gmc.py bloque leur push vers ce theme. RESTE A RAJI : soumettre le flux GMC, desactiver Klarna. | » suivi du texte existant.

`🗂️ DASHBOARD.md` : nouveau callout en tête de « Prochaine action », même contenu en une ligne, plus « Prochain geste de Raji : soumettre le flux dans Merchant Center ».

`📜 Journal sessions.md` : entrée `2026-09-14 (soir)` en 5 puces d'une ligne : thème créé, 12 substitutions, harnais, veilleur et remises, ce qui reste.

Contrôle : `grep -c $'\u2014' <chacun des 4 fichiers>` inchangé par rapport à avant l'édition (aucun tiret cadratin ajouté).

- [ ] **Step 6 : commits**

```bash
cd "Niches/arbre-a-chat/build-theme"
git add pousser_sections.py
git commit --only pousser_sections.py -m "fix(arbre-a-chat): pousser_sections.py vise le theme GMC minimal desormais en ligne"
cd "../../.."
git add "Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md" "Niches/arbre-a-chat/_index.md" "🗂️ DASHBOARD.md" "📜 Journal sessions.md"
git commit --only "Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md" "Niches/arbre-a-chat/_index.md" "🗂️ DASHBOARD.md" "📜 Journal sessions.md" -m "docs(arbre-a-chat): theme GMC minimal en ligne, registre des retraits et record card"
```

- [ ] **Step 7 : `superpowers:verification-before-completion` avant d'annoncer**

Relancer `python3 remises_gmc.py --etat`, `python3 verif_gmc_theme.py --live`, `git status --short` (rien d'indexé en attente), et lire la sortie avant d'écrire « c'est fait ».
