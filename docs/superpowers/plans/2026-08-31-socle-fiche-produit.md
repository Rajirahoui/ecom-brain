# Socle unique de fiche produit (arbre-a-chat) — plan d'exécution

> **Pour l'agent exécutant :** SOUS-SKILL REQUISE. Utiliser `superpowers:subagent-driven-development` (recommandé) ou `superpowers:executing-plans` pour dérouler ce plan tâche par tâche. Les étapes sont en cases à cocher (`- [ ]`).

**But :** une seule section Liquid, `ch-fiche-produit.liquid`, sert toutes les fiches produit sauf Le Massif, avec l'ordre de buybox du Massif et un contenu piloté par metafields, collection et description.

**Architecture :** la section est écrite à la main en recopiant bloc par bloc le markup du Massif (`sections/ch-fiche.liquid`), chaque valeur en dur remplacée par une variable Liquid. Chaque bloc porte un attribut `data-ch-bloc="<nom>"` qui sert d'ancre au vérificateur. Les cinq templates existants gardent leur nom et pointent tous sur la nouvelle section : aucune réaffectation de produit n'est nécessaire.

**Stack :** Shopify Liquid (thème Horizon), Admin API GraphQL 2025-07 via `build-theme/shopify.py`, push par `build-theme/push_sections.py` (`themeFilesUpsert`), Python 3 stdlib pour le vérificateur.

**Spec :** `docs/superpowers/specs/2026-08-31-socle-fiche-produit-design.md`

**Répertoire de travail :** `Niches/arbre-a-chat/build-theme/`. Tous les chemins relatifs partent de là sauf mention contraire.

## État au 2026-08-31 au soir

Exécuté hors séquence, en réparant le symptôme signalé par Raji (deux accordéons sur les fiches) :

- Task 10 partielle : `metafields_fiche.py --definitions --ecrire` a écrit les `fiche.*` sur les 20 produits.
- Task 11 faite : les 5 templates pointent sur `ch-fiche-produit`, `check_fiches.py` passe sur les 13 fiches ACTIVE.
- Amendement à la spec : les accordéons « Ce qu'il a, en détail » et « Ce que nous ne savons pas encore » sont retirés (règle Raji du 31/08) et remplacés par « Matières & entretien », piloté par `specs.matieres`. Écriture par `specs_fiche.py` et `specs_contenu.json`, tous deux créés.
- Task 12 non faite : les 4 sections de famille restent sur le thème comme filet de retour arrière.
- Filet : `build-theme/backup-live-2026-08-31-accordeons/` porte les 11 fichiers live d'avant bascule.

## Contraintes globales

- **Aucun tiret cadratin nulle part.** Ni dans le code, ni dans la copy, ni dans les commits.
- **Gate HALAL, veto absolu.** Zéro avis, zéro témoignage, zéro compteur, zéro prix barré, zéro fausse urgence ni fausse rareté, aucune femme et aucun visage d'homme sur les images. Un chiffre ne s'écrit que s'il est constaté ; une donnée fabricant non vérifiée sur pièce garde son astérisque.
- **Un bénéfice ne s'invente pas.** Il se dérive de la description existante, du relevé fournisseur ou des specs. Dans le doute, une ligne de moins.
- `sangle` ne se coche que si la sangle est réellement fournie. Au 31/08, seule la fiche du Massif la documente.
- Marché FR : français, prix TTC, `money_without_currency` suivi de ` €`.
- Le Massif (`sections/ch-fiche.liquid`, template `chatelier`) **ne doit pas être modifié** par ce plan. Il sert de référence en lecture seule.
- Boutique : `vzfbgt-k0.myshopify.com`. Le jeton Admin expire en 24 h : lancer `bash ../../../_Scripts/shopify_token.sh` avant toute session de travail.
- Le storefront est public et Le Massif est ACTIVE : tout push est visible immédiatement. Pousser la section avant de basculer les templates, jamais l'inverse.

## Structure des fichiers

| Fichier | Responsabilité |
|---|---|
| `sections/ch-fiche-produit.liquid` | **créé.** Socle unique : galerie, buybox, accordéons, sticky, CSS, JS, schema. Desktop et mobile. |
| `check_fiches.py` | **créé.** Vérificateur : lint statique de la section, contrôle du rendu live des pages ACTIVE. |
| `metafields_fiche.py` | **créé.** Crée les définitions de metafields `fiche.*` et écrit les valeurs par produit depuis `fiche_contenu.json`. |
| `fiche_contenu.json` | **créé.** Contenu par handle : bénéfices, offerts, formules, note de formule. Source de vérité de la copy. |
| `templates/product.ch-produit.json` | **modifié.** `"type"` passe à `ch-fiche-produit`. |
| `templates/product.ch-griffoir.json` | **modifié.** idem |
| `templates/product.ch-mural.json` | **modifié.** idem |
| `templates/product.ch-piece.json` | **modifié.** idem |
| `templates/product.ch-bundle.json` | **modifié.** idem |
| `sections/ch-fiche-bundle.liquid` | **supprimé** en fin de plan. |
| `sections/ch-fiche-griffoir.liquid` | **supprimé** en fin de plan. |
| `sections/ch-fiche-mural.liquid` | **supprimé** en fin de plan. |
| `sections/ch-fiche-piece.liquid` | **supprimé** en fin de plan. |
| `sections/ch-fiche.liquid` | **intouché.** Le Massif. |
| `sections/ch-fiche-socle.liquid` | **intouché.** Sections basses par collection. |

---

## Task 1 : Filet de sécurité

**Fichiers :**
- Créer : `backup-theme-2026-08-31/` (copie des sections et templates vivants)
- Créer : `baseline-2026-08-31.json` (empreinte du rendu live avant travaux)

- [ ] **Étape 1 : Renouveler le jeton Admin**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
bash _Scripts/shopify_token.sh
```

Attendu : `Token renouvele pour vzfbgt-k0.myshopify.com (24 h).`

- [ ] **Étape 2 : Sauvegarder les sections et templates**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
mkdir -p backup-theme-2026-08-31
cp sections/*.liquid backup-theme-2026-08-31/
cp templates/*.json backup-theme-2026-08-31/
ls backup-theme-2026-08-31 | wc -l
```

Attendu : au moins 24 fichiers.

- [ ] **Étape 3 : Empreinte du rendu live**

```bash
python3 - <<'PY'
import json, urllib.request
SHOP = "https://vzfbgt-k0.myshopify.com"
handles = json.load(urllib.request.urlopen(f"{SHOP}/products.json?limit=250"))["products"]
out = {}
for p in handles:
    h = p["handle"]
    html = urllib.request.urlopen(f"{SHOP}/products/{h}").read().decode("utf-8", "replace")
    out[h] = {"octets": len(html), "prix": [v["price"] for v in p["variants"]]}
    print(f"{h:50} {len(html):>8}")
json.dump(out, open("baseline-2026-08-31.json", "w"), ensure_ascii=False, indent=1)
PY
```

Attendu : 11 lignes, une par produit ACTIVE, et le fichier écrit.

