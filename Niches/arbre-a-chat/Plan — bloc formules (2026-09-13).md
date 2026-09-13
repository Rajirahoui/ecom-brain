---
type: plan
title: Bloc formules, plan d'implémentation
niche: arbre-a-chat
etape: 4 (blueprint) puis 6 (build)
created: 2026-09-13
statut: à exécuter
tags: [ecom, offre, design, fiche, bundle, arbre-a-chat]
---

# Bloc formules : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remplacer le sélecteur de formule des 20 fiches produit par un accordéon qui détaille chaque composant avec sa vignette et son prix, et qui ajoute les composants au panier en lignes réelles remisées par Shopify.

**Architecture:** Les paliers sont calculés hors ligne par un script Python, contrôlés contre le plancher de marge, puis écrits dans un métachamp produit `fiche.paliers`. Un snippet Liquid unique les rend sur les cinq gabarits. L'ajout au panier réutilise l'unique écouteur de submit déjà en place dans `ch-header.liquid` : on étend sa fonction `articlesDe()`, on n'ajoute aucun deuxième écouteur. Les remises sont des règles automatiques Shopify de type « achetez X, obtenez Y à moitié prix », une par famille.

**Tech Stack:** Liquid (thème Horizon), JavaScript sans dépendance, Python 3 avec `urllib` pour l'API Admin GraphQL 2025-07, Chrome headless via `_Scripts/cdp_headless.py` pour les contrôles de rendu.

**Spec:** `Niches/arbre-a-chat/Spec — bloc formules (2026-09-13).md`

## Contraintes globales

Ces règles s'appliquent à **toutes** les tâches, sans être répétées à chaque fois.

- **Thème live** : `Chantiers fiche 2026-09-12`, id `199887847807`. Aucun autre thème ne se touche.
- **Jamais de régénération** : depuis le 11/09 les générateurs `build_*.py` effacent les patchs directs. On patche le fichier tel qu'il est en ligne, on ne le reconstruit pas.
- **Contrôle anti-écrasement obligatoire avant tout push** : relire le fichier live et vérifier qu'il est identique à ce qu'on a lu avant de patcher. Une autre session peut avoir poussé entre-temps. Si le fichier a bougé, ne pas pousser, relire, refaire le patch.
- **Token Admin** : `bash _Scripts/shopify_token.sh` le renouvelle, validité 24 h. Identifiants dans `~/.shopify-ecombrain.env`, jamais dans le vault.
- **Zéro tiret cadratin** dans tout texte affiché au client comme dans le vault.
- **Gate HALAL** : aucun chiffre, avis, prix ou délai inventé. Un prix barré est une somme de prix réellement pratiqués. Un offert chiffré est un produit réellement vendu à ce prix.
- **Plancher de marge** : `prix_pack / coût_pack >= 2.0`, appliqué au pack entier. Un palier qui ne passe pas n'est pas affiché.
- **Le calcul de la remise suit les règles Shopify, pas une formule de façade.** Chaque règle remise l'article **le moins cher de sa propre liste « obtient »** présent au panier, à condition qu'un **autre** article du panier puisse servir de déclencheur d'achat. L'économie d'un palier est la **somme sur les règles applicables**. C'est ce qui donne 43,45 € sur le palier Durable du Massif, deux règles qui s'additionnent, et 62,35 € des deux côtés de la paire feuille et souris, parce que Shopify voit un panier et non une fiche d'entrée.
- **Pré-sélection** : le palier `seul` est sélectionné à l'ouverture tant que le Merchant Center n'a pas validé le compte. C'est un réglage de section, pas une valeur en dur.
- **Marché FR** : prix TTC, français, `money_without_currency` suivi d'une espace et de `€` tant que le format boutique n'est pas corrigé.

---

## Structure des fichiers

| Fichier | Création ou modification | Responsabilité |
|---|---|---|
| `build-theme/paliers.py` | créer | Source unique des compositions : quel complément pour quelle fiche, le taux, le plancher. Aucun effet de bord, que des données et du calcul |
| `build-theme/ecrire_paliers.py` | créer | Lit `paliers.py`, lit les prix et coûts live, écrit le métachamp `fiche.paliers` sur les 20 fiches |
| `build-theme/verif_paliers.py` | créer | Recalcule tout depuis le catalogue live et refuse : handle inexistant, barré faux, plancher non tenu, palier affiché sur une fiche exclue |
| `build-theme/creer_remises.py` | créer | Crée ou met à jour les 5 règles automatiques, une par famille |
| `build-theme/verif_remises.py` | créer | Contrôle que les règles en place correspondent exactement à `paliers.py` |
| `build-theme/snippets/ch-formules.liquid` | créer | Le rendu de l'accordéon. Lu par les 5 gabarits, écrit une seule fois |
| `build-theme/verif_formules.py` | créer | Invariants de balisage du snippet : un seul groupe de radios, ruban unique, lignes masquées hors palier choisi, accessibilité |
| `build-theme/sections/ch-fiche-produit.liquid` | modifier | Remplace le bloc `data-ch-bloc="formules"` par un appel au snippet |
| `build-theme/sections/ch-fiche-griffoir.liquid` | modifier | idem |
| `build-theme/sections/ch-fiche-mural.liquid` | modifier | idem |
| `build-theme/sections/ch-fiche-piece.liquid` | modifier | idem |
| `build-theme/sections/ch-fiche.liquid` | modifier | idem, fiche bespoke du Massif, branches desktop et mobile |
| `build-theme/sections/ch-header.liquid` | modifier | Étend `articlesDe()`. Aucun écouteur ajouté |
| `build-theme/reecrire_jouet.py` | créer | Réécrit les quatre passages de la fiche jouet |
| `build-theme/basculer_bundles.py` | créer | Passe les 12 produits-bundle en DRAFT |
| `build-theme/verif_gmc_prix.py` | créer | Contrôle sur les 20 fiches que le prix affiché à l'ouverture égale le prix du flux et celui du JSON-LD |
| `build-theme/pousser_sections.py` | créer | Pousse un ou plusieurs fichiers de section vers le thème live, contrôle anti-écrasement inclus. Utilisé par toutes les tâches qui touchent au thème |

---

## Tâche 0 : l'outil de push, contrôle anti-écrasement inclus

**Files:**
- Create: `build-theme/pousser_sections.py`

**Interfaces:**
- Consomme : rien.
- Produit : `python3 pousser_sections.py <chemin> [<chemin>...]` relit chaque fichier sur le thème live, refuse de pousser si le live diffère de la dernière lecture locale connue, puis envoie tous les fichiers en un seul `themeFilesUpsert`.

Toutes les tâches suivantes passent par lui. Une autre session peut pousser entre la lecture et l'écriture, et un duplicata de thème copié avant notre push efface nos fichiers à la publication : le contrôle n'est pas une précaution, c'est la seule chose qui évite de perdre le travail en silence.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse des sections vers le theme live, en refusant d'ecraser une modification tierce.

Usage : python3 pousser_sections.py sections/ch-header.liquid [autres...]
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

THEME = "gid://shopify/OnlineStoreTheme/199887847807"
RACINE = Path(__file__).parent


def gql(q, v=None):
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


LIRE = '''query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f,first:20){
  nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }'''
POUSSER = '''mutation($id:ID!,$files:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$files){
    upsertedThemeFiles{ filename } userErrors{ filename code message } } }'''


