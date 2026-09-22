---
niche: arbre-a-chat
etape: 7, passe perf mobile
date: 2026-09-22
statut: ecrit, non execute
theme_en_ligne: 200190951807 (Avis 2026-09-17)
---

# Passe perf mobile : octets telecharges et jamais peints

> **Pour un executant :** les etapes se cochent dans l'ordre. Chaque tache finit par une verification qui produit une preuve chiffree, jamais une impression. Rien ne part sur le theme publie sans que le rendu ait ete controle sur le duplicata.

**But :** retirer du chargement mobile les octets d'images que le visiteur ne voit jamais, et supprimer le saut de mise en page du basculement mobile/desktop. Le score simule n'est pas la cible, le poids reel l'est.

**Approche :** cinq correctifs, tous dans des fichiers du theme EN LIGNE, appliques sur un duplicata, mesures avant et apres sur des pages servies, publies seulement apres GO de Raji.

**Spec :** ce plan est sa propre spec. Les chiffres qui le fondent ont ete mesures le 2026-09-21 et le 2026-09-22, et sont repris tache par tache.

## Contraintes globales

- **Ne jamais pousser un fichier de `build-theme/sections/` tel quel.** Ces fichiers locaux sont restes a leur etat d'avant le 14/09 et portent encore des phrases retirees depuis (« constate sur une commande reelle », « En stock, livraison », « bois veritable », « GUIDE OFFERT »). `garde_gmc.py` refuse ces pushes, et il a raison. **Toute modification part d'une lecture du fichier EN LIGNE par l'API Admin, patche en memoire, puis republie.**
- Jeton Admin : `bash _Scripts/shopify_token.sh` le renouvelle pour 24 h, puis `set -a && . ~/.shopify-ecombrain.env && set +a`.
- `theme.files` plafonne a 250 par page : paginer avec `after` et `endCursor`, sinon un audit rend « rien a signaler » en ratant la fin.
- `themeDuplicate` est asynchrone : attendre que la copie soit complete avant d'y pousser, sinon la copie ecrase les fichiers pousses en silence.
- Un push peut rester invisible jusqu'au second push du meme fichier. Controler le HTML servi, pas la relecture API, et repousser si l'ancien contenu persiste au-dela de 10 minutes.
- Ne comparer des temps qu'entre deux etats publies, ou entre deux apercus, jamais un apercu contre un publie.
- Zero tiret cadratin dans tout ce qui est ecrit, code comme texte.
- Substitutions **idempotentes** : relancer le script deux fois doit donner le meme fichier. Chaque patch verifie d'abord que sa cible n'est pas deja corrigee.

## Fichiers touches

| Fichier | Responsabilite | Tache |
|---|---|---|
| `build-theme/perf_mobile_octets.py` | lit le theme en ligne, applique les 5 patches, pousse vers un theme cible | 1 a 6 |
| `build-theme/test_perf_mobile_octets.py` | tests unitaires des 5 patches, sur des chaines, sans reseau | 1 a 6 |
| `build-theme/verif_poids_mobile.py` | harnais de controle sur pages servies, compte les octets images reellement transferes | 7 |
| `snippets/ch-mega-panneau.liquid` (en ligne) | le mega menu desktop | 2 |
| `sections/ch-header.liquid` (en ligne) | le tiroir mobile | 3 |
| 12 `sections/ch-*.liquid` (en ligne) | la regle de basculement mobile/desktop | 4 |
| `sections/ch-fiche-socle.liquid` (en ligne) | les bandes de fiche a image dediee | 5 |
| `sections/ch-guide7.liquid` (en ligne) | l'encart packshot du guide | 6 |

Les 28 balises en dur des corps d'articles sont **hors perimetre de ce plan** : elles vivent dans le contenu Shopify des articles, pas dans le theme, et deux guides sont programmes. Elles feront une passe separee.

---

### Tache 1 : le squelette du script et son garde-fou