- [ ] **Étape 4 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/backup-theme-2026-08-31" "Niches/arbre-a-chat/build-theme/baseline-2026-08-31.json"
git commit -m "chore(arbre-a-chat): sauvegarde theme et empreinte live avant socle de fiche"
```

---

## Task 2 : Le vérificateur, qui échoue aujourd'hui

**Fichiers :**
- Créer : `check_fiches.py`

**Interfaces :**
- Consomme : `shopify.gql` (helper existant), `~/.shopify-ecombrain.env`
- Produit : `python3 check_fiches.py [--lint] [--live]`, sortie 0 si tout passe, 1 sinon. Les tâches suivantes s'appuient dessus comme test de recette.

Le contrat vérifié est celui de la spec § 3. Les blocs obligatoires doivent apparaître dans l'ordre, côté desktop et côté mobile ; les blocs optionnels, quand ils sont présents, doivent être à leur place.

- [ ] **Étape 1 : Écrire le vérificateur**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificateur des fiches produit CHATELIERS.

  python3 check_fiches.py --lint    controle statique de sections/ch-fiche-produit.liquid
  python3 check_fiches.py --live    controle du rendu des pages produit ACTIVE
  python3 check_fiches.py           les deux

Sortie 0 si tout passe, 1 au premier echec.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
SECTION = RACINE / "sections" / "ch-fiche-produit.liquid"
SHOP = "https://vzfbgt-k0.myshopify.com"

# Ordre contractuel des blocs de buybox. Obligatoires en majuscules dans ORDRE,
# optionnels dans PLACE avec leur voisin de gauche et de droite.
ORDRE = ["titre", "prix", "benefices", "garantie", "bump", "achat", "livraison",
         "rassurances", "accordeons"]
PLACE = {"carton": ("benefices", "garantie"), "formules": ("garantie", "bump")}

GARANTIES = {
    "arbre": "Trente jours pour qu'il choisisse l'arbre",
    "mural": "Trente jours pour qu'il monte au mur",
    "griffoir": "Trente jours pour qu'il l'adopte",
    "piece": "Trente jours pour changer d'avis",
    "accessoire": "Trente jours pour changer d'avis",
}
FAMILLE_PAR_COLLECTION = {
    "arbres-a-chat": "arbre",
    "arbres-muraux": "mural",
    "griffoirs": "griffoir",
    "pieces-de-rechange": "piece",
    "accessoires": "accessoire",
}

echecs = []


def rate(produit, message):
    echecs.append(f"{produit} : {message}")
    print(f"  ECHEC  {produit} : {message}")


def zones(html):
    """Decoupe la page en zone desktop et zone mobile de la fiche."""
    d = html.find('data-ch-fiche="desk"')
    m = html.find('data-ch-fiche="mob"')
    f = html.find('data-ch-fin="fiche"')
    if d < 0 or m < 0 or f < 0:
        return None, None
    return html[d:m], html[m:f]


def blocs(zone):
    return re.findall(r'data-ch-bloc="([a-z-]+)"', zone)


def controle_ordre(produit, etiquette, suite):
    obligatoires = [b for b in suite if b in ORDRE]
    attendu = [b for b in ORDRE if b in obligatoires]
    if obligatoires != attendu:
        rate(produit, f"{etiquette} : ordre {obligatoires} au lieu de {attendu}")
        return
    manquants = [b for b in ORDRE if b not in obligatoires]
    if manquants:
        rate(produit, f"{etiquette} : blocs obligatoires absents {manquants}")
    for opt, (avant, apres) in PLACE.items():
        if opt not in suite:
            continue
        i = suite.index(opt)
        if avant in suite and suite.index(avant) > i:
            rate(produit, f"{etiquette} : {opt} avant {avant}")
        if apres in suite and suite.index(apres) < i:
            rate(produit, f"{etiquette} : {opt} apres {apres}")


def lint():
    print("LINT", SECTION.name)
    if not SECTION.exists():
        rate(SECTION.name, "section absente")
        return
    src = SECTION.read_text(encoding="utf-8")
    ouvrants = len(re.findall(r"<div\b", src))
    fermants = len(re.findall(r"</div>", src))
    if ouvrants != fermants:
        rate(SECTION.name, f"divs desequilibres : {ouvrants} ouvrants, {fermants} fermants")
    for ancre in ('data-ch-fiche="desk"', 'data-ch-fiche="mob"', 'data-ch-fin="fiche"'):
        if ancre not in src:
            rate(SECTION.name, f"ancre absente : {ancre}")
    for bloc in ORDRE + list(PLACE):
        if f'data-ch-bloc="{bloc}"' not in src:
            rate(SECTION.name, f"bloc absent de la source : {bloc}")
    m = re.search(r"\{% schema %\}(.*?)\{% endschema %\}", src, re.S)
    if not m:
        rate(SECTION.name, "schema absent")
    else:
        try:
            json.loads(m.group(1))
        except json.JSONDecodeError as e:
            rate(SECTION.name, f"schema illisible : {e}")
    if "ch-fiche.liquid" != SECTION.name and "58302018" in src:
        rate(SECTION.name, "identifiant de variante en dur, la section doit etre product-driven")
    print(f"  {ouvrants} divs ouvrants, {fermants} fermants")


def produits():
    q = """{ products(first: 50) {
      nodes { handle status
        collections(first: 8) { nodes { handle } }
        variants(first: 5) { nodes { id } }
        benefices: metafield(namespace: "fiche", key: "benefices") { value }
      } } }"""
    return gql(q)["data"]["products"]["nodes"]


def live():
    print("LIVE")
    for p in produits():
        if p["status"] != "ACTIVE":
            continue
        h = p["handle"]
        cols = [c["handle"] for c in p["collections"]["nodes"]]
        famille = next((FAMILLE_PAR_COLLECTION[c] for c in cols if c in FAMILLE_PAR_COLLECTION), "arbre")
        if h == "le-massif":
            continue  # garde sa propre section, hors contrat
        html = urllib.request.urlopen(f"{SHOP}/products/{h}").read().decode("utf-8", "replace")
        zd, zm = zones(html)
        if zd is None:
            rate(h, "ancres de fiche absentes de la page rendue")
            continue
        controle_ordre(h, "desktop", blocs(zd))
        controle_ordre(h, "mobile", blocs(zm))

        attendue = GARANTIES[famille]
        if attendue not in zd:
            rate(h, f"garantie de la famille {famille} absente")
        for f2, phrase in GARANTIES.items():
            if f2 != famille and phrase != attendue and phrase in zd:
                rate(h, f"copy de la famille {f2} presente alors que famille = {famille}")

        variantes = {v["id"].rsplit("/", 1)[-1] for v in p["variants"]["nodes"]}
        for bump in re.findall(r'class="ch-bump"[^>]*data-variant="(\d+)"', zd):
            if bump in variantes:
                rate(h, "le bump propose la variante du produit lui-meme")

        nb = zd.count('data-ch-benef')
        if not 3 <= nb <= 5:
            rate(h, f"{nb} benefices rendus, il en faut 3 a 5")
        print(f"  vu  {h:50} famille={famille} benefices={nb}")


def main():
    args = sys.argv[1:]
    if not args or "--lint" in args:
        lint()
    if not args or "--live" in args:
        live()
    if echecs:
        print(f"\n{len(echecs)} echec(s)")
        return 1
    print("\ntout passe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : Le lancer, il doit échouer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
python3 check_fiches.py --lint
```

Attendu : sortie 1, `ECHEC  ch-fiche-produit.liquid : section absente`.

```bash
python3 check_fiches.py --live
```

Attendu : sortie 1, une ligne `ancres de fiche absentes de la page rendue` par produit ACTIVE hors Le Massif.