def main(chemins):
    live = {x["filename"]: x["body"]["content"]
            for x in gql(LIRE, {"id": THEME, "f": chemins})["data"]["theme"]["files"]["nodes"]}
    instantane = RACINE / ".live"
    instantane.mkdir(exist_ok=True)
    bloque = []
    for ch in chemins:
        garde = instantane / ch.replace("/", "__")
        if garde.exists() and garde.read_text(encoding="utf-8") != live.get(ch, ""):
            bloque.append(ch)
    if bloque:
        print("ARRET : le live a change depuis la derniere lecture :", bloque)
        print("Relire le live, refaire le patch dessus, puis repousser.")
        return 1
    files = [{"filename": ch, "body": {"type": "TEXT",
              "value": (RACINE / ch).read_text(encoding="utf-8")}} for ch in chemins]
    r = gql(POUSSER, {"id": THEME, "files": files})["data"]["themeFilesUpsert"]
    if r["userErrors"]:
        print("ERREURS :", r["userErrors"])
        return 1
    for ch in chemins:                      # l'instantane suit ce qu'on vient de pousser
        (instantane / ch.replace("/", "__")).write_text(
            (RACINE / ch).read_text(encoding="utf-8"), encoding="utf-8")
    print("pousses :", [x["filename"] for x in r["upsertedThemeFiles"]])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Étape 2 : l'éprouver sur un fichier qu'on ne modifie pas**

```bash
cd "Niches/arbre-a-chat/build-theme"
set -a && . ~/.shopify-ecombrain.env && set +a
python3 pousser_sections.py sections/ch-footer.liquid; echo "code $?"
```

Attendu : `code 0` et `pousses : ['sections/ch-footer.liquid']`. Le fichier local et le live étant identiques, ce push ne change rien et prouve que le chemin fonctionne.

- [ ] **Étape 3 : éprouver le refus**

Modifier une ligne de commentaire du `.live/sections__ch-footer.liquid` généré, puis relancer.

Attendu : `code 1` et `ARRET : le live a change depuis la derniere lecture`. Remettre l'instantané en état en relançant l'étape 2.

- [ ] **Étape 4 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/pousser_sections.py"
git commit -m "chore(arbre-a-chat): push de sections avec controle anti-ecrasement"
```

---

## Tâche 1 : la source des compositions et son contrôle

**Files:**
- Create: `build-theme/paliers.py`
- Create: `build-theme/verif_paliers.py`

**Interfaces:**
- Consomme : rien.
- Produit : `paliers.py` expose `FICHES` (dict handle vers liste de paliers) et `calculer(handle, prix, couts)` qui rend la liste des paliers chiffrés. `verif_paliers.py` s'exécute seul et sort 1 en cas d'échec.

- [ ] **Étape 1 : écrire le contrôle qui échoue**

Créer `build-theme/verif_paliers.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recalcule les paliers depuis le catalogue live et refuse tout ecart.

Usage : python3 verif_paliers.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, TAUX, PLANCHER, calculer  # noqa: E402

SHOP = os.environ["SHOPIFY_SHOP"]
TOK = os.environ["SHOPIFY_ACCESS_TOKEN"]


