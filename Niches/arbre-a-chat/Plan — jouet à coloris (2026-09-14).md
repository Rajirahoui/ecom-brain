---
type: plan
niche: "Arbre à chat"
date: 2026-09-14
cerveau: TECHNIQUE
statut: à exécuter
tags: [ecom, arbre-a-chat, jouet, variantes, remise, plan]
---

# Le jouet à mâcher : cinq coloris au choix, et son retour en cadeau

> **Pour l'exécutant :** ce plan s'exécute tâche par tâche avec `superpowers:executing-plans`. Chaque script a un dry-run, et rien ne s'écrit sans qu'il soit montré.

**But :** le client choisit le coloris du jouet, une couleur épuisée devient inchoisissable, et le jouet redevient offert avec une formule, coloris au choix lui aussi.

**Approche :** cinq variantes sur un seul produit, chacune avec la **photo réelle du fournisseur**, en suivi de stock avec refus de survente. Le cadeau revient par une **cinquième remise automatique à 100 %**, cumulable avec les quatre existantes, sans toucher ni à leurs règles ni aux prix des paliers. Le choix du coloris dans les formules réutilise le mécanisme de substituts déjà en place pour le poteau.

**Spec :** décisions de Raji du 14/09, rappelées ci dessous.

## Décisions de Raji, 14/09

| Sujet | Décision |
|---|---|
| Coloris | **Le client choisit.** Cinq coloris. |
| Rupture | Une couleur indisponible **ne doit pas être choisissable**. |
| Stock | **Suivi + refus de survente.** Je répartis les 968 unités en attendant, Raji fait le mapping DSERS sur les 5 lignes ensuite. |
| Cadeau | Le jouet redevient offert, **coloris au choix** lui aussi. |
| Bloc formules | **Autorisé à être touché**, pour le sélecteur seulement. |
| Prix, barrés, économies, 4 remises existantes | **Interdits.** On n'y touche pas. |

## Contraintes globales

- **Zéro tiret cadratin** dans tout ce qui s'écrit. Puces d'une ligne.
- **Le prix affiché doit rester le prix encaissé.** C'est la règle qui a fait retirer ce cadeau en septembre : une ligne de jouet ajoutée au panier sans remise qui l'annule facturait 4,90 €. Rien n'est déclaré fait sans un panier réel contrôlé.
- **Ne jamais régénérer le thème.** On lit le fichier live, on remplace, on repousse ce fichier là.
- **Thème live : `199887847807`.** Aucun autre ne se publie.
- **Le produit est une peluche en forme de tête de chat**, pas une souris. La comparaison à une souris ne vaut que pour la taille.
- Les images sont déjà découpées dans le scratchpad : `ch-j1-gris.webp`, `-vert`, `-brun`, `-bleu`, `-rose`, en 1200 × 1200, produit isolé sur blanc, sans texte ni incrustation.

## Fichiers touchés

| Fichier | Responsabilité |
|---|---|
| `build-theme/jouet_variantes.py` | **Créer.** Téléverse les 5 images, crée l'option Coloris et les 5 variantes, pose le stock et l'image de chaque variante. |
| `build-theme/jouet_copy.py` | **Créer.** Défait les retouches « coloris rose » du 14/09 et écrit la version « cinq coloris au choix ». |
| `build-theme/jouet_cadeau.py` | **Créer.** Crée la 5e remise à 100 % et ajoute le jouet en composant des paliers pack, avec ses substituts. |
| `snippets/ch-formules.liquid` | **Modifier.** Cacher le sélecteur de fibre quand il n'y a qu'un produit. |
| `build-theme/verif_jouet.py` | **Créer.** Le contrôle de bout en bout, sur un panier réel. |

---

## Tâche 1 : les cinq images et les cinq variantes

**Fichiers :** créer `build-theme/jouet_variantes.py`

**Interfaces :**
- Consomme : `televerser_images.televerser(chemin, alt)`, qui exige du `.webp` et rend `(url, file_id)`.
- Produit : le produit `jouet-a-macher-a-lherbe-a-chat` porte une option `Coloris` et cinq variantes nommées `Gris`, `Vert`, `Brun`, `Bleu`, `Rose`, chacune à `4.90`, en suivi de stock, politique `DENY`, avec son image. Les tâches 3 et 5 se servent de ces titres **au mot près**.