- [ ] **Étape 3 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/check_fiches.py"
git commit -m "test(arbre-a-chat): verificateur d'ordre de buybox des fiches produit"
```

---

## Task 3 : Définitions de metafields et fichier de contenu

**Fichiers :**
- Créer : `metafields_fiche.py`
- Créer : `fiche_contenu.json` (structure seule à cette étape, remplie en Task 11)

**Interfaces :**
- Produit : `python3 metafields_fiche.py --definitions` crée les cinq définitions ; `python3 metafields_fiche.py --ecrire` pousse le contenu de `fiche_contenu.json` vers les produits.
- Les clés créées sont consommées par la section en Task 5, 6 et 7 : `fiche.benefices`, `fiche.offerts`, `fiche.formules`, `fiche.formule_reco`, `fiche.formule_note`.

- [ ] **Étape 1 : Écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Metafields de fiche produit : definitions et ecriture du contenu.

  python3 metafields_fiche.py --definitions   cree les 5 definitions fiche.*
  python3 metafields_fiche.py --ecrire        pousse fiche_contenu.json sur les produits
  python3 metafields_fiche.py --lire          relit ce qui est en place, produit par produit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = RACINE / "fiche_contenu.json"

DEFINITIONS = [
    ("benefices", "Benefices", "multi_line_text_field",
     "Trois a cinq lignes, format « Promesse : preuve ». Rendu en gras puis texte."),
    ("offerts", "Offerts dans le carton", "list.single_line_text_field",
     "Cles parmi sangle, guide, jouet."),
    ("formules", "Formules proposees", "list.product_reference",
     "Les bundles proposes sur cette fiche. Le produit lui-meme est toujours la premiere formule."),
    ("formule_reco", "Formule recommandee", "product_reference",
     "Celle qui porte le badge NOTRE RECOMMANDATION."),
    ("formule_note", "Note sous les formules", "single_line_text_field",
     "Ligne grise sous le selecteur. Optionnelle."),
]

M_DEF = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { field message code }
  }
}"""

M_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) {
    metafields { key namespace }
    userErrors { field message }
  }
}"""


def definitions():
    for key, nom, typ, desc in DEFINITIONS:
        r = gql(M_DEF, {"d": {"name": nom, "namespace": "fiche", "key": key,
                              "description": desc, "type": typ, "ownerType": "PRODUCT"}})
        d = r["data"]["metafieldDefinitionCreate"]
        errs = [e for e in d["userErrors"] if e.get("code") != "TAKEN"]
        if errs:
            print(f"  ERREUR {key} : {errs}")
        else:
            print(f"  ok {key}")


def ids_par_handle():
    q = """{ products(first: 50) { nodes { id handle } } }"""
    return {n["handle"]: n["id"] for n in gql(q)["data"]["products"]["nodes"]}


def ecrire():
    contenu = json.loads(CONTENU.read_text(encoding="utf-8"))
    ids = ids_par_handle()
    lot = []
    for handle, champs in contenu.items():
        if handle not in ids:
            print(f"  INCONNU {handle}")
            continue
        oid = ids[handle]
        if champs.get("benefices"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "benefices",
                        "type": "multi_line_text_field", "value": "\n".join(champs["benefices"])})
        if champs.get("offerts"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "offerts",
                        "type": "list.single_line_text_field", "value": json.dumps(champs["offerts"])})
        if champs.get("formules"):
            refs = [ids[h] for h in champs["formules"] if h in ids]
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "formules",
                        "type": "list.product_reference", "value": json.dumps(refs)})
        if champs.get("formule_reco") and champs["formule_reco"] in ids:
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "formule_reco",
                        "type": "product_reference", "value": ids[champs["formule_reco"]]})
        if champs.get("formule_note"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "formule_note",
                        "type": "single_line_text_field", "value": champs["formule_note"]})
    for i in range(0, len(lot), 25):
        r = gql(M_SET, {"m": lot[i:i + 25]})
        d = r["data"]["metafieldsSet"]
        if d["userErrors"]:
            print(f"  ERREURS {d['userErrors']}")
        print(f"  {len(d['metafields'])} metafield(s) ecrit(s)")


def lire():
    q = """{ products(first: 50) { nodes { handle status
      metafields(first: 10, namespace: "fiche") { nodes { key value } } } } }"""
    for n in gql(q)["data"]["products"]["nodes"]:
        mf = {m["key"]: m["value"] for m in n["metafields"]["nodes"]}
        print(f"{n['handle'][:44]:45} {n['status']:7} {sorted(mf)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--definitions" in a:
        definitions()
    if "--ecrire" in a:
        ecrire()
    if "--lire" in a or not a:
        lire()
```

- [ ] **Étape 2 : Amorcer le fichier de contenu**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
echo '{}' > fiche_contenu.json
```

- [ ] **Étape 3 : Créer les définitions**

```bash
python3 metafields_fiche.py --definitions
```

Attendu : cinq lignes `ok`. Relancer une seconde fois doit redonner cinq `ok` (le code `TAKEN` est ignoré), pas d'erreur.

- [ ] **Étape 4 : Vérifier côté API**

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
q = '{ metafieldDefinitions(first: 20, ownerType: PRODUCT, namespace: "fiche") { nodes { key type { name } } } }'
for n in gql(q)["data"]["metafieldDefinitions"]["nodes"]:
    print(n["key"], n["type"]["name"])
PY
```

Attendu : les cinq clés avec les types de la spec § 4.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/metafields_fiche.py" "Niches/arbre-a-chat/build-theme/fiche_contenu.json"
git commit -m "feat(arbre-a-chat): definitions de metafields fiche.* et outil d'ecriture"
```

---

## Task 4 : Squelette de la section, entête Liquid et galerie

**Fichiers :**
- Créer : `sections/ch-fiche-produit.liquid`
- Lire : `sections/ch-fiche.liquid` (lignes 13 à 64 pour la galerie desktop, 521 à 560 pour la galerie mobile), `sections/ch-fiche-bundle.liquid` (lignes 29 à 44 et 167 à 181 pour les galeries product-driven déjà écrites)

**Interfaces :**
- Produit : les variables `variant`, `imgs`, `famille`, `fil_url`, `fil_nom`, `gar_titre`, `gar_texte`, `bump_vers`, `seul_label`, `desc_intro_html`, `desc_detail`, `desc_note`, consommées par toutes les tâches suivantes.
- Produit : les ancres `data-ch-fiche="desk"`, `data-ch-fiche="mob"`, `data-ch-fin="fiche"` consommées par `check_fiches.py`.

- [ ] **Étape 1 : Écrire l'entête et les deux wrappers**

Créer `sections/ch-fiche-produit.liquid` avec exactement ceci :

```liquid
{% comment %} CHATELIERS — socle unique de fiche produit. Ordre de buybox calque sur Le Massif (ch-fiche.liquid), qui garde sa propre section. Ce qui change d'un produit a l'autre vient des metafields fiche.*, de la collection et de la description. Ne jamais dupliquer cette section : la parametrer. {% endcomment %}
{% assign variant = product.selected_or_first_available_variant %}
{% assign imgs = product.media | where: 'media_type', 'image' %}
{% assign herbe = all_products['herbe-a-chat-sechee'] %}
{% assign herbe_v = herbe.selected_or_first_available_variant %}
{% assign jouet = all_products['jouet-a-macher-a-lherbe-a-chat'] %}
{% assign jouet_v = jouet.selected_or_first_available_variant %}
{% assign dims = product.metafields.specs.dimensions %}

{%- comment -%} Chapo : premier paragraphe, HTML conserve pour garder le gras d'attaque. {%- endcomment -%}
{% assign desc_intro_html = product.description | split: '</p>' | first | append: '</p>' %}
{% assign desc_reste = product.description | remove_first: desc_intro_html %}
{% assign parts = desc_reste | split: '<h3>Ce que nous ne savons pas' %}
{% assign desc_detail = parts[0] %}
{% assign desc_note = '' %}
{% if parts.size > 1 %}{% assign desc_note = parts[1] | split: '</h3>' | last %}{% endif %}

{%- comment -%} Famille, deduite de la collection. Elle porte le fil d'ariane, la garantie et la copy du bump. {%- endcomment -%}
{% assign famille = 'arbre' %}
{% for c in product.collections %}
  {% case c.handle %}
    {% when 'arbres-a-chat' %}{% assign famille = 'arbre' %}
    {% when 'arbres-muraux' %}{% assign famille = 'mural' %}
    {% when 'griffoirs' %}{% assign famille = 'griffoir' %}
    {% when 'pieces-de-rechange' %}{% assign famille = 'piece' %}
    {% when 'accessoires' %}{% assign famille = 'accessoire' %}
  {% endcase %}
{% endfor %}
{% case famille %}
  {% when 'arbre' %}
    {% assign fil_url = '/collections/arbres-a-chat' %}{% assign fil_nom = 'Arbres à chat' %}
    {% assign gar_titre = "Il ne l'adopte pas ? On le reprend, port compris." %}
    {% assign gar_texte = "Trente jours pour qu'il choisisse l'arbre. S'il préfère le canapé, on organise le retour et on rembourse. Le transport est pour nous.*" %}
    {% assign bump_vers = "l'arbre" %}{% assign seul_label = "L'arbre seul" %}
  {% when 'mural' %}
    {% assign fil_url = '/collections/arbres-muraux' %}{% assign fil_nom = 'Arbres muraux' %}
    {% assign gar_titre = "Il ne l'adopte pas ? On le reprend, port compris." %}
    {% assign gar_texte = "Trente jours pour qu'il monte au mur. Sinon on organise le retour et on rembourse. Le transport est pour nous.*" %}
    {% assign bump_vers = "le parcours" %}{% assign seul_label = "Le parcours seul" %}
  {% when 'griffoir' %}
    {% assign fil_url = '/collections/griffoirs' %}{% assign fil_nom = 'Griffoirs' %}
    {% assign gar_titre = "Il ne s'en sert pas ? On le reprend, port compris." %}
    {% assign gar_texte = "Trente jours pour qu'il l'adopte. Sinon, on organise le retour et on rembourse. Le transport est pour nous.*" %}
    {% assign bump_vers = "le griffoir" %}{% assign seul_label = "À l'unité" %}
  {% when 'piece' %}
    {% assign fil_url = '/collections/pieces-de-rechange' %}{% assign fil_nom = 'Pièces de rechange' %}
    {% assign gar_titre = "Pas la bonne pièce ? On la reprend, port compris." %}
    {% assign gar_texte = "Trente jours pour changer d'avis. On organise le retour et on rembourse. Le transport est pour nous.*" %}
    {% assign bump_vers = "le sisal neuf" %}{% assign seul_label = "À l'unité" %}
  {% when 'accessoire' %}
    {% assign fil_url = '/collections/accessoires' %}{% assign fil_nom = 'Accessoires' %}
    {% assign gar_titre = "Il n'y touche pas ? On le reprend, port compris." %}
    {% assign gar_texte = "Trente jours pour changer d'avis. On organise le retour et on rembourse. Le transport est pour nous.*" %}
    {% assign bump_vers = "son coin" %}{% assign seul_label = "À l'unité" %}
{% endcase %}