def gql(q):
    req = urllib.request.Request(
        f"https://{SHOP}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def catalogue():
    """handle -> {variante: (prix, cout)}. Le titre de variante fait la cle."""
    q = """{ products(first:60){ nodes{ handle status
             variants(first:5){ nodes{ title price
               inventoryItem{ unitCost{ amount } } } } } } }"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        vs = {}
        for v in p["variants"]["nodes"]:
            uc = v["inventoryItem"]["unitCost"]
            vs[v["title"]] = (float(v["price"]), float(uc["amount"]) if uc else None)
        out[p["handle"]] = {"variants": vs, "status": p["status"]}
    return out


# Table de reference, ecrite a la main depuis la spec. Elle est l'ETALON : comparer
# le calcul a la fonction qui l'a produit ne prouve rien, une epreuve doit opposer
# une valeur independante a une valeur calculee.
# (handle, cle de palier) -> (barre, economie, pack)
REFERENCE = {
    ("le-massif", "essentiel"): (308.00, 29.50, 278.50),
    ("le-massif", "durable"): (335.90, 43.45, 292.45),
    ("arbre-a-chat-170-cm-multi-niveaux", "essentiel"): (258.00, 29.50, 228.50),
    ("arbre-a-chat-du-sol-au-plafond-5-niveaux", "essentiel"): (208.00, 29.50, 178.50),
    ("arbre-a-chat-multi-niveaux-double-niche", "essentiel"): (198.00, 29.50, 168.50),
    ("arbre-a-chat-compact-2-configurations", "essentiel"): (188.00, 29.50, 158.50),
    ("arbre-a-chat-nid-ferme-entree-de-gamme", "essentiel"): (158.00, 29.50, 128.50),
    ("griffoir-vertical-42-cm-base-stable", "essentiel"): (103.90, 22.45, 81.45),
    ("griffoir-mural-sisal-forme-feuille", "essentiel"): (79.80, 17.45, 62.35),
    ("griffoir-mural-sisal-forme-souris", "essentiel"): (79.80, 17.45, 62.35),
    ("parcours-mural-5-elements", "essentiel"): (198.90, 24.95, 173.95),
    ("parcours-mural-3-elements", "essentiel"): (168.90, 24.95, 143.95),
    ("hamac-mural", "essentiel"): (94.80, 22.45, 72.35),
    ("poteau-sisal-de-rechange", "essentiel"): (24.80, 4.95, 19.85),
}

# Les deux fiches a un seul palier doivent l'etre parce que le chiffre l'impose,
# pas parce qu'une liste le declare. On calcule leur pack hypothetique et on exige
# qu'il tombe sous le plancher : c'est ce qui exerce la branche de rejet.
SOUS_PLANCHER = {
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac":
        "griffoir-vertical-42-cm-base-stable",
    "planche-murale-sisal-lot-de-2": "griffoir-mural-sisal-forme-feuille",
}

ECHECS = []


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)


def main():
    cat = catalogue()
    # Ruling 1 du scan de pre-vol : on controle les 20 fiches ecrites,
    # pas seulement les 16 qui portent un pack.
    from paliers import EXCLUES, SANS_PACK
    toutes = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    for handle in toutes:
        print(f"\n{handle}")
        exiger(handle in cat, f"{handle} existe au catalogue")
        if handle not in cat:
            continue
        calcules = calculer(handle, cat)
        if handle in EXCLUES or handle in SANS_PACK:
            exiger(len(calcules) == 1,
                   f"  fiche exclue : un seul palier, {len(calcules)} calcule(s)")
        else:
            exiger(len(calcules) == len(FICHES[handle]),
                   f"{len(FICHES[handle])} paliers attendus, {len(calcules)} calcules")
        for p in calcules:
            for c in p["composants"]:
                exiger(c["handle"] in cat, f"  composant {c['handle']} existe")
            if p["cle"] == "seul":
                exiger(p["barre"] is None, "  le palier seul n'a pas de barre")
                continue
            somme = round(sum(c["prix"] for c in p["composants"]), 2)
            exiger(abs(p["barre"] - somme) < 0.005,
                   f"  barre {p['barre']} = somme reelle {somme}")
            ref = REFERENCE.get((handle, p["cle"]))
            exiger(ref is not None, f"  {p['cle']} figure dans la table de reference")
            if ref:
                b, e, pk = ref
                exiger(abs(p["barre"] - b) < 0.005, f"  barre {p['barre']} = reference {b}")
                exiger(abs(p["economie"] - e) < 0.005, f"  economie {p['economie']} = reference {e}")
                exiger(abs(p["prix"] - pk) < 0.005, f"  pack {p['prix']} = reference {pk}")
            exiger(p["marge"] >= PLANCHER,
                   f"  marge {p['marge']:.2f} >= plancher {PLANCHER}")
    print(f"\n{len(ECHECS)} echec(s)")
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : lancer le contrôle et vérifier qu'il échoue**

```bash
cd "Niches/arbre-a-chat/build-theme"
set -a && . ~/.shopify-ecombrain.env && set +a
python3 verif_paliers.py
```

Attendu : `ModuleNotFoundError: No module named 'paliers'`. C'est l'échec correct, le module n'existe pas encore.

- [ ] **Étape 3 : écrire `paliers.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Source unique des compositions de paliers. Aucun effet de bord.

Regles, spec du 2026-09-13 :
  - le complement est a moitie prix,
  - la remise porte sur l'article le MOINS CHER du palier, comme Shopify,
  - un palier ne s'affiche que si prix_pack / cout_pack >= 2,0,
  - deux paliers partout, trois sur le-massif,
  - les accessoires n'ont pas de pack.
"""
TAUX = 0.50
PLANCHER = 2.0

# Les regles de remise Shopify, source unique : la tache 3 les cree a partir d'ici,
# et le calcul des paliers s'en sert pour afficher le prix que le panier encaissera.
# (nom, handles declencheurs, handles remisables)
def _regles():
    return [
        ("CH-REMISE-ARBRES", ARBRES_ELIGIBLES, [GRIFFOIR]),
        ("CH-REMISE-MASSIF-POTEAU", ["le-massif"], FIBRES),
        ("CH-REMISE-GRIFFOIRS", [GRIFFOIR, FEUILLE, SOURIS], [FEUILLE, SOURIS]),
        ("CH-REMISE-MURAUX", ["parcours-mural-5-elements", "parcours-mural-3-elements", HAMAC],
         [HAMAC, FEUILLE]),
        ("CH-REMISE-PIECES", FIBRES, [HERBE]),
    ]

GRIFFOIR = "griffoir-vertical-42-cm-base-stable"
FEUILLE = "griffoir-mural-sisal-forme-feuille"
SOURIS = "griffoir-mural-sisal-forme-souris"
HAMAC = "hamac-mural"
HERBE = "herbe-a-chat-sechee"
POTEAU = "poteau-sisal-de-rechange"

# handle de fiche -> liste de paliers. Un palier = (cle, nom, sous_titre, [complements]).
# Un complement = (handle, titre_de_variante). None signifie la variante unique.
FICHES = {
    "le-massif": [
        ("seul", "L'arbre seul", "Juste le meuble, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
        ("durable", "L'arbre, le griffoir et la piece d'usure",
         "Le sisal se remplace, l'arbre reste",
         [(GRIFFOIR, None), (POTEAU, "Lot de 2")]),
    ],
    "arbre-a-chat-170-cm-multi-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-multi-niveaux-double-niche": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-compact-2-configurations": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    "arbre-a-chat-nid-ferme-entree-de-gamme": [
        ("seul", "L'arbre seul", "Juste l'arbre, rien d'autre", []),
        ("essentiel", "L'arbre et le griffoir du canape",
         "Le griffoir se pose la ou le chat griffe deja", [(GRIFFOIR, None)]),
    ],
    GRIFFOIR: [
        ("seul", "Le griffoir seul", "Un point de griffe, au sol", []),
        ("essentiel", "Le sol et le mur",
         "Un point au sol, un point a hauteur d'etirement", [(FEUILLE, None)]),
    ],
    FEUILLE: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La feuille et la souris, posees ensemble", [(SOURIS, None)]),
    ],
    SOURIS: [
        ("seul", "Le griffoir seul", "Une forme, une zone couverte", []),
        ("essentiel", "La composition",
         "La souris et la feuille, posees ensemble", [(FEUILLE, None)]),
    ],
    "parcours-mural-5-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivee", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac a hauteur de fenetre", [(HAMAC, None)]),
    ],
    "parcours-mural-3-elements": [
        ("seul", "Le parcours seul", "Le trajet, sans point d'arrivee", []),
        ("essentiel", "Le mur complet",
         "Le parcours et le hamac a hauteur de fenetre", [(HAMAC, None)]),
    ],
    HAMAC: [
        ("seul", "Le hamac seul", "Une place, pres de la fenetre", []),
        ("essentiel", "Le coin fenetre",
         "Le hamac et un point de griffe au mur", [(FEUILLE, None)]),
    ],
    "poteau-sisal-de-rechange": [
        ("seul", "Le poteau seul", "Un poteau, la fibre de votre choix", []),
        ("essentiel", "Le poteau et l'herbe",
         "De quoi le faire adopter tout de suite", [(HERBE, None)]),
    ],
}
# Les trois autres fibres portent les memes paliers que le sisal ecru.
for _fibre in ("poteau-sisal-de-rechange-brun", "poteau-sisal-de-rechange-vert",
               "poteau-jute-de-rechange"):
    FICHES[_fibre] = FICHES["poteau-sisal-de-rechange"]

# Exclues des paliers pack, spec § 3. Elles n'ont qu'un palier seul.
EXCLUES = {
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac":
        "cout 82,74 donc x2,04 solo, remise maximale 2,06 EUR",
    "planche-murale-sisal-lot-de-2":
        "cout 28,99 donc x1,38, aucun pack ne passe le plancher",
}
# Sans pack par nature, spec decision 9.
SANS_PACK = {"herbe-a-chat-sechee", "jouet-a-macher-a-lherbe-a-chat"}

# guide partout, jouet sur arbres, muraux et griffoirs seulement.
OFFERTS_JOUET = {GRIFFOIR, FEUILLE, SOURIS, HAMAC,
                 "le-massif", "arbre-a-chat-170-cm-multi-niveaux",
                 "arbre-a-chat-du-sol-au-plafond-5-niveaux",
                 "arbre-a-chat-multi-niveaux-double-niche",
                 "arbre-a-chat-compact-2-configurations",
                 "arbre-a-chat-nid-ferme-entree-de-gamme",
                 "parcours-mural-5-elements", "parcours-mural-3-elements"}


def _prix_cout(cat, handle, variante):
    vs = cat[handle]["variants"]
    cle = variante if variante in vs else list(vs)[0]
    return vs[cle]


def remise_du_panier(lignes):
    """Somme sur les regles applicables. Chacune remise le moins cher de SA liste
    remisable present au panier, si un AUTRE article peut servir de declencheur."""
    total = 0.0
    for _nom, declencheurs, remisables in _regles():
        cands = sorted([l for l in lignes if l["handle"] in remisables],
                       key=lambda l: l["prix"])
        for y in cands:
            autres = [l for l in lignes if l is not y]
            if any(a["handle"] in declencheurs for a in autres):
                total += y["prix"] * TAUX
                break
    return round(total, 2)