- [ ] **Étape 1 : copier les cinq images dans build-theme**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme"
cp /private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/cc97d9fd-d6b0-478e-b3d0-3978f398d7af/scratchpad/jouet/ch-j1-{gris,vert,brun,bleu,rose}.webp .
ls -la ch-j1-{gris,vert,brun,bleu,rose}.webp
```

Attendu : cinq fichiers, entre 10 et 25 Ko chacun.

- [ ] **Étape 2 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Donne au jouet ses cinq coloris, avec les photos reelles du fournisseur.

Le produit n'avait qu'une variante « Default Title » et une image principale
generee montrant CINQ exemplaires alignes, pour un produit vendu a l'unite sans
choix. Decision de Raji du 14/09 : le client choisit, et une couleur epuisee ne
doit pas etre choisissable.

Les cinq images viennent de la planche fournisseur (ref AliExpress
1005007539889448), rangee du bas, decoupee par detection des colonnes : chaque
jouet isole sur blanc, produit entier, sans texte ni incrustation. Elles sont
molles, parce qu'agrandies depuis environ 150 x 340 px, mais elles montrent le
produit reellement vendu, ce que le rendu genere ne faisait pas.

Le stock est reparti a parts egales en attendant le mapping DSERS, que Raji doit
faire sur les cinq lignes. Refus de survente, donc Shopify grise nativement une
couleur a zero : c'est ce qui rend la rupture visible sans aucun code.

Usage :
    python3 jouet_variantes.py            # dry-run
    python3 jouet_variantes.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from televerser_images import televerser  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
JOUET = "jouet-a-macher-a-lherbe-a-chat"
PRIX = "4.90"

COLORIS = [
    ("Gris", "ch-j1-gris.webp", "Jouet a macher en peluche grise garnie d'herbe a chat"),
    ("Vert", "ch-j1-vert.webp", "Jouet a macher en peluche verte garnie d'herbe a chat"),
    ("Brun", "ch-j1-brun.webp", "Jouet a macher en peluche brune garnie d'herbe a chat"),
    ("Bleu", "ch-j1-bleu.webp", "Jouet a macher en peluche bleue garnie d'herbe a chat"),
    ("Rose", "ch-j1-rose.webp", "Jouet a macher en peluche rose garnie d'herbe a chat"),
]


def produit():
    d = gql("""{ products(first:60){ nodes{ id handle totalInventory
             options{ id name values }
             variants(first:20){ nodes{ id title sku inventoryItem{ id } } } } } }"""
            )["data"]["products"]["nodes"]
    return [p for p in d if p["handle"] == JOUET][0]


def main():
    p = produit()
    print(f"  variantes actuelles : {[v['title'] for v in p['variants']['nodes']]}")
    print(f"  options actuelles   : {[o['name'] for o in p['options']]}")
    print(f"  stock total         : {p['totalInventory']}")
    part = max(1, (p["totalInventory"] or 0) // len(COLORIS))
    print(f"  stock par coloris   : {part}")
    for titre, fichier, alt in COLORIS:
        existe = Path(fichier).exists()
        print(f"    {titre:5} image {fichier} {'OK' if existe else 'ABSENTE'}  alt={alt[:50]}")
        if not existe:
            raise SystemExit(f"image manquante : {fichier}")

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    # 1. les images dans Files
    urls = {}
    for titre, fichier, alt in COLORIS:
        url, _ = televerser(Path(fichier), alt)
        urls[titre] = url
        print(f"  televerse {titre} -> {url.split('/')[-1]}")

    # 2. l'option Coloris et les cinq variantes, en une passe
    loc = gql("{ locations(first:1){ nodes{ id name } } }")["data"]["locations"]["nodes"][0]
    print("  emplacement de stock :", loc["name"])

    r = gql("""mutation($p:ID!,$o:[OptionCreateInput!]!,$s:ProductOptionCreateVariantStrategy){
                 productOptionsCreate(productId:$p, options:$o, variantStrategy:$s){
                   product{ id options{ name values } }
                   userErrors{ field message } } }""",
            {"p": p["id"],
             "o": [{"name": "Coloris",
                    "values": [{"name": t} for t, _, _ in COLORIS]}],
             "s": "CREATE"})
    err = r["data"]["productOptionsCreate"]["userErrors"]
    print("  productOptionsCreate :", err or r["data"]["productOptionsCreate"]["product"]["options"])
    if err:
        raise SystemExit("option non creee, on s'arrete")

    # 3. prix, sku, suivi de stock et refus de survente sur chaque variante
    p = produit()
    maj = []
    for v in p["variants"]["nodes"]:
        titre = v["title"]
        if titre not in dict((t, 1) for t, _, _ in COLORIS):
            print(f"  variante inattendue laissee telle quelle : {titre!r}")
            continue
        maj.append({"id": v["id"], "price": PRIX,
                    "inventoryItem": {"tracked": True},
                    "inventoryPolicy": "DENY"})
    r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){
                 productVariantsBulkUpdate(productId:$p, variants:$v){
                   productVariants{ id title } userErrors{ field message } } }""",
            {"p": p["id"], "v": maj})
    print("  variantes reglees :", r["data"]["productVariantsBulkUpdate"]["userErrors"]
          or len(r["data"]["productVariantsBulkUpdate"]["productVariants"]))

    # 4. le stock, reparti en attendant DSERS
    p = produit()
    quantites = [{"inventoryItemId": v["inventoryItem"]["id"],
                  "locationId": loc["id"], "quantity": part}
                 for v in p["variants"]["nodes"]]
    r = gql("""mutation($i:InventorySetQuantitiesInput!){
                 inventorySetQuantities(input:$i){ userErrors{ field message } } }""",
            {"i": {"name": "available", "reason": "correction",
                   "ignoreCompareQuantity": True, "quantities": quantites}})
    print("  stock pose :", r["data"]["inventorySetQuantities"]["userErrors"] or f"{part} par coloris")

    # 5. une image par variante
    p = produit()
    for titre, _, alt in COLORIS:
        v = [x for x in p["variants"]["nodes"] if x["title"] == titre]
        if not v:
            print(f"  ATTENTION variante {titre} introuvable")
            continue
        r = gql("""mutation($p:ID!,$m:[CreateMediaInput!]!){
                     productCreateMedia(productId:$p, media:$m){
                       media{ id } mediaUserErrors{ field message } } }""",
                {"p": p["id"], "m": [{"originalSource": urls[titre], "alt": alt,
                                      "mediaContentType": "IMAGE"}]})
        mid = r["data"]["productCreateMedia"]["media"]
        err = r["data"]["productCreateMedia"]["mediaUserErrors"]
        if err:
            print(f"  ATTENTION media {titre} : {err}")
            continue
        gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){
                 productVariantsBulkUpdate(productId:$p, variants:$v){
                   userErrors{ field message } } }""",
            {"p": p["id"], "v": [{"id": v[0]["id"], "mediaId": mid[0]["id"]}]})
        print(f"  image liee a la variante {titre}")


main()
```