<div class="ch-root">

<div class="ch-desk" data-ch-fiche="desk">
<div style="background: #FDFBF7;">
  <div style="max-width: 1280px; margin: 0 auto; padding: 22px 32px 0 32px; font-size: 13px; color: #8A7860;">
    <a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/&nbsp;&nbsp;<a href="{{ fil_url }}" style="color: inherit;">{{ fil_nom }}</a>&nbsp;&nbsp;/&nbsp;&nbsp;<span style="color: #2B1F14;">{{ product.title | escape }}</span>
  </div>

  <div style="max-width: 1280px; margin: 0 auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 56px; padding: 24px 32px 72px 32px;">
    <!-- GALERIE DESKTOP : etape 2 -->
    <!-- BUYBOX DESKTOP : taches 5 a 9 -->
  </div>
</div>
</div>

<div class="ch-mob" data-ch-fiche="mob">
<div style="background: #FDFBF7;">
  <div style="padding: 14px 16px 10px 16px; font-size: 13px; color: #8A7860;">
    <a href="/" style="color: inherit;">Accueil</a>&nbsp;/&nbsp;<a href="{{ fil_url }}" style="color: inherit;">{{ fil_nom }}</a>&nbsp;/&nbsp;<span style="color: #2B1F14; font-weight: 600;">{{ product.title | escape }}</span>
  </div>
  <!-- GALERIE MOBILE : etape 3 -->
  <!-- BUYBOX MOBILE : taches 5 a 9 -->
</div>
</div>

<div data-ch-fin="fiche"></div>
</div>

{% schema %}
{ "name": "CH Fiche Produit", "settings": [], "presets": [{ "name": "CH Fiche Produit" }] }
{% endschema %}
```

- [ ] **Étape 2 : Poser la galerie desktop**

Remplacer le commentaire `<!-- GALERIE DESKTOP : etape 2 -->` par le bloc galerie de `sections/ch-fiche-bundle.liquid` lignes 29 à 44 (une grande image puis grille de deux colonnes, déjà product-driven, avec repli « Photos en cours de constat »). L'extraire pour ne pas le retaper :

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
sed -n '29,44p' sections/ch-fiche-bundle.liquid > /tmp/galerie_desk.txt
cat /tmp/galerie_desk.txt
```

Coller le contenu à la place du commentaire.

- [ ] **Étape 3 : Poser la galerie mobile, rail plus vignettes**

Remplacer `<!-- GALERIE MOBILE : etape 3 -->` par le rail de `sections/ch-fiche-bundle.liquid` lignes 167 à 181, **suivi du rail de vignettes** que seul Le Massif possède aujourd'hui, rendu product-driven :

```liquid
  {% if imgs.size > 1 %}
  <div style="padding: 0 16px 4px 16px; display: flex; gap: 8px; overflow-x: auto; align-items: center;">
    {% for media in imgs %}
    <img data-ch-thumb data-idx="{{ forloop.index }}" src="{{ media | image_url: width: 160 }}" alt="{{ media.alt | default: product.title | escape }}" loading="lazy" style="width: 56px; height: 56px; flex-shrink: 0; object-fit: cover; border-radius: 8px; cursor: pointer; border: 2px solid {% if forloop.first %}#B4532A{% else %}transparent{% endif %};">
    {% endfor %}
  </div>
  {% endif %}
```

- [ ] **Étape 4 : Lint**

```bash
python3 check_fiches.py --lint
```

Attendu : sortie 1, mais **plus aucune erreur de div ni d'ancre** ; il ne doit rester que des `bloc absent de la source` pour les onze blocs de buybox.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid"
git commit -m "feat(arbre-a-chat): socle de fiche produit, entete famille et galeries"
```

---

## Task 5 : Titre, chapô, prix, bénéfices

**Fichiers :**
- Modifier : `sections/ch-fiche-produit.liquid` (les deux emplacements `<!-- BUYBOX ... -->`)
- Lire : `sections/ch-fiche.liquid` lignes 67 à 96 (desktop), 561 à 593 (mobile)

**Interfaces :**
- Consomme : `famille`, `desc_intro_html`, `variant` (Task 4), `fiche.benefices` (Task 3)
- Produit : les blocs `data-ch-bloc="titre"`, `"prix"`, `"benefices"` et les lignes `data-ch-benef`, consommés par `check_fiches.py`.

- [ ] **Étape 1 : Ouvrir la buybox desktop et poser titre, chapô, prix**

Remplacer `<!-- BUYBOX DESKTOP : taches 5 a 9 -->` par :

```liquid
    <div style="display: flex; flex-direction: column; gap: 22px;">
      <h1 data-ch-bloc="titre" style="font-family: 'Young Serif', Georgia, serif; font-size: 42px; line-height: 1.08; color: #2B1F14; margin: 0;">{{ product.title | escape }}</h1>

      <div class="ch-chapo" style="font-size: 15px; line-height: 1.6; color: #5C4B3A;">{{ desc_intro_html }}</div>

      <div data-ch-bloc="prix" style="display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap;">
        <span style="font-family: 'Young Serif', Georgia, serif; font-size: 34px; color: #2B1F14;">{{ variant.price | money_without_currency }} €</span>
        <span style="font-size: 14px; color: #8A7860;">TTC · livraison offerte</span>
      </div>

      <!-- BENEFICES DESKTOP -->
      <!-- CARTON DESKTOP -->
      <!-- GARANTIE DESKTOP -->
      <!-- FORMULES DESKTOP -->
      <!-- BUMP ET ACHAT DESKTOP -->
      <!-- LIVRAISON DESKTOP -->
      <!-- RASSURANCES DESKTOP -->
      <!-- ACCORDEONS DESKTOP -->
    </div>
```

- [ ] **Étape 2 : Poser les bénéfices desktop**

Remplacer `<!-- BENEFICES DESKTOP -->` par :

```liquid
      {%- assign benefs = product.metafields.fiche.benefices.value | newline_to_br | split: '<br />' -%}
      {%- if benefs.size > 0 -%}
      <div data-ch-bloc="benefices" style="display: flex; flex-direction: column; gap: 12px;">
        {%- for b in benefs -%}
        {%- assign bt = b | strip -%}
        {%- if bt != blank -%}
        {%- assign duo = bt | split: ' : ' -%}
        <div data-ch-benef style="display: flex; align-items: flex-start; gap: 10px; font-size: 15px; line-height: 1.5;"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0; margin-top: 3px;"><path d="M4 12.5l5 5L20 6.5"></path></svg><span>{%- if duo.size > 1 -%}<strong>{{ duo[0] }}</strong> : {{ bt | remove_first: duo[0] | remove_first: ' : ' }}{%- else -%}{{ bt }}{%- endif -%}</span></div>
        {%- endif -%}
        {%- endfor -%}
      </div>
      {%- endif -%}
```

- [ ] **Étape 3 : Ouvrir la buybox mobile et poser les trois mêmes blocs**

Remplacer `<!-- BUYBOX MOBILE : taches 5 a 9 -->` par le même enchaînement, aux tailles mobiles du Massif (`sections/ch-fiche.liquid` lignes 561 à 593) : conteneur `padding: 22px 16px 40px 16px; display: flex; flex-direction: column; gap: 20px;`, titre en `div role="heading" aria-level="1"` à `font-size: 34px` (le `<h1>` du desktop reste le seul H1 de la page), chapô à `font-size: 16px`, prix à `font-size: 36px`, lignes de bénéfices à `font-size: 15.5px`. Les attributs `data-ch-bloc` et `data-ch-benef` sont identiques.

- [ ] **Étape 4 : Lint**

```bash
python3 check_fiches.py --lint
```

Attendu : sortie 1, divs équilibrés, et `titre`, `prix`, `benefices` ne figurent plus dans les blocs absents.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid"
git commit -m "feat(arbre-a-chat): titre, chapo, prix et benefices du socle de fiche"
```