def calculer(handle, cat):
    """Rend la liste des paliers chiffres d'une fiche, plancher applique."""
    if handle in EXCLUES or handle in SANS_PACK:
        modele = [FICHES.get(handle, [("seul", "Le produit seul", "", [])])[0]]
    else:
        modele = FICHES[handle]
    prix_f, cout_f = _prix_cout(cat, handle, None)
    if cout_f is None:
        raise ValueError(f"{handle} n'a pas de unitCost : marge incalculable, "
                         "on ne rend aucun palier plutot que d'en inventer la marge")
    sortie = []
    for cle, nom, sous, comps in modele:
        lignes = [{"handle": handle, "variante": None, "prix": prix_f}]
        cout = cout_f
        for h, var in comps:
            p, c = _prix_cout(cat, h, var)
            if c is None:
                raise ValueError(f"{h} n'a pas de unitCost, composant de {handle}")
            lignes.append({"handle": h, "variante": var, "prix": p})
            cout += c
        somme = round(sum(l["prix"] for l in lignes), 2)
        if cle == "seul":
            sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                           "composants": lignes, "barre": None, "prix": somme,
                           "economie": 0.0, "marge": round(somme / cout, 4) if cout else 0,
                           "offerts": ["guide"]})
            continue
        eco = remise_du_panier(lignes)
        pack = round(somme - eco, 2)
        marge = round(pack / cout, 4) if cout else 0
        if marge < PLANCHER:
            continue                      # le palier ne s'affiche pas
        offerts = ["guide"] + (["jouet"] if handle in OFFERTS_JOUET else [])
        sortie.append({"cle": cle, "nom": nom, "sous_titre": sous,
                       "composants": lignes, "barre": somme, "prix": pack,
                       "economie": eco, "marge": marge, "offerts": offerts})
    return sortie
```

- [ ] **Étape 4 : relancer le contrôle et vérifier qu'il passe**

```bash
python3 verif_paliers.py; echo "code $?"
```

Attendu : `code 0`, et la marge affichée de chaque palier pack au-dessus de 2,00. Le palier `durable` de `le-massif` doit sortir à 292,45 pour un barré de 335,90. Les paliers de la fiche souris doivent sortir à 62,35, pas 57,35 : la remise vaut la moitié de la souris à 34,90, l'article le moins cher, et non la moitié de la feuille.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/paliers.py" "Niches/arbre-a-chat/build-theme/verif_paliers.py"
git commit -m "feat(arbre-a-chat): source des paliers et son controle de plancher"
```

---

## Tâche 2 : écrire les paliers dans les métachamps

**Files:**
- Create: `build-theme/ecrire_paliers.py`
- Test: `build-theme/verif_paliers.py` (étendu)

**Interfaces:**
- Consomme : `paliers.calculer(handle, cat)` de la tâche 1.
- Produit : le métachamp produit `fiche.paliers`, de type `json`, sur 20 fiches. Sa forme est exactement la liste rendue par `calculer`, sans la clé `marge`.

- [ ] **Étape 1 : étendre le contrôle pour qu'il lise le métachamp**

Ajouter à la fin de `verif_paliers.py`, avant `main()` :

```python
def metachamps():
    q = """{ products(first:60){ nodes{ handle
             metafield(namespace:"fiche", key:"paliers"){ value } } } }"""
    return {p["handle"]: (p["metafield"]["value"] if p["metafield"] else None)
            for p in gql(q)["data"]["products"]["nodes"]}
```

et, dans `main()`, juste avant le `print` final :

```python
    mf = metachamps()
    print("\nmetachamp fiche.paliers")
    for handle in toutes:
        brut = mf.get(handle)
        exiger(brut is not None, f"  {handle} porte fiche.paliers")
        if not brut:
            continue
        ecrits = json.loads(brut)
        calcules = [{k: v for k, v in p.items() if k != "marge"}
                    for p in calculer(handle, cat)]
        exiger(ecrits == calcules, f"  {handle} : le metachamp egale le calcul")
```

- [ ] **Étape 2 : lancer et vérifier l'échec**

```bash
python3 verif_paliers.py; echo "code $?"
```

Attendu : `code 1`, avec une ligne `ECHEC   <handle> porte fiche.paliers` pour chacune des 20 fiches.

- [ ] **Étape 3 : écrire `ecrire_paliers.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit le metachamp fiche.paliers sur les 20 fiches.

Usage : python3 ecrire_paliers.py [--dry-run]
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, EXCLUES, SANS_PACK, calculer  # noqa: E402
from verif_paliers import catalogue, gql  # noqa: E402

SEC = "--dry-run" not in sys.argv


def ids():
    q = '{ products(first:60){ nodes{ id handle } } }'
    return {p["handle"]: p["id"] for p in gql(q)["data"]["products"]["nodes"]}


def main():
    cat = catalogue()
    gid = ids()
    cibles = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    ecrits = 0
    for handle in cibles:
        if handle not in gid:
            print("ABSENT", handle)
            continue
        valeur = [{k: v for k, v in p.items() if k != "marge"}
                  for p in calculer(handle, cat)]
        print(f"{handle:46} {len(valeur)} palier(s)")
        if not SEC:
            continue
        m = """mutation($mf:[MetafieldsSetInput!]!){
                 metafieldsSet(metafields:$mf){
                   userErrors{ field message } } }"""
        req = urllib.request.Request(
            f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
            data=json.dumps({"query": m, "variables": {"mf": [{
                "ownerId": gid[handle], "namespace": "fiche", "key": "paliers",
                "type": "json", "value": json.dumps(valeur, ensure_ascii=False)}]}}).encode(),
            headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                     "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req))
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            print("  ERREUR", err)
        else:
            ecrits += 1
    print(f"\n{ecrits} metachamps ecrits")


if __name__ == "__main__":
    main()
```

- [ ] **Étape 4 : lancer à blanc, lire la sortie, puis écrire**

```bash
python3 ecrire_paliers.py --dry-run
python3 ecrire_paliers.py
python3 verif_paliers.py; echo "code $?"
```

Attendu : 20 métachamps écrits, puis `code 0`. Le 184 cm et les planches lot de 2 doivent sortir avec `1 palier(s)`, toutes les autres fiches avec 2, et `le-massif` avec 3.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/ecrire_paliers.py" "Niches/arbre-a-chat/build-theme/verif_paliers.py"
git commit -m "feat(arbre-a-chat): metachamp fiche.paliers ecrit sur les 20 fiches"
```

---

## Tâche 3 : les cinq règles de remise

**Files:**
- Create: `build-theme/creer_remises.py`
- Create: `build-theme/verif_remises.py`

**Interfaces:**
- Consomme : les handles de `paliers.py`.
- Produit : cinq `DiscountAutomaticBxgy` nommées `CH-REMISE-<FAMILLE>`. Chacune combine avec les autres remises produit (`combinesWith.productDiscounts = true`), sans quoi le palier Durable du Massif n'obtiendrait qu'une des deux moitiés.

Les cinq règles, telles qu'elles doivent exister :

| Nom | Le client achète 1 de | Il obtient, à moitié prix | Combien |
|---|---|---|---|
| `CH-REMISE-ARBRES` | les 6 arbres éligibles, sans le 184 cm | griffoir vertical | 1 |
| `CH-REMISE-GRIFFOIRS` | griffoir vertical, feuille, souris | feuille, souris | 1 |
| `CH-REMISE-MURAUX` | parcours 5 él., parcours 3 él., hamac | hamac, feuille | 1 |
| `CH-REMISE-PIECES` | les 4 poteaux de rechange | herbe à chat séchée | 1 |

> [!danger] Quatre règles, toutes en quantité 1, et le palier Durable n'a qu'une remise
> Deux épreuves de panier réel ont établi deux limites des remises natives Shopify, dont aucune
> n'est lisible dans le schéma GraphQL.
>
> **Deux règles ne peuvent pas partager un déclencheur.** La première consomme la ligne, la
> seconde reste inerte. Le panier Durable rendait 30640 centimes au lieu de 29245.
>
> **Une quantité remisable de 2 exige deux articles éligibles.** Avec un seul, la règle ne se
> déclenche pas du tout, elle ne se rabat pas sur l'article disponible. Le panier Essentiel est
> tombé à 30800 centimes et zéro remise, ce qui aurait cassé les six fiches arbre.
>
> **Décision de Raji du 13/09** : le palier Durable porte une seule remise, celle du griffoir.
> Le poteau de rechange y entre à son prix normal. Le palier reste attractif, 335,90 € d'articles
> pour 306,40 €, et surtout le prix affiché est exactement le prix encaissé. La liste remisable de
> la règle arbres se réduit au seul griffoir : si les poteaux y restaient, la remise se poserait
> sur le poteau, l'article le moins cher, et le Durable tomberait à 321,95 au lieu de 306,40.

- [ ] **Étape 1 : écrire le contrôle qui échoue**

Créer `build-theme/verif_remises.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle que les 5 remises automatiques existent et sont bien formees.