- [ ] **Étape 3 : dry-run**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_variantes.py
```

Attendu : `variantes actuelles : ['Default Title']`, `options actuelles : ['Title']`, `stock total : 968`, `stock par coloris : 193`, et cinq lignes d'image `OK`.

- [ ] **Étape 4 : appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_variantes.py --ecrire
```

- [ ] **Étape 5 : contrôler**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0,".")
from shopify import gql
p=[x for x in gql("""{ products(first:60){ nodes{ handle options{name values}
   variants(first:20){ nodes{ title price inventoryQuantity inventoryPolicy
     inventoryItem{tracked} image{ url } } } } } }""")["data"]["products"]["nodes"]
   if x["handle"]=="jouet-a-macher-a-lherbe-a-chat"][0]
print("options :",p["options"])
for v in p["variants"]["nodes"]:
    img=(v.get("image") or {}).get("url","").split("/")[-1].split("?")[0]
    print(f"  {v['title']:6} {v['price']:>6} qte={v['inventoryQuantity']:>4} "
          f"suivi={v['inventoryItem']['tracked']!s:5} pol={v['inventoryPolicy']:8} img={img}")
PY
```

Attendu : option `Coloris` avec les cinq valeurs, cinq variantes à `4.90`, `qte=193`, `suivi=True`, `pol=DENY`, et une image `ch-j1-<couleur>` par ligne.

- [ ] **Étape 6 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/jouet_variantes.py" "Niches/arbre-a-chat/build-theme/ch-j1-"*.webp "Niches/arbre-a-chat/Plan — jouet à coloris (2026-09-14).md" && git commit -m "feat(arbre-a-chat): le jouet a cinq coloris, avec les photos reelles du fournisseur

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

## Tâche 2 : la copy revient au choix de coloris

**Fichiers :** créer `build-theme/jouet_copy.py`

Ma passe `gmc_jouet_image.py` du 14/09 avait écrit « le coloris rose » et « nous ne vendons que le rose », sur la décision d'alors de fixer une couleur. Raji a tranché l'inverse ensuite. Ces trois chaînes reviennent au choix, et **l'ancien packshot montrant les cinq exemplaires se détache** : il montrait cinq objets pour une seule commande, alors que chaque variante porte désormais sa propre photo.

**Interfaces :**
- Consomme : les titres de variante de la tâche 1, au mot près.
- Produit : plus aucune mention de coloris unique sur la fiche.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remet la fiche du jouet sur le choix de coloris, apres la decision de Raji.

gmc_jouet_image.py avait ecrit « le coloris rose » sur la decision d'alors de
fixer une couleur. Raji a tranche l'inverse : le client choisit. Ces chaines
reviennent donc au choix, et l'ancien packshot des cinq exemplaires alignes se
detache, chaque variante portant maintenant sa propre photo.

Ce qui NE revient PAS : « en forme de tete de chat » reste. Le produit n'est pas
une souris, la photo fournisseur le montre, et la comparaison a une souris ne
vaut que pour la taille.

Usage :
    python3 jouet_copy.py            # dry-run
    python3 jouet_copy.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
JOUET = "jouet-a-macher-a-lherbe-a-chat"
SAUVEGARDE = Path(__file__).parent / "backup-jouet-copy-2026-09-14"

BANDES = [
    ('"titre":"La taille d\'une souris, le coloris rose"',
     '"titre":"La taille d\'une souris, cinq coloris au choix"'),
    ('["Coloris","rose"]', '["Coloris","cinq, au choix"]'),
    ('["Je choisis la couleur ?","Non, et il n\'y a rien à choisir : nous ne vendons que '
     'le rose, celui de la photo. Un chat ne distingue pas le rouge du vert comme nous, '
     'la couleur est un choix humain, pas un critère de jeu."]',
     '["Je choisis la couleur ?","Oui, sur cette page, parmi les coloris encore '
     'disponibles. Un coloris épuisé n\'est plus proposé. Un chat ne distingue pas le '
     'rouge du vert comme nous, la couleur est un choix humain, pas un critère de jeu."]'),
]

# L'ancien packshot montrait cinq exemplaires pour une commande d'un seul.
ALT_A_DETACHER = "Les cinq coloris du jouet à mâcher, photo du fabricant"


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    d = gql("""{ products(first:60){ nodes{ id handle
             metafields(first:40){ nodes{ namespace key type value } }
             media(first:25){ nodes{ id ... on MediaImage { image{ url altText } } } } } } }"""
            )["data"]["products"]["nodes"]
    p = [x for x in d if x["handle"] == JOUET][0]
    (SAUVEGARDE / "jouet.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")

    bandes = [m for m in p["metafields"]["nodes"] if m["key"] == "bandes"][0]
    val, n = bandes["value"], 0
    for vieux, neuf in BANDES:
        c = val.count(vieux)
        if not c:
            print(f"  ATTENTION introuvable -> {vieux[:70]}")
            continue
        val = val.replace(vieux, neuf)
        n += c
    json.loads(val)
    print(f"  {n} chaine(s) dans fiche.bandes")

    a_detacher = [m["id"] for m in p["media"]["nodes"]
                  if (m.get("image") or {}).get("altText") == ALT_A_DETACHER]
    print(f"  {len(a_detacher)} ancien packshot a detacher")

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
             metafields{key} userErrors{field message} } }""",
        {"m": [{"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
                "type": bandes["type"], "value": val}]})
    if a_detacher:
        r = gql("""mutation($p:ID!,$m:[ID!]!){ productDeleteMedia(productId:$p, mediaIds:$m){
                     deletedMediaIds mediaUserErrors{ field message } } }""",
                {"p": p["id"], "m": a_detacher})
        print("  detache :", r["data"]["productDeleteMedia"]["deletedMediaIds"]
              or r["data"]["productDeleteMedia"]["mediaUserErrors"])


main()
```