---

## Task 6 : Dans le carton, et garantie par famille

**Fichiers :**
- Modifier : `sections/ch-fiche-produit.liquid`
- Lire : `sections/ch-fiche.liquid` lignes 99 à 126 (desktop), 594 à 624 (mobile)

**Interfaces :**
- Consomme : `fiche.offerts` (Task 3), `gar_titre`, `gar_texte`, `jouet_v` (Task 4)
- Produit : `data-ch-bloc="carton"` et `data-ch-bloc="garantie"`

Attention en lisant le Massif : le bloc garantie **ouvre sur la même ligne** que la fermeture du bloc carton (ligne 118). Les séparer proprement.

- [ ] **Étape 1 : Poser le bloc carton desktop**

Remplacer `<!-- CARTON DESKTOP -->` par :

```liquid
      {%- assign offerts = product.metafields.fiche.offerts.value -%}
      {%- if offerts != blank and offerts.size > 0 -%}
      <div data-ch-bloc="carton" style="display: flex; flex-direction: column;">
        <div style="font-size: 13px; font-weight: 700; letter-spacing: 0.08em; color: #8A7860; padding-bottom: 4px;">DANS LE CARTON, SANS SUPPLÉMENT</div>
        {%- for o in offerts -%}
        {%- case o -%}
        {%- when 'sangle' -%}
        <div style="display: flex; align-items: center; gap: 11px; padding: 10px 0; border-bottom: 1px solid #E2D7C3;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;"><path d="M4 4h16v16H4z"></path><path d="M4 10h16"></path><path d="M12 10v10"></path></svg>
          <div style="display: flex; flex-direction: column; gap: 1px; flex-grow: 1;">
            <span style="font-size: 14px; font-weight: 600;">Sangle de fixation murale</span>
            <span style="font-size: 12.5px; color: #8A7860;">Fournie ; nécessaire au-delà de 144 cm de hauteur*</span>
          </div>
          <span style="background: #E8F3EA; color: #2B7A3F; font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; padding: 3px 8px; border-radius: 999px; white-space: nowrap;">OFFERT</span>
        </div>
        {%- when 'guide' -%}
        <a href="/pages/guide-7-premiers-jours" style="color: inherit;"><div style="display: flex; align-items: center; gap: 11px; padding: 10px 0; border-bottom: 1px solid #E2D7C3;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"></path><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H19v3H6.5"></path></svg>
          <div style="display: flex; flex-direction: column; gap: 1px; flex-grow: 1;">
            <span style="font-size: 14px; font-weight: 600;">Guide « Les 7 premiers jours »</span>
            <span style="font-size: 12.5px; color: #8A7860;">Pour qu'il soit adopté, pas ignoré</span>
          </div>
          <span style="background: #E8F3EA; color: #2B7A3F; font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; padding: 3px 8px; border-radius: 999px; white-space: nowrap;">OFFERT</span>
        </div></a>
        {%- when 'jouet' -%}
        {%- if jouet_v and jouet_v.available -%}
        <div style="display: flex; align-items: center; gap: 11px; padding: 10px 0; border-bottom: 1px solid #E2D7C3;">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;"><circle cx="12" cy="12" r="8"></circle><path d="M9 10h.01"></path><path d="M15 10h.01"></path><path d="M9.5 14.5a3.5 3.5 0 0 0 5 0"></path></svg>
          <div style="display: flex; flex-direction: column; gap: 1px; flex-grow: 1;">
            <span style="font-size: 14px; font-weight: 600;"><a href="{{ jouet.url }}" style="color: inherit;">{{ jouet.title | escape }}</a></span>
            <span style="font-size: 12.5px; color: #8A7860;">Offert pour toute commande</span>
          </div>
          <span style="background: #E8F3EA; color: #2B7A3F; font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; padding: 3px 8px; border-radius: 999px; white-space: nowrap;">OFFERT</span>
        </div>
        {%- endif -%}
        {%- endcase -%}
        {%- endfor -%}
      </div>
      {%- endif -%}
```

- [ ] **Étape 2 : Poser la garantie desktop**

Remplacer `<!-- GARANTIE DESKTOP -->` par :

```liquid
      <div data-ch-bloc="garantie" style="border: 1.5px solid #B4532A; background: #FFF6EE; border-radius: 12px; padding: 16px 18px; display: flex; gap: 14px; align-items: flex-start;">
        <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"></path><path d="M9 12l2 2 4-4"></path></svg>
        <div style="display: flex; flex-direction: column; gap: 5px;">
          <div style="font-size: 15px; font-weight: 700; line-height: 1.35;">{{ gar_titre }}</div>
          <div style="font-size: 13.5px; line-height: 1.55; color: #5C4B3A;">{{ gar_texte }}</div>
        </div>
      </div>
```

- [ ] **Étape 3 : Répliquer les deux blocs côté mobile**

Mêmes blocs aux emplacements mobiles, avec les tailles du Massif lignes 594 à 624 : titre de garantie à `font-size: 16px`, texte à `font-size: 14px`, lignes de carton à `padding: 12px 0`. Les `data-ch-bloc` sont identiques.

- [ ] **Étape 4 : Lint**

```bash
python3 check_fiches.py --lint
```

Attendu : sortie 1, divs équilibrés, `carton` et `garantie` présents.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid"
git commit -m "feat(arbre-a-chat): bloc offerts pilote par metafield et garantie par famille"
```

---

## Task 7 : Sélecteur de formule

**Fichiers :**
- Modifier : `sections/ch-fiche-produit.liquid`
- Lire : `sections/ch-fiche.liquid` lignes 128 à 171 (desktop), 625 à 667 (mobile)

**Interfaces :**
- Consomme : `fiche.formules`, `fiche.formule_reco`, `fiche.formule_note` (Task 3), `seul_label` (Task 4)
- Produit : `data-ch-bloc="formules"`, les lignes `data-ch-var` et `data-ch-prix` que le JS de la Task 9 câble.

Deux sources possibles, dans cet ordre de priorité : les **variantes réelles** si le produit en a plus d'une (cas des lots de pièces), sinon les **bundles** référencés par le metafield. Un bundle en DRAFT n'est pas publié : la référence produit revient nulle côté storefront et la ligne ne se rend pas. C'est voulu : plus de ligne inerte, donc plus besoin du tableau `LIVE` du Massif.

- [ ] **Étape 1 : Poser le bloc formules desktop**

Remplacer `<!-- FORMULES DESKTOP -->` par :

```liquid
      {%- assign formules = product.metafields.fiche.formules.value -%}
      {%- assign reco = product.metafields.fiche.formule_reco.value -%}
      {%- if product.variants.size > 1 -%}
      <div data-ch-bloc="formules" style="display: flex; flex-direction: column; gap: 10px;">
        <div style="font-size: 13px; font-weight: 700; letter-spacing: 0.08em; color: #8A7860;">VOTRE FORMULE</div>
        {%- for v in product.variants -%}
        <div data-ch-var="{{ v.id }}" data-ch-prix="{{ v.price | money_without_currency }} €" style="border: 1px solid #E2D7C3; background: #FDFBF7; border-radius: 12px; padding: 13px 16px; display: flex; align-items: center; gap: 12px;">
          <div class="ch-dot" style="width: 18px; height: 18px; border-radius: 50%; border: {% if forloop.first %}6px solid #B4532A{% else %}2px solid #C9B99F{% endif %}; background: #FDFBF7; flex-shrink: 0;"></div>
          <div style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;"><div style="font-size: 14.5px; font-weight: 700;">{{ v.title | escape }}</div></div>
          <span style="font-size: 16px; font-weight: 700; white-space: nowrap;">{{ v.price | money_without_currency }} €</span>
        </div>
        {%- endfor -%}
      </div>
      {%- elsif formules != blank and formules.size > 0 -%}
      <div data-ch-bloc="formules" style="display: flex; flex-direction: column; gap: 10px;">
        <div style="font-size: 13px; font-weight: 700; letter-spacing: 0.08em; color: #8A7860;">VOTRE FORMULE</div>
        <div data-ch-var="{{ variant.id }}" data-ch-prix="{{ variant.price | money_without_currency }} €" style="border: 1px solid #E2D7C3; background: #FDFBF7; border-radius: 12px; padding: 13px 16px; display: flex; align-items: center; gap: 12px;">
          <div class="ch-dot" style="width: 18px; height: 18px; border-radius: 50%; border: 6px solid #B4532A; background: #FDFBF7; flex-shrink: 0;"></div>
          <div style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;"><div style="font-size: 14.5px; font-weight: 700;">{{ seul_label }}</div></div>
          <span style="font-size: 16px; font-weight: 700; white-space: nowrap;">{{ variant.price | money_without_currency }} €</span>
        </div>
        {%- for f in formules -%}
        {%- assign fv = f.selected_or_first_available_variant -%}
        {%- if fv and fv.available -%}
        {%- assign est_reco = false -%}{%- if reco and reco.handle == f.handle -%}{%- assign est_reco = true -%}{%- endif -%}
        {%- assign soustitre = f.description | split: '</p>' | first | strip_html | truncate: 92 -%}
        <div data-ch-var="{{ fv.id }}" data-ch-prix="{{ fv.price | money_without_currency }} €" {% if est_reco %}data-ch-reco{% endif %} style="border: {% if est_reco %}2px solid #B4532A{% else %}1px solid #E2D7C3{% endif %}; background: {% if est_reco %}#FFF9F1{% else %}#FDFBF7{% endif %}; border-radius: 12px; padding: {% if est_reco %}17px 16px{% else %}13px 16px{% endif %}; display: flex; align-items: center; gap: 12px;{% if est_reco %} box-shadow: 0 4px 18px rgba(180,83,42,0.14); position: relative;{% endif %}">
          {%- if est_reco -%}<div style="position: absolute; top: -10px; left: 16px; background: #B4532A; color: #FDFBF7; font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; padding: 3px 10px; border-radius: 999px;">NOTRE RECOMMANDATION</div>{%- endif -%}
          <div class="ch-dot" style="width: 18px; height: 18px; border-radius: 50%; border: 2px solid #C9B99F; background: #FDFBF7; flex-shrink: 0;"></div>
          <div style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;">
            <div style="font-size: {% if est_reco %}15.5px{% else %}14.5px{% endif %}; font-weight: 700;">{{ f.title | escape }}</div>
            {%- if soustitre != blank -%}<div style="font-size: 12.5px; color: #5C4B3A;">{{ soustitre }}</div>{%- endif -%}
          </div>
          <span style="font-size: {% if est_reco %}17px{% else %}16px{% endif %}; font-weight: 700; {% if est_reco %}color: #B4532A; {% endif %}white-space: nowrap;">{{ fv.price | money_without_currency }} €</span>
        </div>
        {%- endif -%}
        {%- endfor -%}
        {%- if product.metafields.fiche.formule_note.value != blank -%}
        <div style="font-size: 11.5px; color: #A89678;">{{ product.metafields.fiche.formule_note.value }}</div>
        {%- endif -%}
      </div>
      {%- endif -%}
