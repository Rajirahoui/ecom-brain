---
type: plan
title: Plan — moteur d'offres tournantes, étiquettes, minuteur, bandeau
niche: arbre-a-chat
created: 2026-09-30
tags: [ecom, offres, promo, shopify, arbre-a-chat]
---

# Moteur d'offres tournantes, plan d'implémentation

> **Pour les exécutants :** sous-skill requis, `superpowers:executing-plans` ou
> `superpowers:subagent-driven-development`. Les étapes sont des cases à cocher.

**But :** une offre change toutes les 24 heures, un minuteur tourne en permanence et dit vrai, chaque carte et chaque fiche porte une étiquette, et aucun prix produit ne bouge dans la rotation.

**Architecture :** le moteur n'est pas nouveau, ce sont les quatre remises automatiques BXGY déjà en place (`CH-REMISE-ARBRES`, `GRIFFOIRS`, `MURAUX`, `PIECES`). On leur donne une horloge : chaque jour un script les remplace avec un `endsAt` à minuit. Un métaobjet `ch_offre` porte l'offre du jour et sa date de fin, un métachamp boutique `ch.offre_courante` le désigne, et le thème le lit pour rendre l'étiquette et le minuteur. Le minuteur affiche la date de fin de la remise réelle, jamais une durée calculée côté client.