- [ ] **Étape 2 : dry-run, puis appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_copy.py
```

Attendu : `3 chaine(s) dans fiche.bandes`, `1 ancien packshot a detacher`, aucun `ATTENTION`.

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_copy.py --ecrire
```

- [ ] **Étape 3 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/jouet_copy.py" "Niches/arbre-a-chat/build-theme/backup-jouet-copy-2026-09-14" && git commit -m "fix(arbre-a-chat): la fiche du jouet revient au choix de coloris

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

## Tâche 3 : la cinquième remise, à 100 %

**Fichiers :** créer `build-theme/jouet_cadeau.py`, partie remise

**Interfaces :**
- Produit : une remise automatique `CH-CADEAU-JOUET`, active, cumulable avec les remises produit, qui donne **1 jouet à 100 %** dès qu'un produit éligible est au panier. La tâche 4 s'appuie dessus.

Les quatre remises existantes déclarent toutes `combinesWith.productDiscounts: true`, vérifié le 14/09 : la cinquième peut donc s'appliquer en même temps. Elle vise le **produit**, donc les cinq variantes d'un coup.

- [ ] **Étape 1 : écrire la partie remise**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rend le jouet reellement offert : une remise a 100 %, et la ligne au panier.

Pourquoi une CINQUIEME remise et pas une modification des quatre existantes :
elles donnent 50 %, pas 100 %. Y ajouter le jouet le facturerait 2,45 EUR, ce
qui est exactement le defaut qui avait fait retirer la promesse en septembre.
Et Raji a demande de ne pas toucher aux quatre.