```

- [ ] **Étape 2 : Répliquer côté mobile**

Même bloc à l'emplacement mobile, tailles du Massif lignes 625 à 667 : pastilles à 20 px, `padding: 15px 14px` et `20px 14px 15px 14px` pour la reco, prix à 17 px et 18 px.

- [ ] **Étape 3 : Lint**

```bash
python3 check_fiches.py --lint
```

Attendu : sortie 1, divs équilibrés, `formules` présent, et **aucune erreur `identifiant de variante en dur`**.

- [ ] **Étape 4 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid"
git commit -m "feat(arbre-a-chat): selecteur de formule pilote par variantes ou metafield"
```

---

## Task 8 : Bump, achat, livraison, rassurances

**Fichiers :**
- Modifier : `sections/ch-fiche-produit.liquid`
- Lire : `sections/ch-fiche.liquid` lignes 173 à 211 (desktop), 668 à 710 (mobile)

**Interfaces :**
- Consomme : `herbe_v`, `bump_vers` (Task 4)
- Produit : `data-ch-bloc="bump"`, `"achat"`, `"livraison"`, `"rassurances"`, plus les classes `ch-add-form`, `ch-var-input`, `ch-bump`, `ch-cta-prix`, `ch-pay-icon` que le JS de la Task 9 câble.

Le bump ne se propose **jamais sur la page de l'herbe à chat elle-même** : c'est le bug constaté en live.

- [ ] **Étape 1 : Poser le bump et l'achat desktop**

Remplacer `<!-- BUMP ET ACHAT DESKTOP -->` par :

```liquid
      <form method="post" action="/cart/add" class="ch-add-form" style="margin:0; display: flex; flex-direction: column; gap: 12px;">
        <input type="hidden" name="id" class="ch-var-input" value="{{ variant.id }}">
        {%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}
        <label data-ch-bloc="bump" style="border: 1px dashed #C9B99F; border-radius: 12px; padding: 12px 16px; display: flex; align-items: center; gap: 12px; background: #F5EFE6; cursor: pointer;">
          <input type="checkbox" class="ch-bump" data-variant="{{ herbe_v.id }}" style="width: 18px; height: 18px; accent-color: #B4532A; flex-shrink: 0; margin: 0;">
          <span style="display: flex; flex-direction: column; gap: 1px; flex-grow: 1;">
            <span style="font-size: 13.5px; font-weight: 600;">Ajouter l'herbe à chat séchée</span>
            <span style="font-size: 12px; color: #8A7860;">Pour guider votre chat vers {{ bump_vers }} les premiers jours</span>
          </span>
          <span style="font-size: 14px; font-weight: 700; white-space: nowrap;">{{ herbe_v.price | money_without_currency }} €</span>
        </label>
        {%- endif -%}
        <button data-ch-bloc="achat" type="submit" {% unless variant.available %}disabled{% endunless %} style="width:100%; border:0; cursor:pointer; background: #B4532A; color: #FDFBF7; text-align: center; padding: 17px 24px; border-radius: 12px; font-size: 16px; font-weight: 600; letter-spacing: 0.02em; font-family: inherit;">{% if variant.available %}Ajouter au panier · <span class="ch-cta-prix">{{ variant.price | money_without_currency }} €</span>{% else %}Indisponible pour le moment{% endif %}</button>
        <div style="display: flex; justify-content: center; align-items: center; gap: 8px; flex-wrap: wrap;">{% assign ch_pay = shop.enabled_payment_types %}{% if ch_pay.size == 0 %}{% assign ch_pay = 'visa,master,apple_pay,google_pay,paypal,shopify_pay' | split: ',' %}{% endif %}{% for ch_pt in ch_pay %}<img src="{{ ch_pt | payment_type_img_url }}" alt="{{ ch_pt | replace: '_', ' ' | capitalize }}" class="ch-pay-icon" loading="lazy" width="38" height="24">{% endfor %}</div>
      </form>
```

Le vérificateur exige le bloc `bump` : sur la page de l'herbe à chat il sera absent côté rendu. Ajouter la tolérance dans `check_fiches.py` en déplaçant `"bump"` de `ORDRE` vers `PLACE` avec `("garantie", "achat")` comme voisins, puis relancer le lint.

- [ ] **Étape 2 : Poser livraison et rassurances desktop**

Remplacer `<!-- LIVRAISON DESKTOP -->` et `<!-- RASSURANCES DESKTOP -->` par les blocs du Massif lignes 190 à 211, à l'identique, en ajoutant `data-ch-bloc="livraison"` sur le conteneur du premier et `data-ch-bloc="rassurances"` sur la grille du second. Extraction :

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
sed -n '190,211p' sections/ch-fiche.liquid
```

- [ ] **Étape 3 : Répliquer les quatre blocs côté mobile**

Tailles du Massif lignes 668 à 710. Sur mobile les rassurances sont en colonne, pas en grille de trois.

- [ ] **Étape 4 : Lint**

```bash
python3 check_fiches.py --lint
```

Attendu : sortie 1, il ne reste que `accordeons` dans les blocs absents.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid" "Niches/arbre-a-chat/build-theme/check_fiches.py"
git commit -m "feat(arbre-a-chat): bump garde-fou, achat, livraison et rassurances du socle"
```

---

## Task 9 : Accordéons, sticky mobile, CSS et JS

**Fichiers :**
- Modifier : `sections/ch-fiche-produit.liquid`
- Lire : `sections/ch-fiche.liquid` lignes 213 à 230 et 1001 à 1012, `sections/ch-fiche-griffoir.liquid` lignes 355 à 396 (JS de sélection de formule et de bump, déjà product-driven)

**Interfaces :**
- Consomme : `dims`, `desc_detail`, `desc_note` (Task 4), les classes posées en Task 7 et 8
- Produit : `data-ch-bloc="accordeons"`, la fiche complète et vérifiable.