**Fichiers :**
- Creer : `Niches/arbre-a-chat/build-theme/perf_mobile_octets.py`
- Test : `Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py`

**Interfaces produites :**
- `lire_theme(theme_id: str, noms: list[str]) -> dict[str, str]` : nom de fichier vers contenu, par l'API Admin, paginee.
- `pousser(theme_id: str, fichier: str, contenu: str) -> None` : `themeFilesUpsert`, refuse si `garde_gmc` proteste.
- `appliquer(nom: str, contenu: str) -> tuple[str, int]` : contenu patche, et nombre de substitutions faites.

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
# test_perf_mobile_octets.py
from perf_mobile_octets import appliquer

def test_appliquer_rend_le_contenu_inchange_si_aucun_patch_ne_vise_le_fichier():
    avant = '<div>rien a voir</div>'
    apres, n = appliquer('sections/ch-panier.liquid', avant)
    assert apres == avant
    assert n == 0
```

- [ ] **Etape 2 : lancer le test, verifier qu'il echoue**

Lancer : `cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : FAIL, `ModuleNotFoundError: No module named 'perf_mobile_octets'`

- [ ] **Etape 3 : ecrire le minimum**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Passe perf mobile : retire du chargement les octets jamais peints.

Lit les fichiers du theme EN LIGNE, applique des substitutions idempotentes,
republie. Ne lit jamais build-theme/sections/, qui est perime depuis le 14/09.
"""
PATCHES = {}

def appliquer(nom, contenu):
    n = 0
    for fn in PATCHES.get(nom, []):
        contenu, k = fn(contenu)
        n += k
    return contenu, n
```

- [ ] **Etape 4 : lancer le test, verifier qu'il passe**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS

- [ ] **Etape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "test(arbre-a-chat): squelette de la passe perf mobile, un patch nul et son test"
```

---

### Tache 2 : le mega menu desktop cesse de se telecharger sur mobile

**Mesure qui fonde la tache :** `.ch-mega` est en `display: none` a 412 px (`sections/ch-header.liquid` ligne 230, `.ch-mega { display: none !important; }` sous 768 px). Le snippet `ch-mega-panneau.liquid` est rendu trois fois (`ch-header.liquid` lignes 35, 41, 47) et porte `loading="eager"` sur son packshot ligne 28 et sur son image d'ambiance ligne 41. Mesure : **140 420 octets transferes et jamais peints, sur chaque page du site**. La troisieme image du meme snippet, ligne 87, porte deja `loading="lazy"` et transfere 0 octet : la preuve que le correctif tient.

**Fichiers :**
- Modifier : `snippets/ch-mega-panneau.liquid` en ligne, lignes 28 et 41
- Test : `test_perf_mobile_octets.py`

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
def test_le_mega_menu_passe_en_lazy_et_la_relance_ne_change_plus_rien():
    avant = (
        '<img src="{{ product.featured_image | image_url: width: 400 }}" alt="x" '
        'loading="eager" decoding="async" fetchpriority="low" width="400" height="180">\n'
        '<img src="{{ img_ambiance }}" alt="y" loading="eager" decoding="async" fetchpriority="low">\n'
        '<img src="{{ ch_reco.featured_image | image_url: width: 300 }}" alt="z" loading="lazy">'
    )
    apres, n = appliquer('snippets/ch-mega-panneau.liquid', avant)
    assert n == 2
    assert 'loading="eager"' not in apres
    assert apres.count('loading="lazy"') == 3
    encore, n2 = appliquer('snippets/ch-mega-panneau.liquid', apres)
    assert n2 == 0 and encore == apres
```

- [ ] **Etape 2 : lancer le test, verifier qu'il echoue**

Lancer : `python3 -m pytest test_perf_mobile_octets.py::test_le_mega_menu_passe_en_lazy_et_la_relance_ne_change_plus_rien -v`
Attendu : FAIL, `assert 0 == 2`

- [ ] **Etape 3 : ecrire le patch**

```python
def _mega_lazy(contenu):
    n = contenu.count('loading="eager"')
    return contenu.replace('loading="eager"', 'loading="lazy"'), n

PATCHES['snippets/ch-mega-panneau.liquid'] = [_mega_lazy]
```

- [ ] **Etape 4 : lancer le test, verifier qu'il passe**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS, 2 tests

- [ ] **Etape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "feat(arbre-a-chat): le mega menu desktop ne se telecharge plus sur mobile, 140 Ko par page"
```

---

### Tache 3 : le tiroir de menu mobile attend l'appui sur le burger

**Mesure qui fonde la tache :** `.ch-drawer` est rendu en `style="display: none;"` (`ch-header.liquid` ligne 99) et n'apparait qu'au clic sur le burger. Ses deux images, lignes 146 et 159, n'ont **aucun attribut `loading`**, donc eager : `chatelier-detail-menuiserie.png` a `width=716` (68 590 o) et `chatelier-massif-01-packshot.png` a `width=716` (23 260 o), soit **91 850 octets sur chaque page mobile**, avant tout appui.

**Fichiers :**
- Modifier : `sections/ch-header.liquid` en ligne, lignes 146 et 159
- Test : `test_perf_mobile_octets.py`

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
def test_les_deux_images_du_tiroir_recoivent_lazy_sans_toucher_aux_autres():
    avant = (
        '<img decoding="async" width="1122" height="1402" src="https://cdn.shopify.com/a.png?v=1&width=1122" '
        'srcset="https://cdn.shopify.com/a.png?v=1&width=358 358w" sizes="(max-width: 989px) 358px, 604px" alt="A">\n'
        '<img decoding="async" width="716" height="716" src="https://cdn.shopify.com/b.png?v=1&width=716" '
        'srcset="https://cdn.shopify.com/b.png?v=1&width=267 267w" sizes="(max-width: 989px) 358px, 267px" alt="B">\n'
        '<img src="https://cdn.shopify.com/c.jpg?v=1&width=600" alt="C" loading="lazy" decoding="async" width="600" height="400">'
    )
    apres, n = appliquer('sections/ch-header.liquid', avant)
    assert n == 2
    assert apres.count('loading="lazy"') == 3
    assert apres.startswith('<img loading="lazy" decoding="async" width="1122"')
    encore, n2 = appliquer('sections/ch-header.liquid', apres)
    assert n2 == 0 and encore == apres
```

- [ ] **Etape 2 : lancer le test, verifier qu'il echoue**

Lancer : `python3 -m pytest test_perf_mobile_octets.py::test_les_deux_images_du_tiroir_recoivent_lazy_sans_toucher_aux_autres -v`
Attendu : FAIL, `assert 0 == 2`

- [ ] **Etape 3 : ecrire le patch**

```python
import re

_SANS_LOADING = re.compile(r'<img (?![^>]*\bloading=)(?=[^>]*\bdecoding="async")')

def _tiroir_lazy(contenu):
    contenu, n = _SANS_LOADING.subn('<img loading="lazy" ', contenu)
    return contenu, n

PATCHES['sections/ch-header.liquid'] = [_tiroir_lazy]
```

- [ ] **Etape 4 : lancer le test, verifier qu'il passe**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS, 3 tests

- [ ] **Etape 5 : controler qu'aucune image utile du header ne passe en lazy**

Le logo et l'eventuelle image du haut de header ne doivent PAS devenir lazy. Lancer sur le fichier en ligne :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -c "
from perf_mobile_octets import lire_theme, appliquer
src = lire_theme('200190951807', ['sections/ch-header.liquid'])['sections/ch-header.liquid']
apres, n = appliquer('sections/ch-header.liquid', src)
print('substitutions:', n)
import re
for m in re.finditer(r'<img[^>]*loading=\"lazy\"[^>]*>', apres):
    print('  ', m.group(0)[:120])
"
```

Attendu : `substitutions: 2`, et les deux balises listees en plus des deja-lazy sont bien celles de `menuiserie` et de `01-packshot`. Si une autre balise apparait, resserrer le motif et refaire l'etape 1.

- [ ] **Etape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "feat(arbre-a-chat): le tiroir mobile n'est plus charge avant l'appui sur le burger, 92 Ko par page"
```

---

### Tache 4 : la regle de basculement mobile/desktop remonte avant le markup

**Mesure qui fonde la tache :** dans `sections/ch-accueil.liquid`, le markup ouvre a la ligne 2 (`<div class="ch-root">`), le premier `<div class="ch-mob">` est a l'octet 208 191 du HTML servi, et la regle `.ch-root .ch-mob { display: none; }` n'arrive qu'a l'octet **247 608**, dans un bloc `<style>` place lignes 391 a 397, a la fin du fichier. Sur une connexion lente le navigateur peint les deux branches, puis la regle arrive et en efface une. Un tir Lighthouse en bridage reel a sorti **CLS 1,053** contre 0,015 sur les deux autres tirs, avec le noeud `<div class="ch-mob">` cite pour 0,95 du total.

Le defaut est systemique : la meme paire de regles est en fin de bloc dans **12 fichiers de section** : `ch-404`, `ch-aide`, `ch-accueil`, `ch-collection-generique`, `ch-fiche-produit`, `ch-footer`, `ch-guide`, `ch-fiche`, `ch-guide7`, `ch-legal`, `ch-histoire`, et il faut verifier `ch-article` et `ch-blog` au passage.

**Correctif :** inserer les deux memes regles dans un `<style>` minuscule en **premiere ligne** du fichier. On ne deplace rien, on n'enleve rien : les regles plus bas repetent les memes declarations a la meme specificite, la cascade est inchangee et le rendu final identique. Seul l'ordre d'arrivee change.

**Fichiers :**
- Modifier : les 12 sections en ligne
- Test : `test_perf_mobile_octets.py`

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
BASCULE = (
    '<style>.ch-root .ch-mob{display:none}'
    '@media (max-width:767px){.ch-root .ch-desk{display:none}.ch-root .ch-mob{display:block}}</style>\n'
)

def test_la_bascule_est_posee_en_premiere_ligne_et_une_seule_fois():
    avant = (
        '<div class="ch-root">\n'
        '<div class="ch-mob">mobile</div>\n'
        '<div class="ch-desk">desktop</div>\n'
        '</div>\n'
        '<style>\n.ch-root .ch-mob { display: none; }\n'
        '@media (max-width: 767px) { .ch-root .ch-desk { display: none; } .ch-root .ch-mob { display: block; } }\n</style>\n'
    )
    apres, n = appliquer('sections/ch-accueil.liquid', avant)
    assert n == 1
    assert apres.startswith(BASCULE)
    assert apres.endswith(avant)          # rien n'a ete retire
    encore, n2 = appliquer('sections/ch-accueil.liquid', apres)
    assert n2 == 0 and encore == apres

def test_une_section_sans_bascule_nest_pas_touchee():
    avant = '<div class="ch-root">\n<p>pas de branche</p>\n</div>\n'
    apres, n = appliquer('sections/ch-panier.liquid', avant)
    assert n == 0 and apres == avant
```

- [ ] **Etape 2 : lancer les tests, verifier qu'ils echouent**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -k bascule -v`
Attendu : FAIL sur le premier, `assert 0 == 1`

- [ ] **Etape 3 : ecrire le patch**

```python
BASCULE = (
    '<style>.ch-root .ch-mob{display:none}'
    '@media (max-width:767px){.ch-root .ch-desk{display:none}.ch-root .ch-mob{display:block}}</style>\n'
)

def _bascule_en_tete(contenu):
    if contenu.startswith(BASCULE):
        return contenu, 0
    if '.ch-root .ch-mob' not in contenu:
        return contenu, 0
    return BASCULE + contenu, 1

for _s in ['ch-404', 'ch-aide', 'ch-accueil', 'ch-collection-generique', 'ch-fiche-produit',
           'ch-footer', 'ch-guide', 'ch-fiche', 'ch-guide7', 'ch-legal', 'ch-histoire',
           'ch-article', 'ch-blog']:
    PATCHES.setdefault('sections/%s.liquid' % _s, []).append(_bascule_en_tete)
```

Note : `ch-guide7` et `ch-fiche` recoivent aussi un patch a la tache 5 ou 6. L'ordre dans la liste `PATCHES[nom]` est celui d'application, et les patches sont independants.

- [ ] **Etape 4 : lancer les tests, verifier qu'ils passent**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS, 5 tests

- [ ] **Etape 5 : verifier que le rendu ne change pas a l'oeil**

Comparer les deux branches sur le duplicata a 412 px et a 1280 px, une seule navigation par viewport (le storefront limite les rechargements headless) :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 ../../../_Scripts/cdp_headless.py --url "<url du duplicata>" --largeur 412 --mesure "document.querySelectorAll('.ch-mob').length, getComputedStyle(document.querySelector('.ch-desk')).display"
```

Attendu a 412 px : `.ch-desk` en `none`. A 1280 px : `.ch-mob` en `none`. Aucun autre changement visuel.

- [ ] **Etape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "fix(arbre-a-chat): la bascule mobile/desktop arrive avant son markup, le CLS de 1,05 tombe"
```

---

### Tache 5 : les bandes de fiche a image dediee reprennent un parametre de largeur

**Mesure qui fonde la tache :** `sections/ch-fiche-socle.liquid` lignes 46 a 55. Quand une bande porte un `b.src` dedie, la section assigne `im_large` et `im_carre` a la **valeur brute du metachamp**, alors que la branche `else` applique `image_url: width: 2400` et `width: 1200`. Le rendu sort donc lignes 77, 91 et 96 avec une URL nue, et le CDN livre la resolution source. Mesure sur les 61 URL concernees du site : **11,03 Mo livres aujourd'hui contre 5,39 Mo a width=800, soit 5,65 Mo de trop, 51 %**. Par page : 388 Ko sur `griffoir-mural-sisal-forme-feuille`, 334 Ko sur `herbe-a-chat-sechee`, 313 Ko sur `griffoir-vertical-42-cm-base-stable`.

**Correctif :** poser un `srcset` et un `sizes` sur les deux variables, plutot qu'une largeur unique, pour que le mobile prenne 800 et le desktop 1600. Les `b.src` portent deja un `?v=`, donc le parametre s'ajoute avec `&`.

**Fichiers :**
- Modifier : `sections/ch-fiche-socle.liquid` en ligne
- Test : `test_perf_mobile_octets.py`

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
def test_une_bande_a_image_dediee_recoit_srcset_et_sizes():
    avant = (
        "  {%- if b.src != blank -%}\n"
        "    {%- assign im_large = b.src -%}\n"
        "    {%- assign im_carre = b.src -%}\n"
        "    {%- assign im_alt = b.alt -%}\n"
    )
    apres, n = appliquer('sections/ch-fiche-socle.liquid', avant)
    assert n == 2
    assert "assign im_large = b.src | append: '&width=1600'" in apres
    assert "assign im_carre = b.src | append: '&width=1200'" in apres
    assert "assign im_large_set = b.src" in apres
    encore, n2 = appliquer('sections/ch-fiche-socle.liquid', apres)
    assert n2 == 0 and encore == apres
```

- [ ] **Etape 2 : lancer le test, verifier qu'il echoue**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -k bande_a_image -v`
Attendu : FAIL, `assert 0 == 2`

- [ ] **Etape 3 : ecrire le patch**

```python
_LARGE_NU = "{%- assign im_large = b.src -%}"
_CARRE_NU = "{%- assign im_carre = b.src -%}"

_LARGE_PATCHE = (
    "{%- assign im_large = b.src | append: '&width=1600' -%}\n"
    "    {%- capture im_large_set -%}{{ b.src }}&width=800 800w, "
    "{{ b.src }}&width=1200 1200w, {{ b.src }}&width=1600 1600w{%- endcapture -%}"
)
_CARRE_PATCHE = (
    "{%- assign im_carre = b.src | append: '&width=1200' -%}\n"
    "    {%- capture im_carre_set -%}{{ b.src }}&width=600 600w, "
    "{{ b.src }}&width=800 800w, {{ b.src }}&width=1200 1200w{%- endcapture -%}"
)

def _socle_largeurs(contenu):
    n = 0
    if _LARGE_NU in contenu:
        contenu = contenu.replace(_LARGE_NU, _LARGE_PATCHE, 1); n += 1
    if _CARRE_NU in contenu:
        contenu = contenu.replace(_CARRE_NU, _CARRE_PATCHE, 1); n += 1
    return contenu, n

PATCHES.setdefault('sections/ch-fiche-socle.liquid', []).append(_socle_largeurs)
```

- [ ] **Etape 4 : poser le srcset sur les trois balises de rendu**

Dans le meme fichier, les trois `<img>` des lignes 77, 91 et 96 doivent consommer les variables. Ajouter un second patch qui remplace chaque `src="{{ im_large }}"` par `src="{{ im_large }}" srcset="{{ im_large_set }}" sizes="(max-width: 767px) 100vw, 1280px"`, et de meme pour `im_carre` avec `sizes="(max-width: 767px) 100vw, 640px"`. Ecrire d'abord le test qui compte 1 substitution pour `im_large` et 2 pour `im_carre`, le faire echouer, puis implementer.

- [ ] **Etape 5 : lancer tous les tests**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS

- [ ] **Etape 6 : verifier sur une page servie du duplicata**

```bash
curl -sS -A "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0) AppleWebKit/605.1.15 Mobile Safari/604.1" "<url duplicata>/products/griffoir-mural-sisal-forme-feuille" | grep -o 'ch-[a-z0-9-]*\.webp[^"]*' | grep -c 'width='
```

Attendu : toutes les occurrences portent `width=`, donc le compte egale le nombre total d'occurrences trouvees sans le filtre.

- [ ] **Etape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "feat(arbre-a-chat): les bandes a image dediee reprennent un srcset, 5,65 Mo de pleine resolution en moins"
```

---

### Tache 6 : l'encart packshot du guide cesse d'etre servi en pleine resolution

**Mesure qui fonde la tache :** `sections/ch-guide7.liquid` lignes 100 et 207 posent le meme `chatelier-massif-01-packshot.png` en URL nue, **sans `loading="lazy"` et sans attributs `width` et `height`**, affiche en 190 x 190 a un endroit et en pleine largeur sur 200 px de haut a l'autre. Il est livre a 1254 x 1254 : 62 452 octets. A `width=380` il fait 8 800 octets, a `width=800` il en fait 27 300.

**Fichiers :**
- Modifier : `sections/ch-guide7.liquid` en ligne, lignes 100 et 207
- Test : `test_perf_mobile_octets.py`

- [ ] **Etape 1 : ecrire le test qui echoue**

```python
PACK = 'https://cdn.shopify.com/s/files/1/1028/6730/4831/files/chatelier-massif-01-packshot.png?v=1788034677'

def test_le_packshot_du_guide_est_dimensionne_et_lazy():
    avant = (
        '<img src="%s" alt="Le Massif" style="width: 190px; height: 190px; object-fit: cover;">\n'
        '<img src="%s" alt="Le Massif" style="width: 100%%; height: 200px; object-fit: cover;">'
    ) % (PACK, PACK)
    apres, n = appliquer('sections/ch-guide7.liquid', avant)
    assert n == 2
    assert apres.count('loading="lazy"') == 2
    assert '&width=380' in apres and '&width=800' in apres
    encore, n2 = appliquer('sections/ch-guide7.liquid', apres)
    assert n2 == 0 and encore == apres
```

- [ ] **Etape 2 : lancer le test, verifier qu'il echoue**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -k packshot_du_guide -v`
Attendu : FAIL, `assert 0 == 2`

- [ ] **Etape 3 : ecrire le patch**

```python
_PACK = 'files/chatelier-massif-01-packshot.png?v=1788034677'

def _guide_packshot(contenu):
    n = 0
    for style_marqueur, largeur, dims in (
        ('width: 190px; height: 190px', '380', ' width="380" height="380"'),
        ('width: 100%; height: 200px', '800', ' width="800" height="800"'),
    ):
        cible = '<img src="https://cdn.shopify.com/s/files/1/1028/6730/4831/%s"' % _PACK
        if cible not in contenu:
            continue
        # ne patcher que la balise dont le style correspond
        i = contenu.find(cible)
        while i != -1:
            fin = contenu.find('>', i)
            balise = contenu[i:fin + 1]
            if style_marqueur in balise and 'loading=' not in balise:
                neuve = (balise
                         .replace(_PACK, _PACK + '&width=' + largeur, 1)
                         .replace('<img ', '<img loading="lazy" decoding="async"%s ' % dims, 1))
                contenu = contenu[:i] + neuve + contenu[fin + 1:]
                n += 1
                break
            i = contenu.find(cible, fin)
    return contenu, n

PATCHES.setdefault('sections/ch-guide7.liquid', []).append(_guide_packshot)
```

- [ ] **Etape 4 : lancer tous les tests**

Lancer : `python3 -m pytest test_perf_mobile_octets.py -v`
Attendu : PASS

- [ ] **Etape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/perf_mobile_octets.py" "Niches/arbre-a-chat/build-theme/test_perf_mobile_octets.py"
git commit -m "fix(arbre-a-chat): le packshot du guide n'est plus servi en 1254 px pour un rendu de 190 px"
```

---

### Tache 7 : le harnais de controle, sur pages servies

**Fichiers :**
- Creer : `Niches/arbre-a-chat/build-theme/verif_poids_mobile.py`

Le nom n'existe pas encore : `verif_images.py` et `perf_images_massif.py` sont pris, ne pas les reutiliser, un harnais qui retrecit reste vert et ne proteste pas.

**Ce que le harnais controle**, sur une URL passee en argument, avec un UA iPhone et `Accept: image/avif,image/webp,image/apng,image/*,*/*;q=0.8` :

1. Code HTTP 200 et HTML de plus de 20 Ko, sinon c'est un 429 deguise et le harnais s'arrete.
2. Zero URL d'image `cdn.shopify.com` sans parametre `width=`, hors SVG.
3. Zero `loading="eager"` dans le bloc `.ch-mega`.
4. Les deux images du tiroir portent `loading="lazy"`.
5. Le HTML commence par le `<style>` de bascule, donc la regle precede le premier `.ch-mob`.
6. Le total des octets images reellement transferes sur un viewport 412 px est inferieur au releve d'avant, chiffre inscrit en dur dans le harnais page par page.

- [ ] **Etape 1 : relever l'etat AVANT, sur le theme en ligne, et l'inscrire dans le harnais**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 verif_poids_mobile.py --releve https://chateliers.com/ https://chateliers.com/products/le-massif https://chateliers.com/products/griffoir-mural-sisal-forme-feuille https://chateliers.com/collections/arbres-a-chat
```

Attendu : un tableau des octets images par page, ecrit dans `verif_poids_mobile.py` comme seuils de reference.

- [ ] **Etape 2 : lancer le harnais sur le theme EN LIGNE, verifier qu'il est ROUGE**

Lancer : `python3 verif_poids_mobile.py https://chateliers.com/`
Attendu : ECHEC sur les controles 2, 3, 4 et 5. Un harnais qui serait vert avant correction ne controle rien.

- [ ] **Etape 3 : creer le duplicata, appliquer les cinq patches, pousser**

```bash
python3 perf_mobile_octets.py --source 200190951807 --creer-duplicata "Perf mobile 2026-09-22" --pousser
```

Le script doit attendre la fin de `themeDuplicate` avant de pousser, et refuser tout fichier que `garde_gmc` signale.

- [ ] **Etape 4 : lancer le harnais sur le duplicata, verifier qu'il est VERT**

Lancer : `python3 verif_poids_mobile.py "<url du duplicata>"`
Attendu : les six controles passent. Si un fichier semble non pousse, repousser le meme fichier une seconde fois avant de chercher plus loin.

- [ ] **Etape 5 : mesurer le gain, apercu contre apercu**

Trois tirs alternes entre l'ancien theme en apercu et le nouveau en apercu, jamais un apercu contre un publie :

```bash
npx lighthouse@12 "<url duplicata>" --throttling-method=devtools --form-factor=mobile --screenEmulation.mobile --only-categories=performance --output=json --output-path=/tmp/apres.json
```

Lire la mediane de trois tirs, le CLS, et le total `total-byte-weight`. Attendu : CLS stable sous 0,05 sur les trois tirs, et le poids images en baisse d'au moins 200 Ko sur une fiche produit.

- [ ] **Etape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_poids_mobile.py"
git commit -m "test(arbre-a-chat): harnais du poids image mobile, six controles sur pages servies"
```

---

### Tache 8 : publication

- [ ] **Etape 1 : presenter a Raji le duplicata et les chiffres**

Lui donner l'URL d'apercu, le tableau avant/apres par page, et la liste de ce qui a change a l'oeil, qui doit etre vide.

- [ ] **Etape 2 : attendre le GO explicite**

Aucune publication sans accord. Le theme en ligne actuel, 200190951807, reste le retour arriere.

- [ ] **Etape 3 : publier, puis chauffer le cache avant de mesurer**

Un theme fraichement publie n'a aucun cache de page chaud, ses premiers chargements sont les plus lents de sa vie. Charger deux ou trois fois chaque grand type de page, attendre quelques minutes, puis seulement mesurer en trois tirs et prendre la mediane.

- [ ] **Etape 4 : relancer le harnais sur le live**

Lancer : `python3 verif_poids_mobile.py https://chateliers.com/`
Attendu : six controles verts.

- [ ] **Etape 5 : consigner**

Mettre a jour `Niches/arbre-a-chat/_index.md` et le journal de session avec les chiffres finaux.

---

## Ce que ce plan ne fait pas, et pourquoi

- **Les 100 fichiers sources en `.webp`.** Le CDN Shopify ne ressert jamais une source `.webp` en webp, il la transcode en JPEG, a toutes les largeurs et quel que soit l'en-tete du navigateur. Mesure : 26 % de trop en moyenne sur les 10 plus affichees, jusqu'a 82 % sur les pastilles d'offre qui ont de la transparence et retombent en PNG. Les repasser en PNG est un gain reel, mais c'est une manipulation des Fichiers et des references, pas du theme : passe separee.
- **Les 28 balises en dur des corps d'articles.** Elles vivent dans le contenu Shopify, deux guides sont programmes, et une ecriture maladroite casserait une publication datee.
- **Clarity et le prechargement `checkout-web`.** 212 ms de CPU pour Clarity, 375 Ko pour Shop Pay. Ce sont des decisions de Raji, pas des reglages, et elles ne changent que le score simule.
- **Le score PageSpeed.** Il restera bas apres cette passe, parce qu'il est domine par le Render Delay des scripts Shopify rejoues a x4 par le simulateur. Le gain de cette passe est sur les octets reels du visiteur mobile.