Les quatre declarent combinesWith.productDiscounts = true, releve le 14/09 : la
cinquieme s'applique donc en meme temps, elle ne les remplace pas.

Usage :
    python3 jouet_cadeau.py --remise            # dry-run de la remise
    python3 jouet_cadeau.py --remise --ecrire
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
JOUET = "jouet-a-macher-a-lherbe-a-chat"
TITRE = "CH-CADEAU-JOUET"

# Les produits qui declenchent le cadeau : tout ce qui porte un palier pack.
DECLENCHEURS = [
    "le-massif", "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac",
    "arbre-a-chat-170-cm-multi-niveaux", "arbre-a-chat-du-sol-au-plafond-5-niveaux",
    "arbre-a-chat-compact-2-configurations", "arbre-a-chat-nid-ferme-entree-de-gamme",
    "griffoir-vertical-42-cm-base-stable", "griffoir-mural-sisal-forme-feuille",
    "griffoir-mural-sisal-forme-souris", "planche-murale-sisal-lot-de-2",
    "parcours-mural-3-elements", "parcours-mural-5-elements", "hamac-mural",
]


def ids(handles):
    d = gql("{ products(first:60){ nodes{ id handle } } }")["data"]["products"]["nodes"]
    par = {p["handle"]: p["id"] for p in d}
    manquants = [h for h in handles if h not in par]
    if manquants:
        raise SystemExit(f"handles introuvables : {manquants}")
    return [par[h] for h in handles]


def remise():
    deja = [n for n in gql("""{ automaticDiscountNodes(first:20){ nodes{ id automaticDiscount{
              ... on DiscountAutomaticBxgy { title } } } } }""")["data"]["automaticDiscountNodes"]["nodes"]
            if (n["automaticDiscount"] or {}).get("title") == TITRE]
    if deja:
        print(f"  {TITRE} existe deja : {deja[0]['id']}")
        return
    achats = ids(DECLENCHEURS)
    cadeau = ids([JOUET])
    print(f"  a creer : {TITRE}")
    print(f"     declencheurs : {len(achats)} produits")
    print(f"     cadeau       : 1 x {JOUET} a 100 %")
    print("     cumulable avec les remises produit : oui")
    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return
    r = gql("""mutation($d:DiscountAutomaticBxgyInput!){
                 discountAutomaticBxgyCreate(automaticBxgyDiscount:$d){
                   automaticDiscountNode{ id } userErrors{ field message } } }""",
            {"d": {"title": TITRE,
                   "startsAt": "2026-09-15T00:00:00Z",
                   "combinesWith": {"orderDiscounts": True, "productDiscounts": True,
                                    "shippingDiscounts": True},
                   "customerBuys": {"value": {"quantity": "1"},
                                    "items": {"products": {"productsToAdd": achats}}},
                   "customerGets": {"value": {"discountOnQuantity": {
                                        "quantity": "1",
                                        "effect": {"percentage": 1.0}}},
                                    "items": {"products": {"productsToAdd": cadeau}}}}})
    err = r["data"]["discountAutomaticBxgyCreate"]["userErrors"]
    print("  discountAutomaticBxgyCreate :", err
          or r["data"]["discountAutomaticBxgyCreate"]["automaticDiscountNode"]["id"])