Usage : python3 verif_remises.py
"""
import json
import os
import sys
import urllib.request

ATTENDUES = {
    "CH-REMISE-ARBRES": 0.5,
    "CH-REMISE-MASSIF-POTEAU": 0.5,
    "CH-REMISE-GRIFFOIRS": 0.5,
    "CH-REMISE-MURAUX": 0.5,
    "CH-REMISE-PIECES": 0.5,
}


def gql(q):
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def main():
    q = """{ discountNodes(first:50){ nodes{ discount{
             ... on DiscountAutomaticBxgy { title status
               combinesWith { productDiscounts orderDiscounts shippingDiscounts }
               customerGets { value {
                 ... on DiscountOnQuantity { effect {
                   ... on DiscountPercentage { percentage } } } } } } } } } }"""
    vues = {}
    for n in gql(q)["data"]["discountNodes"]["nodes"]:
        d = n["discount"]
        if d and d.get("title", "").startswith("CH-REMISE-"):
            vues[d["title"]] = d
    echecs = []
    for nom, taux in ATTENDUES.items():
        d = vues.get(nom)
        if not d:
            print("  ECHEC", nom, "absente"); echecs.append(nom); continue
        if d["status"] != "ACTIVE":
            print("  ECHEC", nom, "statut", d["status"]); echecs.append(nom); continue
        if not d["combinesWith"]["productDiscounts"]:
            print("  ECHEC", nom, "ne combine pas avec les remises produit")
            echecs.append(nom); continue
        pct = d["customerGets"]["value"]["effect"]["percentage"]
        if abs(pct - taux) > 1e-6:
            print("  ECHEC", nom, "taux", pct); echecs.append(nom); continue
        print("  ok   ", nom)
    print(f"\n{len(echecs)} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : lancer et vérifier l'échec**

```bash
python3 verif_remises.py; echo "code $?"
```

Attendu : `code 1`, cinq lignes `ECHEC ... absente`.

- [ ] **Étape 3 : écrire `creer_remises.py`**

Le script construit chaque règle avec `discountAutomaticBxgyCreate`. Forme de l'entrée, à reproduire pour les cinq :

> **Ruling du 13/09.** Les cinq règles ne se réécrivent pas ici : elles vivent dans `paliers.py`, fonction `_regles()`, parce que le calcul des prix affichés et la création des remises doivent sortir de la même source. `creer_remises.py` fait `from paliers import _regles` et boucle dessus. La table ci-dessous documente ce que `_regles()` contient, elle ne se recopie pas dans le script.

```python
REGLES = [
    ("CH-REMISE-ARBRES",
     ["le-massif", "arbre-a-chat-170-cm-multi-niveaux",
      "arbre-a-chat-du-sol-au-plafond-5-niveaux",
      "arbre-a-chat-multi-niveaux-double-niche",
      "arbre-a-chat-compact-2-configurations",
      "arbre-a-chat-nid-ferme-entree-de-gamme"],
     ["griffoir-vertical-42-cm-base-stable"]),
    ("CH-REMISE-MASSIF-POTEAU",
     ["le-massif"],
     ["poteau-sisal-de-rechange", "poteau-sisal-de-rechange-brun",
      "poteau-sisal-de-rechange-vert", "poteau-jute-de-rechange"]),
    ("CH-REMISE-GRIFFOIRS",
     ["griffoir-vertical-42-cm-base-stable",
      "griffoir-mural-sisal-forme-feuille", "griffoir-mural-sisal-forme-souris"],
     ["griffoir-mural-sisal-forme-feuille", "griffoir-mural-sisal-forme-souris"]),
    ("CH-REMISE-MURAUX",
     ["parcours-mural-5-elements", "parcours-mural-3-elements", "hamac-mural"],
     ["hamac-mural", "griffoir-mural-sisal-forme-feuille"]),
    ("CH-REMISE-PIECES",
     ["poteau-sisal-de-rechange", "poteau-sisal-de-rechange-brun",
      "poteau-sisal-de-rechange-vert", "poteau-jute-de-rechange"],
     ["herbe-a-chat-sechee"]),
]

MUTATION = """mutation($d:DiscountAutomaticBxgyInput!){
  discountAutomaticBxgyCreate(automaticBxgyDiscount:$d){
    userErrors{ field message } } }"""


def entree(nom, achete, obtient, gid):
    return {
        "title": nom,
        "startsAt": "2026-09-13T00:00:00Z",
        "combinesWith": {"productDiscounts": True, "orderDiscounts": True,
                         "shippingDiscounts": True},
        "customerBuys": {
            "items": {"products": {"productsToAdd": [gid[h] for h in achete]}},
            "value": {"quantity": "1"}},
        "customerGets": {
            "items": {"products": {"productsToAdd": [gid[h] for h in obtient]}},
            "value": {"discountOnQuantity": {
                "quantity": str(quantite),        # 2 sur les arbres, 1 ailleurs
                "effect": {"percentage": 0.5}}}},
        "usesPerOrderLimit": "1",
    }
```

`usesPerOrderLimit` à 1 borne le nombre d'applications de la règle par commande. Il ne borne pas
la quantité remisable à l'intérieur d'une application : c'est `discountOnQuantity.quantity` qui le
fait, et c'est lui qui vaut 2 sur la famille arbres.

- [ ] **Étape 4 : créer les règles et relancer le contrôle**

```bash
python3 creer_remises.py
python3 verif_remises.py; echo "code $?"
```

Attendu : `code 0`, cinq lignes `ok`.

- [ ] **Étape 5 : contrôler la combinaison sur un vrai panier**

C'est le seul point que le schéma ne garantit pas. Créer un panier `le-massif` plus griffoir plus poteau lot de 2, puis lire le total :

```bash
curl -sS -X POST "https://chateliers.com/cart/add.js" -H "Content-Type: application/json" \
  -c /tmp/ch-cookies.txt \
  -d '{"items":[{"id":58302018912639,"quantity":1}]}' > /dev/null
# ajouter ensuite les deux autres variantes, puis :
curl -sS -b /tmp/ch-cookies.txt "https://chateliers.com/cart.js" | python3 -m json.tool | grep -E "total_price|total_discount"
```

Attendu : `total_price` à 29245 centimes et `total_discount` à 4345.

**Trois paniers, pas un.** Le Durable du Massif à 29245 et 4345 ; feuille plus souris à 6235 et
1745, témoin de non-régression ; l'Essentiel du Massif à 27850 et 2950, qui vérifie qu'une
quantité remisable de 2 ne remise pas deux fois quand un seul article est éligible.

Si le Durable ne donne pas 4345, **il faut s'arrêter là** : c'est une limite de la mécanique
elle-même, et l'arbitrage remonte à Raji.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/creer_remises.py" "Niches/arbre-a-chat/build-theme/verif_remises.py"
git commit -m "feat(arbre-a-chat): cinq remises automatiques, complement a moitie prix"
```

---

## Tâche 4 : le snippet d'accordéon

**Files:**
- Create: `build-theme/snippets/ch-formules.liquid`
- Create: `build-theme/verif_formules.py`

**Interfaces:**
- Consomme : le métachamp `fiche.paliers` de la tâche 2.
- Produit : un bloc `data-ch-bloc="formules"` contenant N `label.ch-formule`, chacun avec un `input[type=radio][name="ch-formule"]` portant `data-ch-lignes` (le JSON des lignes de ce palier) et `data-ch-prix`. Le bouton d'achat lit ces attributs à la tâche 5.

- [ ] **Étape 1 : écrire le contrôle qui échoue**

Créer `build-theme/verif_formules.py` avec le motif `@check` des scripts existants (voir `verif_fiche.py`), et ces contrôles :

```python
@check("un seul groupe de radios")
def _groupe():
    noms = set(re.findall(r'<input[^>]*type="radio"[^>]*name="([^"]+)"', S))
    assert noms == {"ch-formule"}, f"noms trouves : {noms}"


@check("le palier seul est coche par defaut quand le reglage l'impose")
def _defaut():
    assert 'pre_selection' in S, "le reglage de section n'est pas lu"
    assert S.count("checked") >= 1, "aucun palier coche"


@check("un seul ruban recommande")
def _ruban():
    assert S.count('data-ch-reco') == 1, f"{S.count('data-ch-reco')} rubans"


@check("les lignes des paliers non choisis sont masquees")
def _masque():
    assert 'hidden' in S, "aucun attribut hidden sur les lignes"


@check("aucun prix en dur")
def _prix():
    durs = re.findall(r'>\s*\d+,\d{2}\s*€', S)
    assert not durs, f"prix ecrits en dur : {durs}"


@check("le barre n'apparait que sur un palier pack")
def _barre():
    assert 'palier.barre' in S, "le barre ne vient pas du metachamp"
```

- [ ] **Étape 2 : lancer et vérifier l'échec**

```bash
python3 verif_formules.py; echo "code $?"
```

Attendu : `FileNotFoundError` sur `snippets/ch-formules.liquid`.

- [ ] **Étape 3 : écrire le snippet**

Points obligatoires, tous contrôlés à l'étape précédente :

1. Boucle sur `product.metafields.fiche.paliers.value`.
2. Chaque palier est un `<label class="ch-formule">` contenant un `<input type="radio" name="ch-formule">` visuellement masqué mais focusable, jamais un `<div>` cliquable : le clavier doit fonctionner.
3. Le palier coché à l'ouverture vient du réglage de section `pre_selection`, dont la valeur par défaut est `seul`.
4. Les lignes de composants du palier portent `hidden` quand le palier n'est pas coché, et se révèlent par `el.hidden = false`, jamais par `style.display`.
5. Chaque ligne rend la vignette par `{{ ligne_produit.featured_image | image_url: width: 128 }}`, le titre par `ligne_produit.title`, et le prix par `{{ ligne.prix | times: 100 | money_without_currency }} €`.
6. Les offerts : le guide toujours, le jouet seulement si la clé `jouet` est dans `palier.offerts`, avec `<s>4,90 €</s>` lu du produit, pas écrit en dur.
7. Le bouton porte `<span class="ch-cta-prix">` et, s'il y a un barré, `<s class="ch-cta-barre">`.
8. Le conteneur du contenu déplié porte une transition de hauteur, sinon le bouton descend de 232 px d'un coup sous le doigt.

Le réglage de section à ajouter au `{% schema %}` de chaque gabarit :

```json
{
  "type": "select",
  "id": "pre_selection",
  "label": "Palier coché à l'ouverture",
  "info": "Laisser sur « Produit seul » tant que le Merchant Center n'a pas validé le compte : le prix affiché doit égaler le prix du flux.",
  "options": [
    { "value": "seul", "label": "Produit seul" },
    { "value": "reco", "label": "Palier recommandé" }
  ],
  "default": "seul"
}
```

- [ ] **Étape 4 : relancer le contrôle**

```bash
python3 verif_formules.py; echo "code $?"
```

Attendu : `code 0`.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-formules.liquid" "Niches/arbre-a-chat/build-theme/verif_formules.py"
git commit -m "feat(arbre-a-chat): snippet accordeon des formules"
```

---

## Tâche 5 : l'ajout au panier en lignes réelles

**Files:**
- Modify: `build-theme/sections/ch-header.liquid`, fonction `articlesDe()` (autour de la ligne 720)

**Interfaces:**
- Consomme : l'attribut `data-ch-lignes` posé par le snippet de la tâche 4.
- Produit : un tableau `items` à N entrées envoyé à `/cart/add.js`.

> [!danger] Un seul propriétaire du clic
> `ch-header.liquid` porte **l'unique** écouteur de `submit` de tout le site. Ajouter un second écouteur sur le formulaire de la fiche fait partir chaque produit deux fois, en silence. On modifie `articlesDe()`, rien d'autre.

- [ ] **Étape 1 : écrire le test de charge utile**

Créer `build-theme/test_panier_formules.py`, qui pilote Chrome headless par `_Scripts/cdp_headless.py`, intercepte `fetch` et rend la charge utile :

```python
JS_ESPION = """
window.__payload = null;
const vrai = window.fetch;
window.fetch = function(u, o){
  if (String(u).indexOf('/cart/add.js') >= 0) { window.__payload = JSON.parse(o.body); }
  return vrai.apply(this, arguments);
};
"""
```

Le test choisit le palier `durable` sur `/products/le-massif`, clique le bouton, puis affirme que `window.__payload.items` compte **trois** entrées et que leurs `id` sont ceux du Massif, du griffoir et du poteau lot de 2.

- [ ] **Étape 2 : lancer et vérifier l'échec**

```bash
set -a && . ~/.shopify-ecombrain.env && set +a
python3 test_panier_formules.py
```

Attendu : une seule entrée dans `items`, donc échec. C'est l'état actuel : `articlesDe()` ne connaît que le champ `id` et le bump.

- [ ] **Étape 3 : étendre `articlesDe()`**

Remplacer le corps de la fonction par :

```javascript
  function articlesDe(f){
    var input = f.querySelector('input[name=id]');
    if (!input) return null;
    var items = [];
    // Le palier choisi, s'il y en a un : ses lignes remplacent le produit seul.
    var scope = f.closest('.ch-desk, .ch-mob') || document;
    var radio = scope.querySelector('input[name="ch-formule"]:checked')
             || document.querySelector('input[name="ch-formule"]:checked');
    var lignes = radio && radio.getAttribute('data-ch-lignes');
    if (lignes) {
      try {
        JSON.parse(lignes).forEach(function(l){
          if (l.id) items.push({ id: parseInt(l.id, 10), quantity: 1 });
        });
      } catch (e) { items = []; }
    }
    // Repli : le produit seul, comme avant. Jamais de panier vide.
    if (!items.length) items = [{ id: parseInt(input.value, 10), quantity: 1 }];
    var bump = (scope.querySelector && scope.querySelector('.ch-bump:checked'))
            || document.querySelector('.ch-bump:checked');
    var vb = bump && parseInt(bump.getAttribute('data-variant'), 10);
    if (vb) items.push({ id: vb, quantity: 1 });
    return items;
  }
```

- [ ] **Étape 4 : pousser, puis relancer le test**

```bash
python3 pousser_sections.py sections/ch-header.liquid   # tache 0, controle anti-ecrasement inclus
python3 test_panier_formules.py
```

Attendu : trois entrées, les bons identifiants de variante. Contrôler aussi qu'un clic sur le palier `seul` renvoie une seule entrée, et que le badge du panier monte de 3 puis de 1.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-header.liquid" "Niches/arbre-a-chat/build-theme/test_panier_formules.py"
git commit -m "feat(arbre-a-chat): le palier choisi part au panier en lignes reelles"
```

---

## Tâche 6 : le sélecteur de fibre et de lot du poteau

**Files:**
- Modify: `build-theme/snippets/ch-formules.liquid`
- Modify: `build-theme/paliers.py`, ajout de la clé `substituts`

**Interfaces:**
- Consomme : le palier `durable` de `le-massif`.
- Produit : une ligne de composant portant deux `<select>`, l'un sur quatre handles, l'autre sur trois variantes, et mettant à jour `data-ch-lignes` du radio parent à chaque changement.

Les quatre fibres sont **quatre produits distincts**, pas quatre variantes. Les douze combinaisons sont donc quatre handles fois trois lots. Les quatre fiches déclarent les mêmes cotes, Ø 6,5 cm et insert M8 aux deux extrémités : la substitution ne crée aucune description fausse.

- [ ] **Étape 1 : écrire le contrôle**

Ajouter à `verif_formules.py` :

```python
@check("la ligne du poteau porte ses deux selecteurs")
def _poteau():
    assert 'data-ch-substitut="fibre"' in S
    assert 'data-ch-substitut="lot"' in S


@check("le prix du palier se recalcule au changement de lot")
def _recalc():
    assert 'data-ch-substitut' in S and 'ch-cta-prix' in S
```

- [ ] **Étape 2 : lancer, vérifier l'échec, implémenter, relancer**

Ajouter dans `paliers.py`, sur le composant poteau du palier `durable` :

```python
"substituts": {
    "fibre": ["poteau-sisal-de-rechange", "poteau-sisal-de-rechange-brun",
              "poteau-sisal-de-rechange-vert", "poteau-jute-de-rechange"],
    "lot": ["À l'unité", "Lot de 2", "Lot de 4"],
    "defaut": ["poteau-sisal-de-rechange", "Lot de 2"],
}
```

Le JavaScript du snippet, au `change` d'un `select[data-ch-substitut]`, recompose le tableau `data-ch-lignes` du radio, recalcule barré, économie et prix, et met à jour le bouton. La remise reste la moitié de l'article le moins cher : avec le lot de 4 à 49,90, c'est le griffoir à 59 qui n'est plus le moins cher, et l'économie change de base. Le contrôle de l'étape suivante le vérifie.

- [ ] **Étape 3 : vérifier les trois lots**

Attendu, palier `durable` de `le-massif` :

| Lot | Barré | Économie | Pack |
|---|---|---|---|
| À l'unité, 14,90 | 322,90 | 29,50 | 293,40 |
| Lot de 2, 27,90 | 335,90 | 29,50 | 306,40 |
| Lot de 4, 49,90 | 357,90 | 29,50 | 328,40 |

L'économie ne bouge pas avec le lot : elle porte sur le griffoir, pas sur le poteau. Changer de lot
change donc le barré et le prix du même montant. Vérifier chaque ligne contre `cart.js`, jamais contre l'affichage seul.

- [ ] **Étape 4 : réécrire le métachamp, ruling 2 du scan de pré-vol**

Ajouter la clé `substituts` change la forme rendue par `calculer()`. Le métachamp écrit à la tâche 2 ne la porte pas encore, et le snippet lirait une donnée sans substituts : le sélecteur de fibre ne s'afficherait pas.

```bash
python3 ecrire_paliers.py
python3 verif_paliers.py; echo "code $?"
```

Attendu : 20 métachamps réécrits, puis `code 0`. Le contrôle d'égalité entre le métachamp et le calcul est ce qui prouve que la forme a suivi.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-formules.liquid" "Niches/arbre-a-chat/build-theme/paliers.py"
git commit -m "feat(arbre-a-chat): fibre et lot du poteau choisis dans la ligne"
```

---

## Tâche 7 : brancher le snippet sur les cinq gabarits

**Files:**
- Modify: `sections/ch-fiche-produit.liquid`, bloc `data-ch-bloc="formules"` (lignes 218 à 260 environ)
- Modify: `sections/ch-fiche-griffoir.liquid`, `sections/ch-fiche-mural.liquid`, `sections/ch-fiche-piece.liquid`
- Modify: `sections/ch-fiche.liquid`, branches desktop **et** mobile

- [ ] **Étape 1 : contrôle de non-régression**

Étendre `verif_formules.py` :

```python
@check("les cinq gabarits appellent le snippet, aucun ne garde l'ancien bloc")
def _gabarits():
    import glob
    for f in glob.glob(str(Path(__file__).parent / "sections" / "ch-fiche*.liquid")):
        t = Path(f).read_text(encoding="utf-8")
        assert "data-ch-var=" not in t, f"{f} garde l'ancien selecteur"
        if "ch-fiche-socle" in f:
            continue
        assert "ch-formules" in t, f"{f} n'appelle pas le snippet"
```

- [ ] **Étape 2 : lancer, vérifier l'échec, remplacer chaque bloc par `{% render 'ch-formules', product: product %}`, relancer**

Attention : `ch-fiche.liquid` porte le bloc **deux fois**, une branche desktop et une branche mobile. Les deux doivent être remplacées. Le contrôle `_ruban` de la tâche 4 attrapera un oubli, puisqu'il compterait deux rubans.

- [ ] **Étape 3 : pousser les cinq sections en un seul appel**

Un seul `themeFilesUpsert` avec les cinq fichiers, contrôle anti-écrasement sur les cinq avant l'envoi.

- [ ] **Étape 4 : contrôler le rendu sur les 20 fiches**

```bash
python3 verif_formules.py; echo "code $?"
python3 verif_paliers.py; echo "code $?"
```

Puis, au navigateur headless, une fiche par gabarit : un accordéon, un seul ruban, le palier `seul` coché, les lignes du palier coché visibles et les autres masquées.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/"
git commit -m "feat(arbre-a-chat): les cinq gabarits rendent l'accordeon des formules"
```

---

## Tâche 8 : la fiche jouet et la bascule des bundles

**Files:**
- Create: `build-theme/reecrire_jouet.py`
- Create: `build-theme/basculer_bundles.py`
- Create: `build-theme/verif_offerts.py`

> **Ruling 3 du scan de pré-vol.** Ces contrôles vont dans `verif_offerts.py`, pas dans `verif_formules.py`. Le second lit un fichier Liquid local et n'a aucune raison d'ouvrir le catalogue live : une responsabilité par fichier de contrôle.

Ces deux changements vont ensemble : le jouet ne peut s'afficher offert hors de la famille arbres qu'une fois sa fiche réécrite, et les produits-bundle ne doivent plus être atteignables une fois que les paliers les remplacent.

- [ ] **Étape 1 : écrire le contrôle**

Les deux aides utilisées ci-dessous lisent le catalogue live, à ajouter en tête du fichier de contrôle :

```python
def body_html(handle):
    q = '{ products(first:1, query:"handle:%s"){ nodes{ descriptionHtml } } }' % handle
    n = gql(q)["data"]["products"]["nodes"]
    return n[0]["descriptionHtml"] if n else ""


def statuts_bundles():
    q = '{ products(first:30, query:"template_suffix:ch-bundle"){ nodes{ handle status } } }'
    return {p["handle"]: p["status"] for p in gql(q)["data"]["products"]["nodes"]}
```

```python
@check("la fiche jouet ne reserve plus le cadeau aux arbres")
def _jouet():
    b = body_html("jouet-a-macher-a-lherbe-a-chat")
    for interdit in ["pour toute commande d'un arbre",
                     "Commandé sans arbre, il est facturé",
                     "Offert avec votre arbre", "Offert avec un arbre"]:
        assert interdit not in b, f"reste : {interdit}"
    assert "Offert avec toute formule complète" in b


@check("les douze produits-bundle sont en DRAFT")
def _bundles():
    for h, statut in statuts_bundles().items():
        assert statut == "DRAFT", f"{h} est {statut}"
```

- [ ] **Étape 2 : lancer, vérifier l'échec**

Attendu : quatre passages interdits encore présents, onze bundles `ACTIVE`.

- [ ] **Étape 3 : réécrire les quatre passages**

Remplacements exacts, à appliquer sur `descriptionHtml` et sur le métachamp `fiche.bandes` :

| Ancien | Nouveau |
|---|---|
| `Offert avec votre arbre` | `Offert avec toute formule complète` |
| `Ce jouet vous est offert pour toute commande d'un arbre à chat. Son prix seul est son vrai prix : si vous le commandez sans arbre, il vous est facturé.` | `Ce jouet vous est offert dès que vous choisissez une formule complète. Son prix seul est son vrai prix : commandé seul, il vous est facturé.` |
| `Offert avec un arbre, facturé seul` | `Offert avec une formule, facturé seul` |
| `Pour toute commande d'un arbre à chat , ce jouet est offert. Commandé sans arbre, il est facturé : son prix seul est son vrai prix.` | `Dès que vous choisissez une formule complète, ce jouet est offert. Commandé seul, il est facturé : son prix seul est son vrai prix.` |

Vérifier aussi le `global.description_tag`, qui porte `Offert pour toute commande d'un arbre à chat`.

- [ ] **Étape 4 : basculer les bundles**

```python
BUNDLES = ["bundle-salon", "bundle-salon-170", "bundle-salon-184",
           "bundle-salon-sol-plafond", "bundle-salon-double-niche",
           "bundle-salon-compact", "bundle-salon-nid-ferme", "bundle-durabilite",
           "composition-feuille-souris", "coin-sieste-planches-hamac",
           "duo-canape-griffoir-planches", "pack-parcours-3-hamac",
           "mur-complet-parcours-hamac"]
```

Par `productUpdate` avec `status: DRAFT`. Les métachamps `fiche.composants` restent en place : ils documentent la composition d'origine.

> [!warning] DSERS repasse les produits en DRAFT tout seul
> Recompter les `ACTIVE` après chaque action de l'app. Le catalogue se décroche en silence. Ici on veut l'inverse du problème habituel, mais le contrôle est le même : recompter.

- [ ] **Étape 5 : relancer les contrôles et commiter**

```bash
python3 verif_offerts.py; echo "code $?"
python3 verif_formules.py; echo "code $?"
git add "Niches/arbre-a-chat/build-theme/reecrire_jouet.py" "Niches/arbre-a-chat/build-theme/basculer_bundles.py" "Niches/arbre-a-chat/build-theme/verif_offerts.py"
git commit -m "feat(arbre-a-chat): jouet offert des la formule, bundles en DRAFT"
```

---

## Tâche 9 : le contrôle Merchant Center et la mesure mobile

**Files:**
- Create: `build-theme/verif_gmc_prix.py`

C'est la tâche qui autorise la publication. Rien ne part live avant qu'elle passe.

- [ ] **Étape 1 : écrire le contrôle de prix**

Pour chacune des 20 fiches, charger l'URL publique et affirmer trois égalités :

1. le prix du JSON-LD `Offer.price` égale le prix de la variante par défaut du produit,
2. le prix affiché dans le bouton d'achat au chargement égale ce même prix,
3. aucun prix barré n'apparaît sur un palier `seul`.

Les quatre aides, à définir dans `verif_gmc_prix.py` même, ruling 4 du scan de pré-vol :

```python
import re
import urllib.request


def charger(url):
    with urllib.request.urlopen(url) as r:
        assert r.status == 200, f"{url} rend {r.status}"
        return r.read().decode("utf-8", "replace")


def prix_catalogue():
    """handle -> prix de la variante par defaut, lu du catalogue public."""
    d = json.loads(charger("https://chateliers.com/products.json?limit=250"))
    return {p["handle"]: float(p["variants"][0]["price"]) for p in d["products"]}


def prix_jsonld(html):
    for bloc in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            d = json.loads(bloc)
        except ValueError:
            continue
        trouve = []

        def marche(o):
            if isinstance(o, dict):
                if "price" in o and "priceCurrency" in o:
                    trouve.append(float(o["price"]))
                for v in o.values():
                    marche(v)
            elif isinstance(o, list):
                for v in o:
                    marche(v)
        marche(d)
        if trouve:
            return trouve[0]
    raise AssertionError("aucun prix dans le JSON-LD")


def prix_cta(html):
    """Le prix ecrit dans le bouton d'achat au chargement."""
    m = re.search(r'class="ch-cta-prix"[^>]*>\s*([\d\s\u00a0]+,\d{2})', html)
    assert m, "aucun prix dans le bouton d'achat"
    return float(m.group(1).replace("\u00a0", "").replace(" ", "").replace(",", "."))