C'est ici que « ce que nous ne savons pas encore » quitte la buybox pour devenir un accordéon.

- [ ] **Étape 1 : Poser les accordéons desktop**

Remplacer `<!-- ACCORDEONS DESKTOP -->` par :

```liquid
      <div data-ch-bloc="accordeons" style="display: flex; flex-direction: column; border-top: 1px solid #E2D7C3;">
        {%- if dims != blank -%}
        <details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Dimensions annoncées par le fabricant</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary><div style="font-size: 15px; line-height: 1.65; color: #5C4B3A; padding-top: 10px;">{{ dims }}</div></details>
        {%- endif -%}
        {%- if desc_detail != blank -%}
        <details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Ce qu'il a, en détail</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary><div class="ch-bdl-liste" style="padding-top: 10px;">{{ desc_detail }}</div></details>
        {%- endif -%}
        {%- if desc_note != blank -%}
        <details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Ce que nous ne savons pas encore</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary><div class="ch-bdl-liste" style="padding-top: 10px;">{{ desc_note }}</div></details>
        {%- endif -%}
        <details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Livraison &amp; préparation à la commande</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary><div style="font-size: 15px; line-height: 1.65; color: #5C4B3A; padding-top: 10px;">Préparé à la commande, puis expédié depuis la France*. Le délai détaillé, préparation puis acheminement, est publié sur la <a href="/pages/livraison" style="color:#B4532A;">page Livraison</a> dès qu'il est constaté sur une commande réelle.</div></details>
        <details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Retours : 30 jours satisfait ou remboursé*</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary><div style="font-size: 15px; line-height: 1.65; color: #5C4B3A; padding-top: 10px;">Quatorze jours de rétractation légale, étendus à trente jours satisfait ou remboursé*. Procédure et adresse sur la page <a href="/pages/retours" style="color:#B4532A;">Retours et rétractation</a>.</div></details>
      </div>
```

- [ ] **Étape 2 : Répliquer les accordéons côté mobile, puis poser le sticky**

Mêmes accordéons à l'emplacement mobile. Juste après la fermeture de la buybox mobile, avant `</div>` de `ch-mob`, poser le sticky du Massif rendu product-driven :

```liquid
  <div style="position: sticky; bottom: 0; z-index: 40; background: #FDFBF7; border-top: 1px solid #E2D7C3; box-shadow: 0 -6px 20px rgba(24,16,9,0.12); padding: 10px 14px; display: flex; align-items: center; gap: 12px;">
    {%- if product.featured_image -%}<img src="{{ product.featured_image | image_url: width: 120 }}" alt="{{ product.title | escape }}" style="width: 46px; height: 46px; object-fit: cover; border-radius: 8px; display: block; flex-shrink: 0;">{%- endif -%}
    <div style="display: flex; flex-direction: column; gap: 1px; flex-shrink: 0;">
      <span style="font-size: 12.5px; font-weight: 600; color: #5C4B3A;">{{ product.title | truncate: 22 | escape }}</span>
      <span class="ch-cta-prix" style="font-size: 17px; font-weight: 700; color: #2B1F14;">{{ variant.price | money_without_currency }} €</span>
    </div>
    <form method="post" action="/cart/add" class="ch-add-form" style="margin:0; flex-grow:1; display:flex;"><input type="hidden" name="id" value="{{ variant.id }}" class="ch-var-input"><button type="submit" {% unless variant.available %}disabled{% endunless %} style="border:0; cursor:pointer; background: #B4532A; color: #FDFBF7; padding: 15px 12px; border-radius: 10px; font-size: 15px; font-weight: 700; text-align: center; flex-grow: 1; font-family: inherit;">Ajouter au panier</button></form>
  </div>
```

- [ ] **Étape 3 : Poser le CSS et le JS**

Juste avant `{% schema %}`, coller le bloc `<style>` de `sections/ch-fiche-bundle.liquid` lignes 290 à 310 (il contient déjà `.ch-bdl-liste`, `.ch-det`, `.ch-pay-icon`, la bascule desk et mob) en y ajoutant :

```css
.ch-chapo p{margin:0}
.ch-chapo strong{color:#2B1F14}
```

Puis le `<script>` de `sections/ch-fiche-griffoir.liquid` lignes 355 à 396 : rail mobile, sélection de formule sur `[data-ch-var]`, ajout au panier avec bump. Renommer l'identifiant du rail en `ChFicheRail` dans le HTML et dans le JS. Ajouter le câblage des vignettes :

```javascript
  var rail2 = document.getElementById('ChFicheRail');
  document.querySelectorAll('[data-ch-thumb]').forEach(function(t){
    t.addEventListener('click', function(){
      if (!rail2) return;
      var i = parseInt(t.getAttribute('data-idx'), 10) - 1;
      rail2.scrollTo({ left: i * rail2.clientWidth, behavior: 'smooth' });
      document.querySelectorAll('[data-ch-thumb]').forEach(function(o){ o.style.border = '2px solid transparent'; });
      t.style.border = '2px solid #B4532A';
    });
  });
```

- [ ] **Étape 4 : Lint, il doit passer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
python3 check_fiches.py --lint
```

Attendu : sortie 0 sur la partie lint, `tout passe` si `--live` n'est pas demandé.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid"
git commit -m "feat(arbre-a-chat): accordeons, sticky mobile, CSS et JS du socle de fiche"
```

---

## Task 10 : Contenu des metafields, dix-neuf produits

**Fichiers :**
- Modifier : `fiche_contenu.json`
- Lire : les descriptions produit via `python3 metafields_fiche.py --lire` et l'API

**Interfaces :**
- Consomme : les définitions de la Task 3
- Produit : les valeurs que la section rend en Task 5, 6 et 7.

C'est la tâche de copy. Elle passe le gate HALAL ligne par ligne.

- [ ] **Étape 1 : Extraire la matière**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
q = '{ products(first: 50) { nodes { handle title productType descriptionHtml } } }'
for n in gql(q)["data"]["products"]["nodes"]:
    print("=" * 70); print(n["handle"], "|", n["productType"]); print(n["descriptionHtml"])
PY
```

- [ ] **Étape 2 : Écrire `fiche_contenu.json`**

Un objet par handle. Règles de rédaction :

- `benefices` : 4 lignes pour un arbre, 3 à 4 pour un griffoir ou un mural, 3 pour un accessoire ou une pièce. Format `Promesse : preuve`. La promesse parle du problème du client (le canapé griffé, le meuble qu'on cache, la pièce qui s'use), la preuve est factuelle et vient de la description ou des specs. Une donnée fabricant non vérifiée garde son astérisque.
- `offerts` : `guide` sur tout produit d'une collection produit ; `jouet` sur les arbres et muraux seulement, tant que `jouet-a-macher-a-lherbe-a-chat` est disponible ; `sangle` uniquement si la fiche documente la sangle. **Au 31/08, aucun produit hors Le Massif ne la documente : ne pas la cocher sans vérification fournisseur.**
- `formules` : liste de handles de bundles publiés. `composition-feuille-souris` pour les deux griffoirs muraux feuille et souris ; `mur-complet-parcours-hamac` pour `parcours-mural-5-elements` et `hamac-mural`. Les autres produits n'ont pas de bundle aujourd'hui : laisser le champ absent plutôt que d'inventer une formule.
- `formule_reco` : le handle du bundle recommandé, forcément dans `formules`.
- `formule_note` : optionnelle, factuelle. Exemple pour les griffoirs : `Chaque motif reste vendu séparément sur la boutique.`

Squelette, à compléter pour les dix-neuf handles hors `le-massif` :

```json
{
  "arbre-a-chat-du-sol-au-plafond-5-niveaux": {
    "benefices": [
      "Il monte jusqu'au plafond : cinq niveaux, hauteur réglable pour s'ajuster à votre pièce*",
      "Fini les griffes sur le canapé : des poteaux en sisal sur toute la hauteur",
      "Il dort en hauteur : hamac et boule suspendue",
      "Rien à percer : il se cale entre sol et plafond et se démonte pareil"
    ],
    "offerts": ["guide", "jouet"]
  },
  "griffoir-mural-sisal-forme-feuille": {
    "benefices": [
      "Fini le papier peint griffé : le sisal prend les griffes à sa place",
      "Posé sur SA zone : là où il griffe déjà debout",
      "Un objet au mur : un motif décoratif, pas un accessoire d'animalerie"
    ],
    "offerts": ["guide"],
    "formules": ["composition-feuille-souris"],
    "formule_reco": "composition-feuille-souris",
    "formule_note": "Chaque motif reste vendu séparément sur la boutique."
  }
}
```

- [ ] **Étape 3 : Contrôle HALAL de la copy avant écriture**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
python3 - <<'PY'
import json, re, sys
c = json.load(open("fiche_contenu.json"))
suspects = re.compile(r"—|\d+\s*(avis|clients|vendus)|meilleur|garanti à vie|plus que \d+|dernières pièces", re.I)
ko = 0
for h, champs in c.items():
    for b in champs.get("benefices", []):
        if suspects.search(b):
            print(f"SUSPECT {h} : {b}"); ko += 1
        if len(b) > 110:
            print(f"TROP LONG {h} : {b}"); ko += 1
    if "sangle" in champs.get("offerts", []):
        print(f"SANGLE A JUSTIFIER {h}"); ko += 1
print("ko =", ko)
sys.exit(1 if ko else 0)
PY
```