if "--remise" in sys.argv:
    remise()
```

- [ ] **Étape 2 : dry-run, puis appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_cadeau.py --remise
```

Attendu : `a creer : CH-CADEAU-JOUET`, `declencheurs : 13 produits`.

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_cadeau.py --remise --ecrire
```

- [ ] **Étape 3 : contrôler que les quatre autres n'ont pas bougé**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 shopify.py /tmp/d3.graphql | python3 -c "
import json,sys
for n in json.load(sys.stdin)['data']['automaticDiscountNodes']['nodes']:
    d=n['automaticDiscount']
    if not d: continue
    e=d['customerGets']['value'].get('effect',{})
    print(f\"  {d['title']:20} {d['status']:8} effet={e}\")
"
```

Attendu : cinq lignes. Les quatre `CH-REMISE-*` toujours à `{'percentage': 0.5}`, et `CH-CADEAU-JOUET` à `{'percentage': 1.0}`.

---

## Tâche 4 : le jouet au panier, avec choix du coloris

**Fichiers :** compléter `build-theme/jouet_cadeau.py`, modifier `snippets/ch-formules.liquid`

Le bloc formules construit les lignes du panier depuis `ch_p.composants`. Le jouet n'y était jamais : c'est pour ça qu'il n'arrivait pas. On l'ajoute comme composant des paliers **pack uniquement**, jamais du palier `seul`, avec la clé `substituts` qui rend son coloris choisissable.

Le mécanisme de substituts croise `fibre` (des produits) et `lot` (des variantes). Ici il n'y a **qu'une seule fibre**, donc son menu déroulant n'aurait qu'une option : on le cache.

**Interfaces :**
- Consomme : les titres de variante de la tâche 1, la remise de la tâche 3.
- Produit : chaque palier pack porte un composant `{"handle": "jouet-a-macher-a-lherbe-a-chat", "variante": "Brun", "prix": 4.9, "substituts": {...}}`.

- [ ] **Étape 1 : cacher le sélecteur de fibre à une seule option**

Deux défauts sur ce sélecteur dès qu'un autre produit que le poteau l'utilise : il s'affiche même avec une seule option, et son `aria-label` nomme le poteau en dur, ce qu'un lecteur d'écran lirait à voix haute sur la ligne du jouet.

Chaîne exacte relevée sur le thème live le 14/09, à remplacer :

```liquid
            <select class="ch-substitut-select" data-ch-substitut="fibre" aria-label="Choisir la fibre du poteau de rechange" style="font-size: 13px; font-weight: 700; color: #2B1F14; border: 1px solid #E2D7C3; border-radius: 8px; padding: 6px 7px; background: #FDFBF7; font-family: inherit;">
```

par :

```liquid
            {%- comment -%}
              Une seule fibre veut dire un menu a une option : on le cache, mais on
              garde le <select> dans le DOM, parce que le JS de recalcul lit sa valeur
              pour composer la ligne du panier. Le retirer casserait le substitut.
              L'intitule nommait le poteau en dur : il suit desormais le produit, sinon
              un lecteur d'ecran annonce « la fibre du poteau de rechange » sur la
              ligne du jouet.
            {%- endcomment -%}
            <select class="ch-substitut-select" data-ch-substitut="fibre" aria-label="Choisir la variante de {{ ch_cp.title | escape }}" {% if ch_sub.fibre.size < 2 %}hidden aria-hidden="true"{% endif %} style="font-size: 13px; font-weight: 700; color: #2B1F14; border: 1px solid #E2D7C3; border-radius: 8px; padding: 6px 7px; background: #FDFBF7; font-family: inherit;">
```