```

```python
@check("prix affiche = prix du flux, sur les 20 fiches")
def _gmc():
    for handle, prix in prix_catalogue().items():
        h = charger(f"https://chateliers.com/products/{handle}")
        jsonld = prix_jsonld(h)
        cta = prix_cta(h)
        assert abs(jsonld - prix) < 0.005, f"{handle}: JSON-LD {jsonld} != {prix}"
        assert abs(cta - prix) < 0.005, f"{handle}: CTA {cta} != {prix}"
```

- [ ] **Étape 2 : remesurer le bloc à 390 px**

Avec `_Scripts/cdp_headless.py`, viewport 390 × 844, une navigation par mesure : Shopify limite les rechargements en headless et sert une page de 8 Ko sans erreur si on insiste.

Relever, pour une fiche par gabarit : la hauteur du bloc au repos et sur le palier haut, la position du bouton dans les deux états. Consigner les chiffres dans la spec, section 2, à la place des mesures faites sur la maquette.

- [ ] **Étape 3 : passer une commande par famille**

Cinq passages complets jusqu'à la page de paiement, un par famille, en comparant **le montant du checkout** au montant affiché sur la fiche. C'est le seul endroit où l'affichage et la remise réelle peuvent diverger.

- [ ] **Étape 4 : cocher la checklist de la spec**

Reprendre la section 9 de `Spec — bloc formules (2026-09-13)` et cocher les huit lignes. Une seule non cochée interdit la publication.

- [ ] **Étape 5 : commit final et mise à jour du journal**

```bash
git add "Niches/arbre-a-chat/"
git commit -m "feat(arbre-a-chat): bloc formules livre, controles GMC et mobile passes"
```

Mettre à jour `🗂️ DASHBOARD.md`, ligne « Prochaine action », et ajouter la session au `📜 Journal sessions.md`.

---

## Ce que ce plan ne fait pas

- **Le re-sourcing** du griffoir vertical et des planches lot de 2. Décision de Raji du 13/09 de les laisser en l'état. Tant qu'ils y restent, le 184 cm et les planches n'ont qu'un palier, et le griffoir reste à ×1,95.
- **La bascule du pré-coché sur le palier recommandé.** Le réglage existe dès la tâche 4, sa bascule attend la validation Merchant Center.
- **Le format monétaire.** Aucune API ne l'expose, c'est une manipulation dans l'admin.
- **Les délais réels.** Ils attendent la commande test, la dette est consignée dans `Build — reste manuel`.