Attendu : `ko = 0`. Toute ligne signalée se corrige ou se supprime, jamais se justifie après coup.

- [ ] **Étape 4 : Écrire les metafields**

```bash
python3 metafields_fiche.py --ecrire
python3 metafields_fiche.py --lire
```

Attendu : chaque produit hors `le-massif` affiche au moins `['benefices', 'offerts']`.

- [ ] **Étape 5 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/fiche_contenu.json"
git commit -m "content(arbre-a-chat): benefices, offerts et formules des 19 fiches produit"
```

---

## Task 11 : Bascule et vérification en live

**Fichiers :**
- Modifier : `templates/product.ch-produit.json`, `product.ch-griffoir.json`, `product.ch-mural.json`, `product.ch-piece.json`, `product.ch-bundle.json`

**Interfaces :**
- Consomme : la section complète (Task 9), les metafields remplis (Task 10)
- Produit : les pages live conformes au contrat, `check_fiches.py --live` en sortie 0.

Ordre impératif : pousser la section **avant** de basculer les templates. Un template qui pointe sur une section absente rend une page blanche.

- [ ] **Étape 1 : Pousser la section seule**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
python3 push_sections.py --dry-run sections/ch-fiche-produit.liquid
python3 push_sections.py sections/ch-fiche-produit.liquid
```

Attendu : `1 fichier(s) pousse(s)`, aucune erreur.

- [ ] **Étape 2 : Basculer un seul template, celui des griffoirs**

```bash
python3 - <<'PY'
import json, re, pathlib
p = pathlib.Path("templates/product.ch-griffoir.json")
t = p.read_text(encoding="utf-8")
t = t.replace('"type": "ch-fiche-griffoir"', '"type": "ch-fiche-produit"')
p.write_text(t, encoding="utf-8")
print(t)
PY
python3 push_sections.py templates/product.ch-griffoir.json
```

- [ ] **Étape 3 : Vérifier les deux griffoirs ACTIVE**

```bash
python3 check_fiches.py --live 2>&1 | grep -E "griffoir|ECHEC"
```

Attendu : deux lignes `vu` avec `famille=griffoir` et un compte de bénéfices entre 3 et 5, aucun `ECHEC` sur ces deux handles. Corriger la section et repousser tant que ce n'est pas le cas ; ne pas basculer les autres templates avant.

- [ ] **Étape 4 : Basculer les quatre autres templates**

```bash
python3 - <<'PY'
import pathlib
paires = {
  "product.ch-produit.json": "ch-fiche-bundle",
  "product.ch-mural.json": "ch-fiche-mural",
  "product.ch-piece.json": "ch-fiche-piece",
  "product.ch-bundle.json": "ch-fiche-bundle",
}
for f, ancien in paires.items():
    p = pathlib.Path("templates") / f
    t = p.read_text(encoding="utf-8").replace(f'"type": "{ancien}"', '"type": "ch-fiche-produit"')
    p.write_text(t, encoding="utf-8")
    print(f, "ok")
PY
python3 push_sections.py templates/
```

- [ ] **Étape 5 : Vérification complète**

```bash
python3 check_fiches.py
```

Attendu : `tout passe`, sortie 0. Chaque produit ACTIVE hors Le Massif rend l'ordre contractuel en desktop et en mobile, la garantie de sa famille, aucun bump sur sa propre variante, 3 à 5 bénéfices.

- [ ] **Étape 6 : Contrôle visuel des deux bugs corrigés**

```bash
curl -sL "https://vzfbgt-k0.myshopify.com/products/herbe-a-chat-sechee" \
  | grep -cE "Trente jours pour qu'il choisisse l'arbre|class=\"ch-bump\""
```

Attendu : `0`. Ni la garantie écrite pour un arbre, ni le bump sur sa propre page.

```bash
curl -sL "https://vzfbgt-k0.myshopify.com/products/arbre-a-chat-du-sol-au-plafond-5-niveaux" \
  | grep -oE "VOTRE FORMULE|DANS LE CARTON, SANS SUPPLÉMENT|data-ch-benef" | sort | uniq -c
```

Attendu : le carton et les bénéfices présents en double (desktop et mobile). `VOTRE FORMULE` absent tant qu'aucun bundle n'est publié pour cet arbre, ce qui est le comportement voulu.

- [ ] **Étape 7 : Commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add "Niches/arbre-a-chat/build-theme/templates"
git commit -m "feat(arbre-a-chat): les cinq templates produit basculent sur le socle unique"
```

---

## Task 12 : Nettoyage et clôture

**Fichiers :**
- Supprimer : `sections/ch-fiche-bundle.liquid`, `ch-fiche-griffoir.liquid`, `ch-fiche-mural.liquid`, `ch-fiche-piece.liquid` (local et distant)
- Modifier : `🗂️ DASHBOARD.md` (ligne de log)

- [ ] **Étape 1 : Confirmer que plus aucun template ne les référence**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
grep -l "ch-fiche-bundle\|ch-fiche-griffoir\|ch-fiche-mural\|ch-fiche-piece" templates/*.json
```

Attendu : aucune sortie.

- [ ] **Étape 2 : Supprimer les sections distantes**

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
tid = gql("{ themes(first:1, roles:[MAIN]) { nodes { id } } }")["data"]["themes"]["nodes"][0]["id"]
M = """mutation($id: ID!, $files: [String!]!) {
  themeFilesDelete(themeId: $id, files: $files) {
    deletedThemeFiles { filename } userErrors { filename message } } }"""
noms = [f"sections/ch-fiche-{x}.liquid" for x in ("bundle", "griffoir", "mural", "piece")]
print(gql(M, {"id": tid, "files": noms})["data"]["themeFilesDelete"])
PY
```

Attendu : les quatre noms dans `deletedThemeFiles`, `userErrors` vide.

- [ ] **Étape 3 : Supprimer les fichiers locaux et revérifier**

```bash
rm sections/ch-fiche-bundle.liquid sections/ch-fiche-griffoir.liquid sections/ch-fiche-mural.liquid sections/ch-fiche-piece.liquid
python3 check_fiches.py
```

Attendu : `tout passe`, sortie 0. La sauvegarde de la Task 1 garde une copie des quatre sections.

- [ ] **Étape 4 : Consigner au DASHBOARD**

Ajouter une ligne au log de `🗂️ DASHBOARD.md`, sans wikilink, datée du jour : socle unique de fiche produit posé, cinq templates basculés, deux bugs corrigés (garantie d'arbre sur les accessoires, bump de l'herbe à chat sur sa propre page), Le Massif inchangé, vérificateur `check_fiches.py` en place.

- [ ] **Étape 5 : Commit final**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git add -A "Niches/arbre-a-chat/build-theme" "🗂️ DASHBOARD.md"
git commit -m "refactor(arbre-a-chat): socle unique de fiche produit, quatre sections retirees"
```

---

## Ce que ce plan ne fait pas

- Le Massif garde `ch-fiche.liquid`. Sa migration vers le socle est une décision à part, à prendre une fois le socle éprouvé en live.
- Les sections basses (`ch-fiche-socle.liquid`) ne bougent pas.
- La sangle de fixation n'est cochée sur aucun produit hors Le Massif tant qu'une vérification fournisseur ne la documente pas.
- Aucun bundle n'est créé. Les six arbres n'auront de sélecteur de formule que le jour où un bundle publié leur est rattaché.