Et, dans la même passe, l'intitulé du second sélecteur, relevé lui aussi :

```liquid
aria-label="Choisir le lot du poteau
```

devient :

```liquid
aria-label="Choisir le coloris ou le lot de {{ ch_cp.title | escape }}
```

Pousser avec le motif habituel : lire le fichier depuis le thème live, remplacer, contrôler que le nombre de lignes n'a pas bougé, repousser ce fichier là.

- [ ] **Étape 2 : ajouter le jouet aux paliers pack**

```python
def paliers():
    """Ajoute le jouet en composant des paliers pack, avec ses substituts.

    Jamais au palier 'seul' : on n'offre pas un cadeau a qui n'achete qu'un
    produit. Le prix du palier ne bouge pas, et barre et economie non plus :
    la ligne est ajoutee au panier ET annulee par CH-CADEAU-JOUET, donc le
    total encaisse reste celui qui s'affiche. C'est ce que verifie verif_jouet.py.
    """
    SUBSTITUTS = {"fibre": [JOUET],
                  "lot": ["Gris", "Vert", "Brun", "Bleu", "Rose"],
                  "defaut": [JOUET, "Brun"]}
    LIGNE = {"handle": JOUET, "variante": "Brun", "prix": 4.9, "substituts": SUBSTITUTS}

    d = gql("""{ products(first:60){ nodes{ id handle status
             metafields(first:40){ nodes{ namespace key type value } } } } }"""
            )["data"]["products"]["nodes"]
    maj, total = [], 0
    for p in d:
        m = [x for x in p["metafields"]["nodes"] if x["key"] == "paliers"]
        if not m:
            continue
        data = json.loads(m[0]["value"])
        touche = False
        for pal in data:
            if pal.get("cle") == "seul":
                continue
            if any(c.get("handle") == JOUET for c in pal.get("composants", [])):
                continue
            pal.setdefault("composants", []).append(dict(LIGNE))
            touche = True
            total += 1
        if touche:
            print(f"  {p['handle'][:36]:36} [{p['status']}] jouet ajoute a "
                  f"{sum(1 for x in data if x.get('cle') != 'seul')} palier(s)")
            maj.append({"ownerId": p["id"], "namespace": "fiche", "key": "paliers",
                        "type": m[0]["type"],
                        "value": json.dumps(data, ensure_ascii=False, separators=(",", ":"))})
    print(f"\n{total} palier(s) au total, {len(maj)} produit(s)")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return
    for i in range(0, len(maj), 25):
        r = gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
                     metafields{key} userErrors{field message} } }""", {"m": maj[i:i + 25]})
        print(f"  metafieldsSet {i} :", r["data"]["metafieldsSet"]["userErrors"] or "OK")


if "--paliers" in sys.argv:
    paliers()
```

- [ ] **Étape 3 : dry-run, puis appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_cadeau.py --paliers
```

Attendu : une ligne par produit portant un palier pack, aucun `seul` touché.

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 jouet_cadeau.py --paliers --ecrire
```

---

## Tâche 5 : le contrôle sur un panier réel

**Fichiers :** créer `build-theme/verif_jouet.py`

C'est la tâche qui décide. Le défaut de septembre n'a pas été vu parce que personne n'a mis la formule dans un vrai panier.

- [ ] **Étape 1 : écrire le contrôle**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le jouet est-il REELLEMENT offert ? Reponse par un panier reel.

Le defaut de septembre : la ligne du jouet partait au panier et la remise ne
l'annulait pas, donc 4,90 EUR factures sur une promesse de cadeau. Ce controle
reproduit exactement le panier de la formule essentielle du Massif et compare le
total encaisse au prix affiche sur la fiche.