**Stack :** Python 3 (`shopify.py` pour l'Admin API), Liquid, `pousser_sections.py` pour les pushes, harnais `verif_*.py`.

**Spec :** les décisions sont dans ce document, section « Décisions actées ». Maquette de référence : https://claude.ai/artifact/VBvk9wiFHVoyTBBvyy3N3R

---

## Décisions actées (2026-09-21 au 2026-09-30, avec Raji)

1. **Deux barrés licites seulement** : promotion datée avec référence réellement pratiquée, et composition dont le barré est la somme de composants achetables. Jamais de barré permanent.
2. **La rotation de 24 h ne touche jamais au prix d'un produit.** Un cadeau et une remise panier n'annoncent aucune baisse, donc ils ne consomment pas la référence des 30 jours. C'est ce qui rend le minuteur permanent compatible avec un barré à pleine taille lors d'un événement.
3. **Les trois créneaux** : jour 1 l'herbe à chat offerte, jour 2 vingt euros dès deux cents euros, jour 3 le griffoir vertical à -50 %.
4. **Plancher de marge ×2 après remise**, calculé sur le coût réel rendu.
5. **Bandeau à trois messages tournants** : livraison offerte en France métropolitaine, l'offre du jour avec son minuteur, retours sous 30 jours transport offert.
6. **Le prix reste noir sur la fiche**, terracotta sur les cartes quand un barré est affiché.
7. **Étiquette en euros**, `ÉCONOMISEZ X €` ou `X € OFFERTS`, jamais en pourcentage. Vocabulaire unique sur tout le site, y compris dans le bloc formules qui dit aujourd'hui « Economie de ».
8. **Minuteur** dans le bandeau, dans l'en-tête du bloc formules, et en une ligne sous le total du tiroir panier. Nulle part ailleurs.
9. **Les fiches bundle restent en brouillon** et n'apparaissent jamais en collection. Les compositions ne se voient que dans le bloc formules.
10. **Prix à corriger** : griffoir vertical 59 → 64,90, planche lot de 2 39,90 → 59,90, arbre 184 cm 169 → 199, herbe à chat 9,90 → 14,90.
11. **Le tiroir panier dit 14 jours** alors que CGV, page Retours et fiche disent 30. À corriger.

## Global Constraints

- **Zéro tiret cadratin** dans tout fichier écrit, code, copy, vault et messages. `grep -c '—'` doit rendre 0 sur chaque fichier touché.
- **Gate HALAL, veto absolu** : zéro fausse urgence. Un minuteur ne s'affiche que si une date de fin réelle existe en base, et disparaît quand elle est passée.
- **Plancher de marge ×2** après remise, sur le coût réel. Aucun produit ne descend en dessous.
- **Cible de tous les pushes : le thème dupliqué**, jamais MAIN, jusqu'au go explicite de Raji.
- **Ne jamais régénérer une section par un générateur** (`build_*.py`) : les générateurs effacent les patchs directs posés depuis le 2026-09-11. On patche le fichier tiré du thème.
- `garde_gmc.py` refuse les pushes de sections complètes, il tourne dans `pousser_sections.py`.
- `themeDuplicate` est asynchrone : attendre la fin de la copie avant tout push, sinon la copie écrase.
- Après toute duplication, **comparer la liste des fichiers** source et copie : un thème recopié perd les fichiers ajoutés après sa création.
- Si un push ne se voit pas sur le storefront, **repousser le même fichier** : la première écriture reste invisible jusqu'au second push.
- `theme.files` plafonne à 250, toute lecture de thème pagine.
- Les tests Python vivent dans `build-theme/test_*.py`, lancés par `python3 -m pytest`.

## Review Focus

Cinq cas que la spec implique mais qu'aucune tâche n'exerce spontanément. Chaque ligne a son test posé dans la tâche qui possède le code.

1. **La date de fin est passée mais la remise traîne en base.** Le thème doit n'afficher ni minuteur ni étiquette. Test dans la tâche 6.
2. **Le métachamp `ch.offre_courante` est absent ou vide.** La page doit se rendre normalement, sans étiquette ni minuteur, sans erreur Liquid. Test dans la tâche 6.
3. **Un panier mélange deux familles.** Shopify n'applique qu'une remise produit par commande : le tiroir doit nommer celle qui a été retenue, pas celle que la carte annonçait. Test dans la tâche 8.
4. **`unitCost` est absent sur un produit.** Le calcul de plafond doit exclure le produit du périmètre, jamais le laisser passer avec un plafond inventé. Test dans la tâche 3.
5. **Le script de rotation tourne deux fois dans la même journée.** Il doit être idempotent et ne pas empiler deux remises sur le même déclencheur. Test dans la tâche 4.

---

## Structure des fichiers

**Créés dans `build-theme/` :**

| Fichier | Responsabilité |
|---|---|
| `plancher.py` | lit `unitCost` et le prix, rend le plafond de remise par produit à ×2 |
| `test_plancher.py` | tests du plafond |
| `offres.py` | le moteur : snapshot, écriture des 4 remises avec `endsAt`, métaobjet, rotation |
| `test_offres.py` | tests de la rotation et de l'idempotence |
| `retour_offres.py` | retour arrière : restaure remises et prix depuis le snapshot |
| `verif_offres.py` | harnais sur pages servies : étiquette, minuteur, cohérence des dates |
| `snapshot-offres-<date>.json` | état d'avant, produit par `offres.py snapshot` |

**Créés dans le thème :**

| Fichier | Responsabilité |
|---|---|
| `snippets/ch-prix.liquid` | seul rendu de prix du site : prix, barré, étiquette |
| `snippets/ch-minuteur.liquid` | seul rendu de minuteur : lit la date de fin, se tait si elle est passée |
| `snippets/ch-badge-offre.liquid` | la pastille d'offre du jour sur une carte |

**Modifiés dans le thème** (tirés du thème dupliqué, patchés, repoussés) :
`sections/ch-header.liquid`, `sections/ch-panier.liquid`, `sections/ch-fiche.liquid`, `sections/ch-fiche-produit.liquid`, `sections/ch-collection-generique.liquid`, `sections/ch-accueil.liquid`, `snippets/ch-carte-produit.liquid`, `snippets/ch-gamme.liquid`, `snippets/ch-encart-produit.liquid`, `snippets/ch-formules.liquid`.

---

## Lot A, invisible pour le client

Tout ce lot s'écrit dans le thème dupliqué. Le site en ligne ne change pas.

### Tâche 1 : dupliquer MAIN et vérifier la copie

**Files:**
- Create: `build-theme/dupliquer_theme.py`

**Interfaces:**
- Produces: `dupliquer(nom)` rend l'id numérique du thème créé. Les tâches suivantes poussent dessus via `pousser_sections.py --theme <id>`.

- [ ] **Étape 1 : écrire le script de duplication**

```python
#!/usr/bin/env python3
"""Duplique le theme MAIN et controle que la copie porte les memes fichiers.

themeDuplicate est asynchrone : pousser pendant la copie fait ecraser les
fichiers pousses. On attend que la copie porte autant de fichiers que la
source avant de rendre la main. Et un theme recopie perd parfois des fichiers
ajoutes apres sa creation : on compare les deux listes, pas les compteurs.
"""
import sys, time
sys.path.insert(0, ".")
from shopify import gql

def fichiers(gid):
    noms, curseur = set(), None
    while True:
        r = gql(
            "query($id:ID!,$a:String){theme(id:$id){files(first:250,after:$a)"
            "{pageInfo{hasNextPage endCursor}nodes{filename}}}}",
            {"id": gid, "a": curseur},
        )["data"]["theme"]["files"]
        noms |= {n["filename"] for n in r["nodes"]}
        if not r["pageInfo"]["hasNextPage"]:
            return noms
        curseur = r["pageInfo"]["endCursor"]

def dupliquer(nom):
    src = gql("{themes(first:1,roles:[MAIN]){nodes{id name}}}")["data"]["themes"]["nodes"][0]
    print(f"source : {src['name']} ({src['id'].rsplit('/', 1)[-1]})")
    attendus = fichiers(src["id"])
    r = gql(
        "mutation($id:ID!,$n:String!){themeDuplicate(id:$id,name:$n)"
        "{theme{id}userErrors{field message}}}",
        {"id": src["id"], "n": nom},
    )["data"]["themeDuplicate"]
    if r["userErrors"]:
        raise SystemExit(f"duplication refusee : {r['userErrors']}")
    cible = r["theme"]["id"]
    for _ in range(60):
        time.sleep(5)
        manquants = attendus - fichiers(cible)
        if not manquants:
            print(f"copie complete : {cible.rsplit('/', 1)[-1]}")
            return cible.rsplit("/", 1)[-1]
        print(f"  copie en cours, {len(manquants)} fichiers manquants")
    raise SystemExit(f"copie incomplete apres 5 min : {sorted(manquants)[:10]}")

if __name__ == "__main__":
    print(dupliquer(sys.argv[1] if len(sys.argv) > 1 else "Offres 2026-09-30"))
```

- [ ] **Étape 2 : lancer la duplication**

Run: `cd build-theme && python3 dupliquer_theme.py "Offres 2026-09-30"`
Expected: la source est `Perf mobile 2026-09-22`, puis « copie complete » et un id numérique.

- [ ] **Étape 3 : noter l'id dans l'environnement du shell de travail**

Run: `export CH_THEME=<id rendu>`
Toutes les commandes suivantes passent `--theme $CH_THEME`.

- [ ] **Étape 4 : commit**

```bash
git add build-theme/dupliquer_theme.py
git commit -m "build(arbre-a-chat): duplication de theme avec controle de la liste des fichiers"
```

---

### Tâche 2 : tirer les fichiers du thème et inventorier les rendus de prix

**Files:**
- Create: `build-theme/tirer_theme.py`
- Create: `build-theme/.theme/<id>/` (fichiers tirés, non versionnés)

**Interfaces:**
- Produces: `tirer(gid, noms)` écrit chaque fichier sous `.theme/<id>/<chemin aplati>` et rend la liste des chemins locaux.

- [ ] **Étape 1 : écrire le script de tirage**

```python
#!/usr/bin/env python3
"""Tire des fichiers d'un theme vers .theme/<id>/, pour les patcher a la main.

On ne regenere jamais une section par un generateur : depuis le 2026-09-11 les
generateurs effacent les patchs directs. On tire, on patche, on repousse.
"""
import os, sys
sys.path.insert(0, ".")
from shopify import gql

def tirer(theme_id, noms):
    gid = f"gid://shopify/OnlineStoreTheme/{theme_id}"
    dossier = os.path.join(".theme", str(theme_id))
    os.makedirs(dossier, exist_ok=True)
    r = gql(
        "query($id:ID!,$n:[String!]){theme(id:$id){files(first:20,filenames:$n)"
        "{nodes{filename body{... on OnlineStoreThemeFileBodyText{content}}}}}}",
        {"id": gid, "n": noms},
    )["data"]["theme"]["files"]["nodes"]
    rendus = []
    for f in r:
        chemin = os.path.join(dossier, f["filename"].replace("/", "__"))
        open(chemin, "w").write(f["body"]["content"])
        rendus.append(chemin)
        print(f"  {f['filename']} -> {chemin}")
    manquants = set(noms) - {f["filename"] for f in r}
    if manquants:
        print(f"ABSENTS DU THEME : {sorted(manquants)}")
    return rendus

if __name__ == "__main__":
    tirer(sys.argv[1], sys.argv[2:])
```

- [ ] **Étape 2 : tirer les dix fichiers à modifier**

```bash
python3 tirer_theme.py $CH_THEME \
  sections/ch-header.liquid sections/ch-panier.liquid sections/ch-fiche.liquid \
  sections/ch-fiche-produit.liquid sections/ch-collection-generique.liquid \
  sections/ch-accueil.liquid snippets/ch-carte-produit.liquid \
  snippets/ch-gamme.liquid snippets/ch-encart-produit.liquid snippets/ch-formules.liquid
```

- [ ] **Étape 3 : inventorier les rendus de prix**

Run: `grep -c "money_without_currency\|money_with_currency" .theme/$CH_THEME/*.liquid`
Expected: une ligne par fichier. Le relevé du 2026-09-21 donnait 38 rendus sur 9 fichiers. Noter le total obtenu : il sert de compteur de contrôle à la tâche 5, où chaque rendu devient un appel à `ch-prix`.

- [ ] **Étape 4 : commit**

```bash
git add build-theme/tirer_theme.py
git commit -m "build(arbre-a-chat): tirage de fichiers de theme pour patch direct"
```

---

### Tâche 3 : le plafond de remise par produit

**Files:**
- Create: `build-theme/plancher.py`
- Test: `build-theme/test_plancher.py`

**Interfaces:**
- Produces: `plafond(prix, cout, plancher=2.0)` rend le pourcentage maximum de remise en entier, ou `None` si le produit ne peut pas être remisé. `catalogue()` rend `{handle: {"prix": float, "cout": float, "plafond": int|None}}`.

- [ ] **Étape 1 : écrire les tests qui échouent**

```python
import pytest
from plancher import plafond

def test_marge_confortable_autorise_vingt_pourcent():
    # hamac : 49,90 pour 18,19 de cout, x2,74. A -20 % il reste x2,19.
    assert plafond(49.90, 18.19) == 20

def test_marge_juste_plafonne_sous_vingt():
    # Le Massif : 229 pour 108,35, x2,11. Il ne supporte que -5 %.
    assert plafond(229.00, 108.35) == 5

def test_produit_deja_sous_le_plancher_est_exclu():
    # planche lot de 2 : 39,90 pour 28,99, x1,38. Aucune remise possible.
    assert plafond(39.90, 28.99) is None

def test_cout_absent_exclut_le_produit():
    # un cout non releve ne vaut pas un cout de zero : on exclut, on n'invente pas.
    assert plafond(99.00, None) is None

def test_cout_zero_exclut_le_produit():
    assert plafond(99.00, 0) is None
```

- [ ] **Étape 2 : lancer les tests pour les voir échouer**

Run: `cd build-theme && python3 -m pytest test_plancher.py -v`
Expected: FAIL, `ModuleNotFoundError: No module named 'plancher'`

- [ ] **Étape 3 : écrire l'implémentation minimale**

```python
#!/usr/bin/env python3
"""Le plafond de remise d'un produit, borne par le plancher de marge.

Un cout non releve n'est pas un cout de zero. Sans cout, le produit sort du
perimetre : c'est la seule reponse qui ne fait pas vendre a perte par defaut.
"""
import sys
sys.path.insert(0, ".")

PLANCHER = 2.0
REMISE_MAX = 20

def plafond(prix, cout, plancher=PLANCHER):
    if not cout or float(cout) <= 0:
        return None
    x = float(prix) / float(cout)
    if x <= plancher:
        return None
    pct = int((1 - plancher / x) * 100)
    return min(pct, REMISE_MAX) if pct >= 1 else None

def catalogue():
    from shopify import gql
    q = """{products(first:100){nodes{handle status
      variants(first:1){nodes{price inventoryItem{unitCost{amount}}}}}}}"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        if p["status"] != "ACTIVE":
            continue
        v = p["variants"]["nodes"][0]
        cout = (v["inventoryItem"]["unitCost"] or {}).get("amount")
        out[p["handle"]] = {
            "prix": float(v["price"]),
            "cout": float(cout) if cout else None,
            "plafond": plafond(v["price"], cout),
        }
    return out

if __name__ == "__main__":
    for h, d in sorted(catalogue().items(), key=lambda kv: -(kv[1]["plafond"] or 0)):
        print(f"{str(d['plafond']):>5} % max  prix {d['prix']:>7} cout {str(d['cout']):>7}  {h}")
```

- [ ] **Étape 4 : lancer les tests pour les voir passer**

Run: `cd build-theme && python3 -m pytest test_plancher.py -v`
Expected: 5 passed

- [ ] **Étape 5 : relever le catalogue réel**

Run: `cd build-theme && python3 plancher.py`
Expected: une ligne par produit ACTIVE. Les produits sans `unitCost` sortent avec `None` : les lister à Raji, ce sont autant de produits qu'aucune offre ne pourra toucher tant que leur coût n'est pas saisi dans l'admin.

- [ ] **Étape 6 : commit**

```bash
git add build-theme/plancher.py build-theme/test_plancher.py
git commit -m "feat(arbre-a-chat): plafond de remise par produit, borne par le plancher de marge"
```

---

### Tâche 4 : le moteur de rotation

**Files:**
- Create: `build-theme/offres.py`
- Test: `build-theme/test_offres.py`
- Create: `build-theme/retour_offres.py`

**Interfaces:**
- Consumes: `plancher.catalogue()`
- Produces: `offre_du_jour(jour)` rend le dict de l'offre (clé, titre, badge, type, cible). `fin_de_journee(maintenant)` rend l'ISO de minuit. `appliquer(offre, fin)` écrit les remises et le métaobjet. `snapshot()` écrit l'état d'avant dans un JSON.

- [ ] **Étape 1 : écrire les tests qui échouent**

```python
import datetime as dt
import pytest
from offres import offre_du_jour, fin_de_journee, ROTATION

def test_la_rotation_a_trois_creneaux():
    assert len(ROTATION) == 3

def test_le_jour_choisit_le_creneau_par_modulo():
    a = offre_du_jour(dt.date(2026, 10, 1))
    b = offre_du_jour(dt.date(2026, 10, 2))
    c = offre_du_jour(dt.date(2026, 10, 3))
    d = offre_du_jour(dt.date(2026, 10, 4))
    assert {a["cle"], b["cle"], c["cle"]} == {o["cle"] for o in ROTATION}
    assert d["cle"] == a["cle"]

def test_deux_appels_le_meme_jour_rendent_la_meme_offre():
    # idempotence : relancer le script ne doit pas empiler une seconde remise.
    j = dt.date(2026, 10, 7)
    assert offre_du_jour(j) == offre_du_jour(j)

def test_la_fin_est_minuit_du_jour_meme():
    fin = fin_de_journee(dt.datetime(2026, 10, 1, 14, 30))
    assert fin.hour == 23 and fin.minute == 59 and fin.day == 1

def test_aucune_offre_ne_touche_au_prix_du_produit_principal():
    # la regle qui tient tout : le prix ne bouge pas dans la rotation.
    for o in ROTATION:
        assert o["type"] in ("cadeau", "panier", "second_article")
        assert "prix_produit" not in o
```

- [ ] **Étape 2 : lancer les tests pour les voir échouer**

Run: `cd build-theme && python3 -m pytest test_offres.py -v`
Expected: FAIL, `ModuleNotFoundError: No module named 'offres'`

- [ ] **Étape 3 : écrire l'implémentation**

```python
#!/usr/bin/env python3
"""Le moteur d'offres. Ce qui tourne ne touche jamais au prix d'un produit.

Une baisse de prix se refere au prix le plus bas des 30 jours precedents : en la
repetant chaque jour, il ne resterait plus rien a barrer. Un cadeau, une remise
panier et une remise sur un second article n'annoncent aucune baisse sur le
produit principal, donc ils peuvent revenir tous les trois jours sans rien
abimer.
"""
import datetime as dt
import json
import sys
sys.path.insert(0, ".")
from shopify import gql

ROTATION = [
    {
        "cle": "herbe-offerte",
        "type": "cadeau",
        "titre": "L'herbe à chat offerte avec tout arbre",
        "badge": "14,90 € OFFERTS",
        "bandeau": "L'HERBE À CHAT OFFERTE AVEC TOUT ARBRE",
        "cible": "arbres",
    },
    {
        "cle": "vingt-des-deux-cents",
        "type": "panier",
        "titre": "20 € de remise dès 200 € d'achat",
        "badge": "20 € DE REMISE",
        "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT",
        "cible": "tout",
    },
    {
        "cle": "griffoir-moitie-prix",
        "type": "second_article",
        "titre": "Le griffoir vertical à -50 % avec tout arbre",
        "badge": "ÉCONOMISEZ 32 €",
        "bandeau": "LE GRIFFOIR VERTICAL À -50 % AVEC TOUT ARBRE",
        "cible": "arbres",
    },
]

def offre_du_jour(jour=None):
    jour = jour or dt.date.today()
    return ROTATION[jour.toordinal() % len(ROTATION)]

def fin_de_journee(maintenant=None):
    maintenant = maintenant or dt.datetime.now()
    return maintenant.replace(hour=23, minute=59, second=0, microsecond=0)

def snapshot(chemin=None):
    """L'etat d'avant, pour que retour_offres.py puisse tout remettre."""
    chemin = chemin or f"snapshot-offres-{dt.date.today()}.json"
    etat = {
        "remises": gql(
            "{discountNodes(first:50){nodes{id discount{"
            "... on DiscountAutomaticBxgy{title status startsAt endsAt}"
            "... on DiscountAutomaticBasic{title status startsAt endsAt}}}}}"
        )["data"]["discountNodes"]["nodes"],
        "produits": gql(
            "{products(first:100){nodes{handle variants(first:3)"
            "{nodes{id price compareAtPrice}}}}}"
        )["data"]["products"]["nodes"],
        "pris_le": dt.datetime.now().isoformat(),
    }
    json.dump(etat, open(chemin, "w"), ensure_ascii=False, indent=1)
    print(f"snapshot ecrit : {chemin}")
    return chemin

if __name__ == "__main__":
    if sys.argv[1:2] == ["snapshot"]:
        snapshot()
    else:
        o = offre_du_jour()
        print(json.dumps({**o, "fin": fin_de_journee().isoformat()}, ensure_ascii=False, indent=1))
```

- [ ] **Étape 4 : lancer les tests pour les voir passer**

Run: `cd build-theme && python3 -m pytest test_offres.py -v`
Expected: 5 passed

- [ ] **Étape 5 : prendre le snapshot d'avant**

Run: `cd build-theme && python3 offres.py snapshot`
Expected: un fichier `snapshot-offres-2026-09-30.json` contenant les 4 remises sans `endsAt` et les prix actuels. C'est le filet de retour arrière du lot B.

- [ ] **Étape 6 : commit**

```bash
git add build-theme/offres.py build-theme/test_offres.py build-theme/snapshot-offres-*.json
git commit -m "feat(arbre-a-chat): moteur d'offres tournantes, trois creneaux qui ne touchent pas au prix"
```

---

### Tâche 5 : le snippet de prix unique

**Files:**
- Create: `.theme/$CH_THEME/snippets__ch-prix.liquid`
- Modify: les fichiers tirés à la tâche 2 qui rendent un prix

**Interfaces:**
- Produces: `{%- render 'ch-prix', product: p, variant: v, taille: 'carte' -%}`, `taille` valant `carte`, `fiche`, `formule` ou `panier`.

- [ ] **Étape 1 : écrire le snippet**

```liquid
{% comment %}
  CHATELIERS - le seul rendu de prix du site.
  Le barre ne s'affiche que si compare_at_price existe ET depasse le prix : il
  ne s'affiche jamais sur decision de gabarit. L'etiquette est en euros, jamais
  en pourcentage, et le mot est le meme partout : ECONOMISEZ.
  Parametres : product, variant, taille ('carte' | 'fiche' | 'formule' | 'panier')
{% endcomment %}
{%- assign p = variant | default: product.selected_or_first_available_variant -%}
{%- assign barre = p.compare_at_price -%}
{%- if taille == 'fiche' -%}
  {%- assign fp = 35 -%}{%- assign fb = 19 -%}{%- assign fe = 12 -%}{%- assign couleur = '#2B1F14' -%}
{%- elsif taille == 'carte' -%}
  {%- assign fp = 19 -%}{%- assign fb = 14 -%}{%- assign fe = 11 -%}
  {%- if barre > p.price -%}{%- assign couleur = '#B4532A' -%}{%- else -%}{%- assign couleur = '#2B1F14' -%}{%- endif -%}
{%- else -%}
  {%- assign fp = 18 -%}{%- assign fb = 13.5 -%}{%- assign fe = 11 -%}{%- assign couleur = '#2B1F14' -%}
{%- endif -%}
<span style="display: inline-flex; align-items: baseline; gap: 9px; flex-wrap: wrap;">
  <span style="font-size: {{ fp }}px; font-weight: 700; color: {{ couleur }};">{{ p.price | money_without_currency }} €</span>
  {%- if barre > p.price -%}
    <s style="font-size: {{ fb }}px; color: #6E5D48;">{{ barre | money_without_currency }} €</s>
    {%- assign eco = barre | minus: p.price -%}
    <span style="background: #B4532A; color: #FDFBF7; font-size: {{ fe }}px; font-weight: 800; letter-spacing: 0.04em; padding: 5px 11px; border-radius: 999px; white-space: nowrap;">ÉCONOMISEZ {{ eco | money_without_currency }} €</span>
  {%- endif -%}
</span>
```

- [ ] **Étape 2 : remplacer chaque rendu de prix par un appel au snippet**

Dans chaque fichier tiré, remplacer les blocs du type
`<span style="...">{{ product.price | money_without_currency }} €</span>`
par `{%- render 'ch-prix', product: product, taille: 'carte' -%}`.

Run après remplacement: `grep -c "render 'ch-prix'" .theme/$CH_THEME/*.liquid`
Expected: le total doit égaler le nombre de rendus relevé à la tâche 2, étape 3. Un écart signifie un rendu oublié ou un doublon.

- [ ] **Étape 3 : contrôler qu'aucun cadratin n'est entré**

Run: `grep -c '—' .theme/$CH_THEME/*.liquid`
Expected: 0 partout.

- [ ] **Étape 4 : pousser sur le thème dupliqué**

```bash
python3 pousser_sections.py --theme $CH_THEME --creer snippets/ch-prix.liquid
python3 pousser_sections.py --theme $CH_THEME snippets/ch-carte-produit.liquid snippets/ch-gamme.liquid snippets/ch-encart-produit.liquid
```

- [ ] **Étape 5 : vérifier sur le storefront en aperçu**

L'aperçu exige le cookie, `preview_theme_id` en URL laisse lire le thème en ligne. Passer par l'URL d'aperçu du thème et contrôler l'id servi dans la page. Si le prix n'a pas changé, repousser le même fichier : le premier push reste invisible jusqu'au second.

- [ ] **Étape 6 : commit**

```bash
git add -A build-theme/.theme
git commit -m "feat(arbre-a-chat): snippet ch-prix, proprietaire unique du rendu de prix"
```

---

### Tâche 6 : le minuteur qui ne peut pas mentir

**Files:**
- Create: `.theme/$CH_THEME/snippets__ch-minuteur.liquid`
- Test: `build-theme/verif_offres.py` (premiers contrôles)

**Interfaces:**
- Produces: `{%- render 'ch-minuteur', libelle: 'Offre du jour' -%}`. Le snippet lit `shop.metafields.ch.offre_courante`.

- [ ] **Étape 1 : écrire le snippet avec son garde-fou serveur**

```liquid
{% comment %}
  CHATELIERS - le minuteur. Une seule date pour tous les visiteurs, lue sur la
  remise Shopify. Aucun cookie, aucun redemarrage par visite.
  Garde-fou : si la date est passee, le snippet ne rend RIEN, meme si le
  metachamp traine encore. Un controle qui laisserait passer une offre morte
  serait un controle qui ne controle rien.
{% endcomment %}
{%- assign offre = shop.metafields.ch.offre_courante.value -%}
{%- assign fin = offre.fin -%}
{%- assign fin_ts = fin | date: '%s' | plus: 0 -%}
{%- assign now_ts = 'now' | date: '%s' | plus: 0 -%}
{%- if offre != blank and fin != blank and fin_ts > now_ts -%}
<span class="ch-minuteur" data-ch-fin="{{ offre.fin }}" style="display: inline-flex; align-items: center; gap: 9px;">
  <span style="font-size: 13px; color: #6E5D48;">{{ libelle | default: 'Offre du jour' }}, fin dans</span>
  <span class="ch-minuteur-chiffres" style="display: flex; gap: 6px;"></span>
</span>

{%- comment -%}
  Piege de typage a lever a l'implementation : si ch.offre_courante est une
  reference de metaobjet, les champs se lisent en offre.fin.value et non
  offre.fin. Si c'est un metachamp json, offre.fin suffit. Controler le type
  rendu par l'API avant d'ecrire la suite, un champ vide ne leve aucune erreur
  en Liquid et le minuteur disparaitrait en silence.
{%- endcomment -%}
<script>
(function () {
  var racine = document.currentScript.previousElementSibling;
  var fin = new Date(racine.dataset.chFin).getTime();
  var boite = racine.querySelector('.ch-minuteur-chiffres');
  function pastille(v, u) {
    return '<span style="background:#2B1F14;color:#FDFBF7;font-size:12.5px;font-weight:700;padding:4px 9px;border-radius:7px;">'
      + String(v).padStart(2, '0') + ' ' + u + '</span>';
  }
  function battre() {
    var reste = fin - Date.now();
    if (reste <= 0) { racine.remove(); return; }
    var s = Math.floor(reste / 1000);
    var j = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600);
    var m = Math.floor(s % 3600 / 60), sec = s % 60;
    boite.innerHTML = (j > 0 ? pastille(j, 'j') : '') + pastille(h, 'h') + pastille(m, 'm')
      + (j > 0 ? '' : pastille(sec, 's'));
  }
  battre();
  setInterval(battre, 1000);
})();
</script>
{%- endif -%}
```

- [ ] **Étape 2 : écrire le harnais qui exerce les deux cas du Review Focus**

```python
#!/usr/bin/env python3
"""Harnais du moteur d'offres, sur pages reellement servies.

Il exerce les deux cas que personne ne rencontre en developpement : la date
passee et le metachamp absent. Un harnais qui ne teste que le cas nominal est
vert sur du vide.
"""
import datetime as dt
import re
import sys
import urllib.request
sys.path.insert(0, ".")
from shopify import gql

def page(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        if r.status != 200:
            raise SystemExit(f"HTTP {r.status} sur {url}, lire le code avant de conclure")
        return r.read().decode("utf-8", "replace")

def controles(html):
    offre = gql(
        '{shop{metafield(namespace:"ch",key:"offre_courante"){value}}}'
    )["data"]["shop"]["metafield"]
    minuteurs = re.findall(r'data-ch-fin="([^"]+)"', html)
    if offre is None:
        yield "metachamp absent, aucun minuteur rendu", len(minuteurs) == 0
        return
    fin = dt.datetime.fromisoformat(re.search(r'"fin":\s*"([^"]+)"', offre["value"]).group(1))
    passee = fin < dt.datetime.now(fin.tzinfo)
    if passee:
        yield "date passee, aucun minuteur rendu", len(minuteurs) == 0
        yield "date passee, aucune etiquette rendue", "ÉCONOMISEZ" not in html
    else:
        yield "un minuteur au moins est rendu", len(minuteurs) >= 1
        yield "toutes les dates rendues sont la meme", len(set(minuteurs)) <= 1
        yield "la date rendue est celle du metachamp", all(
            dt.datetime.fromisoformat(m) == fin for m in minuteurs
        )

if __name__ == "__main__":
    html = page(sys.argv[1])
    ko = 0
    for nom, ok in controles(html):
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print(f"{'tout vert' if ko == 0 else str(ko) + ' controles en echec'}")
    raise SystemExit(1 if ko else 0)
```

- [ ] **Étape 3 : pousser le snippet et lancer le harnais**

```bash
python3 pousser_sections.py --theme $CH_THEME --creer snippets/ch-minuteur.liquid
python3 verif_offres.py "<url d'apercu du theme>"
```
Expected: « metachamp absent, aucun minuteur rendu : OK », puisque le métaobjet n'existe pas encore. C'est le cas 2 du Review Focus, exercé avant que le nominal existe.

- [ ] **Étape 4 : commit**

```bash
git add build-theme/verif_offres.py build-theme/.theme
git commit -m "feat(arbre-a-chat): minuteur a date unique, muet des que l'echeance est passee"
```

---

### Tâche 7 : le bandeau à trois messages

**Files:**
- Modify: `.theme/$CH_THEME/sections__ch-header.liquid:5`

- [ ] **Étape 1 : remplacer le bandeau fixe par la boucle de trois messages**

Le bandeau actuel est un `<span>` unique portant `LIVRAISON OFFERTE`. Le remplacer par trois messages empilés dont un seul est visible, et une rotation toutes les 5 secondes. Le message 2 ne se rend que si une offre est en cours, sinon la boucle tourne sur deux messages.

```liquid
{%- assign offre = shop.metafields.ch.offre_courante.value -%}
<div class="ch-bandeau" style="background: #2B1F14; min-height: 42px; display: flex; align-items: center; justify-content: center; overflow: hidden;">
  <span class="ch-bandeau-msg" style="font-size: 13px; font-weight: 700; letter-spacing: 0.06em; color: #FDFBF7; text-align: center; padding: 0 12px;">LIVRAISON OFFERTE EN FRANCE MÉTROPOLITAINE</span>
  {%- if offre != blank -%}
  <span class="ch-bandeau-msg" hidden style="font-size: 13px; font-weight: 700; letter-spacing: 0.06em; color: #FDFBF7; text-align: center; padding: 0 12px; display: inline-flex; align-items: center; gap: 12px;">
    {{ offre.bandeau }}
    {%- render 'ch-minuteur', libelle: 'Fin' -%}
  </span>
  {%- endif -%}
  <span class="ch-bandeau-msg" hidden style="font-size: 13px; font-weight: 700; letter-spacing: 0.06em; color: #FDFBF7; text-align: center; padding: 0 12px;">RETOURS SOUS 30 JOURS, TRANSPORT OFFERT</span>
</div>
<script>
(function () {
  var msgs = document.querySelectorAll('.ch-bandeau .ch-bandeau-msg');
  if (msgs.length < 2) return;
  var i = 0;
  setInterval(function () {
    msgs[i].hidden = true;
    i = (i + 1) % msgs.length;
    msgs[i].hidden = false;
  }, 5000);
})();
</script>
```

- [ ] **Étape 2 : contrôler la largeur mobile**

Le message 1 fait 41 caractères. À 390 px il tient sur une ligne à 10,5 px, pas à 13 px. Ajouter une règle média qui descend la taille à 10,5 px sous 480 px, et mesurer sur l'URL d'aperçu réelle, jamais sur un harnais local : sans les polices auto-hébergées les mesures sont fausses.

- [ ] **Étape 3 : pousser et contrôler**

```bash
python3 pousser_sections.py --theme $CH_THEME sections/ch-header.liquid
grep -c '—' .theme/$CH_THEME/sections__ch-header.liquid
```
Expected: 0 cadratin, et le bandeau tourne sur deux messages tant qu'aucune offre n'est en cours.

- [ ] **Étape 4 : commit**

```bash
git add build-theme/.theme
git commit -m "feat(arbre-a-chat): bandeau a trois messages tournants, livraison France metropolitaine"
```

---

### Tâche 8 : le tiroir panier

**Files:**
- Modify: `.theme/$CH_THEME/sections__ch-panier.liquid:172` (les 14 jours)
- Modify: `.theme/$CH_THEME/sections__ch-header.liquid` (le tiroir `.ch-cart-drawer`)

Le tiroir réel du site est `.ch-cart-drawer` dans `ch-header.liquid`. Le tiroir Horizon natif est rendu mais mort : ne pas le modifier, ce serait invisible.

- [ ] **Étape 1 : corriger la promesse de retour**

Remplacer `14 jours pour changer d'avis` par `30 jours pour changer d'avis`. C'est la seule page du site qui disait encore 14 quand les CGV, la page Retours et la fiche disent 30.

Run: `grep -rn "14 jours" .theme/$CH_THEME/`
Expected: aucune occurrence après le remplacement.

- [ ] **Étape 2 : ajouter la ligne d'économie et le minuteur sous le total**

```liquid
{%- if cart.total_discount > 0 -%}
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 8px 0; font-size: 13px;">
  <span style="font-weight: 700; color: #24693A;">Vous économisez {{ cart.total_discount | money_without_currency }} €</span>
  {%- render 'ch-minuteur', libelle: 'Offre' -%}
</div>
{%- for remise in cart.cart_level_discount_applications -%}
  <div style="font-size: 11.5px; color: #5C4B3A;">Remise appliquée : {{ remise.title }}</div>
{%- endfor -%}
{%- endif -%}
```

La boucle sur `cart_level_discount_applications` est le cas 3 du Review Focus : Shopify n'applique qu'une remise produit par commande, donc un panier qui mélange deux familles n'obtient pas forcément celle que la carte annonçait. Le tiroir nomme celle qui a été retenue.

- [ ] **Étape 3 : pousser et exercer le cas du panier mixte**

```bash
python3 pousser_sections.py --theme $CH_THEME sections/ch-header.liquid sections/ch-panier.liquid
```
Puis, sur l'aperçu, mettre au panier un arbre et un griffoir et vérifier que la ligne « Remise appliquée » nomme une seule remise. Tester le bouton par hit-test, `.click()` ment sur un bouton recouvert. Le bandeau de consentement est en `position: fixed` avec un `z-index` de 2000000 et recouvre le bas de l'écran en mobile.

- [ ] **Étape 4 : commit**

```bash
git add build-theme/.theme
git commit -m "feat(arbre-a-chat): tiroir panier, economie, minuteur et remise reellement appliquee"
```

---

### Tâche 9 : l'étiquette d'offre sur les cartes et l'en-tête des formules

**Files:**
- Create: `.theme/$CH_THEME/snippets__ch-badge-offre.liquid`
- Modify: `snippets__ch-carte-produit.liquid`, `snippets__ch-gamme.liquid`, `snippets__ch-formules.liquid`

- [ ] **Étape 1 : écrire le badge d'offre**

```liquid
{% comment %}
  CHATELIERS - la pastille de l'offre du jour sur une carte.
  Elle annonce l'offre, pas une economie : hors evenement date, aucun prix n'est
  barre, donc il n'y a aucune economie a annoncer. Elle ne se rend que si le
  produit est dans la cible de l'offre en cours.
  Parametres : product
{% endcomment %}
{%- assign offre = shop.metafields.ch.offre_courante.value -%}
{%- if offre != blank -%}
  {%- assign fin_ts = offre.fin | date: '%s' | plus: 0 -%}
  {%- assign now_ts = 'now' | date: '%s' | plus: 0 -%}
  {%- if fin_ts > now_ts -%}
    {%- assign vise = false -%}
    {%- if offre.cible == 'tout' -%}{%- assign vise = true -%}
    {%- else -%}
      {%- for c in product.collections -%}
        {%- if c.handle == offre.cible -%}{%- assign vise = true -%}{%- endif -%}
      {%- endfor -%}
    {%- endif -%}
    {%- if vise -%}
      <span style="position: absolute; top: 12px; left: 12px; background: #B4532A; color: #FDFBF7; font-size: 11px; font-weight: 800; letter-spacing: 0.04em; padding: 5px 11px; border-radius: 999px;">{{ offre.badge }}</span>
    {%- endif -%}
  {%- endif -%}
{%- endif -%}
```

- [ ] **Étape 2 : poser le badge sur l'image de chaque carte**

Dans `ch-carte-produit.liquid` et `ch-gamme.liquid`, le conteneur de l'image reçoit `position: relative;` et un appel `{%- render 'ch-badge-offre', product: product -%}` juste après la balise `img`.

- [ ] **Étape 3 : unifier le vocabulaire du bloc formules**

`ch-formules.liquid` ligne 198 affiche `Economie de {{ ... }} €`. Le remplacer par `ÉCONOMISEZ {{ ... }} €`, même casse et même pastille que partout ailleurs. Poser le minuteur dans l'en-tête du bloc, à droite face à `VOTRE FORMULE`.

Run: `grep -c "Economie de" .theme/$CH_THEME/snippets__ch-formules.liquid`
Expected: 0

- [ ] **Étape 4 : pousser et contrôler**

```bash
python3 pousser_sections.py --theme $CH_THEME --creer snippets/ch-badge-offre.liquid
python3 pousser_sections.py --theme $CH_THEME snippets/ch-carte-produit.liquid snippets/ch-gamme.liquid snippets/ch-formules.liquid
python3 verif_offres.py "<url d'apercu>"
```

- [ ] **Étape 5 : commit**

```bash
git add build-theme/.theme
git commit -m "feat(arbre-a-chat): pastille d'offre sur les cartes, vocabulaire unifie dans les formules"
```

---

## Lot B, visible immédiatement sur le site en ligne

> [!warning] Ce lot ne passe qu'au go explicite de Raji
> Prix, remises et métachamps sont communs à tous les thèmes. Un thème dupliqué n'isole rien de ce lot. Le retour arrière passe par `retour_offres.py` et le snapshot de la tâche 4.

### Tâche 10 : corriger les prix cassés

**Files:**
- Create: `build-theme/prix_marge.py`

Quatre prix à bouger, tous des corrections de marge, aucune décision commerciale :

| Produit | Aujourd'hui | Cible | × après | Raison |
|---|---|---|---|---|
| Griffoir vertical | 59,00 € | 64,90 € | 2,15 | vendu 29,50 € à -50 %, sous son coût de 30,23 € |
| Planche murale lot de 2 | 39,90 € | 59,90 € | 2,07 | ×1,38, la pire marge du catalogue |
| Arbre 184 cm | 169,00 € | 199,00 € | 2,40 | coût réel 82,74 €, pas 55,39 € |
| Herbe à chat | 9,90 € | 14,90 € | 5,75 | monnaie de cadeau, doit porter la valeur affichée |

- [ ] **Étape 1 : écrire le script, qui refuse d'écrire sans snapshot**
- [ ] **Étape 2 : lancer à blanc avec `--dry-run` et lire les quatre lignes**
- [ ] **Étape 3 : lancer pour de vrai, puis relire les prix par l'API**
- [ ] **Étape 4 : relancer `plancher.py` et vérifier qu'aucun produit ACTIVE n'est sous ×2**
- [ ] **Étape 5 : commit**

### Tâche 11 : poser l'horloge sur les quatre remises

- [ ] **Étape 1 : écrire `appliquer(offre, fin)` dans `offres.py`**, qui remplace les 4 remises avec un `endsAt` à minuit et écrit le métaobjet `ch_offre`
- [ ] **Étape 2 : écrire le test d'idempotence** : deux appels le même jour ne laissent qu'une remise par déclencheur
- [ ] **Étape 3 : lancer sur la journée en cours et vérifier par l'API que `endsAt` est posé**
- [ ] **Étape 4 : lancer `verif_offres.py` sur le thème dupliqué** : le minuteur doit apparaître et porter la même date que la remise
- [ ] **Étape 5 : programmer la rotation quotidienne** et vérifier le lendemain que l'offre a changé seule
- [ ] **Étape 6 : commit**

### Tâche 12 : publier le thème

- [ ] **Étape 1 : comparer la liste des fichiers** du thème dupliqué et de MAIN, un thème recopié perd les fichiers ajoutés après sa création
- [ ] **Étape 2 : lister les thèmes UNPUBLISHED récents** et prévenir leur propriétaire, une session parallèle peut écraser au moment de publier
- [ ] **Étape 3 : publier**, puis relancer `verif_offres.py` sur l'URL réelle du site
- [ ] **Étape 4 : commit et journal de session**

---

## Retour arrière

1. Republier le thème précédent, `Perf mobile 2026-09-22` (200453063039).
2. `python3 retour_offres.py snapshot-offres-2026-09-30.json` restaure les quatre remises sans date de fin et les prix d'avant.
3. Supprimer le métachamp `ch.offre_courante` par `metafieldsDelete`, jamais par une chaîne vide : `metafieldsSet` refuse une valeur vide.