Usage : python3 verif_jouet.py
"""
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 Chrome/140 Safari/537.36"}
echecs = []


def dit(ok, libelle, detail=""):
    if not ok:
        echecs.append(libelle)
    print(f"  {'OK   ' if ok else 'ECHEC'} {libelle}{(' : ' + detail) if detail else ''}")


d = gql("""{ products(first:60){ nodes{ handle metafields(first:40){ nodes{ key value } }
        variants(first:20){ nodes{ id title price } } } } }""")["data"]["products"]["nodes"]
par = {p["handle"]: p for p in d}
pal = [x for x in json.loads([m for m in par["le-massif"]["metafields"]["nodes"]
                              if m["key"] == "paliers"][0]["value"]) if x["cle"] == "essentiel"][0]
attendu = float(pal["prix"])
dit(any(c["handle"] == "jouet-a-macher-a-lherbe-a-chat" for c in pal["composants"]),
    "le jouet est bien un composant du palier essentiel")

lignes = []
for c in pal["composants"]:
    p = par[c["handle"]]
    v = ([x for x in p["variants"]["nodes"] if x["title"] == c["variante"]]
         or p["variants"]["nodes"])[0]
    lignes.append({"id": int(v["id"].split("/")[-1]), "quantity": 1})

op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
op.open(urllib.request.Request(BASE + "/cart/clear.js", headers=UA), timeout=60)
op.open(urllib.request.Request(BASE + "/cart/add.js",
        data=json.dumps({"items": lignes}).encode(),
        headers={**UA, "Content-Type": "application/json"}), timeout=60)
with op.open(urllib.request.Request(BASE + "/cart.js", headers=UA), timeout=60) as r:
    panier = json.load(r)

total = panier["total_price"] / 100
print(f"  panier : {panier['item_count']} articles, total {total:.2f} EUR, "
      f"affiche {attendu:.2f} EUR")
for it in panier["items"]:
    print(f"     {it['title'][:48]:48} {it['final_line_price']/100:>7.2f}")
dit(abs(total - attendu) < 0.005, "le total encaisse egale le prix affiche",
    f"{total:.2f} contre {attendu:.2f}")
jouet = [i for i in panier["items"] if "jouet" in i["handle"]]
dit(bool(jouet) and jouet[0]["final_line_price"] == 0,
    "la ligne du jouet est bien a 0,00 EUR",
    f"{jouet[0]['final_line_price']/100:.2f}" if jouet else "absente")

print(f"\n{len(echecs)} echec(s)")
sys.exit(1 if echecs else 0)
```

- [ ] **Étape 2 : lancer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_jouet.py
```

Attendu : `panier : 3 articles, total 278.50 EUR, affiche 278.50 EUR`, la ligne du jouet à `0.00`, `0 echec(s)`.

**Si le total dépasse le prix affiché de 4,90 EUR**, la remise ne s'applique pas. Ne pas bricoler le prix du palier : retourner à la tâche 3 et vérifier que `CH-CADEAU-JOUET` est bien `ACTIVE`, que sa date de début est passée, et que le produit déclencheur du panier est bien dans ses `customerBuys`.

- [ ] **Étape 3 : relancer les deux harnais**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py 2>&1 | tail -4 && python3 verif_largeur.py 2>&1 | tail -3
```

Attendu : `15/15` et `0 echec`. Le contrôle 14 doit rester vert : le jouet réapparaît dans les listes d'offerts, **et** une remise active le donne, ce que ce contrôle exige précisément.

- [ ] **Étape 4 : remettre le mot « offert » sur les fiches**

Le jouet est livré, il peut donc être annoncé. Ajouter `"jouet"` aux listes `fiche.offerts` des produits qui portent un palier pack, et remettre la bande et la question de la fiche du jouet, en reprenant les chaînes du § 8.1 du `Registre des retraits GMC (2026-09-14)`.

- [ ] **Étape 5 : commit et mise à jour du vault**

Mettre à jour le § 8.1 du registre (le cadeau est revenu, par quel mécanisme), la fiche de saisie GMC (33 produits, le jouet a cinq variantes), et la record card.

---

## Ce que ce plan ne fait pas

- **Il ne synchronise pas le stock avec le fournisseur.** Les 193 unités par coloris sont un nombre posé une fois. La vraie synchro passe par le mapping DSERS sur les cinq lignes, à la main, dans l'interface de DSERS, qui n'expose aucune API. Bloqué depuis le 30/08 sur ce store.
- **Il ne refait pas les trois rendus bruns** de la fiche. Ils montrent la bonne forme dans une seule couleur, alors que cinq sont vendues. À refaire quand le quota d'images le permettra.
- **Il ne touche ni aux prix, ni aux barrés, ni aux économies, ni aux quatre remises existantes.**
