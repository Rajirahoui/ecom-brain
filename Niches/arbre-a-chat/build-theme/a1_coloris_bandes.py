#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les bandes `fiche.bandes` des six coloris de l'arbre 184 cm, derivees du beige.

  python3 a1_coloris_bandes.py --plan      ce qui change par rapport au beige, coloris par coloris
  python3 a1_coloris_bandes.py --ecrire    pose fiche.bandes sur les six DRAFT, puis relit

Le beige (CHAT-A1-184, en ligne) porte des bandes validees. Les coloris en
reprennent la voix, la FAQ et les cotes, avec cinq ecarts :

  1. plus de `src` ni d'`alt` : ces champs pointent des images beige dediees.
     Chaque bande garde seulement `image`, l'indice dans la galerie du coloris,
     posee par `a1_coloris_medias.py` dans le meme ordre que celle du beige ;
  2. plus de poids : le fabricant annonce 10 kg sur Amazon et 17,2 kg sur
     AliExpress, voir la docstring de `fiches_a1_coloris.py` ;
  3. plus d'entretien, pour la meme raison (housses fixes d'un cote, lavables
     de l'autre) ;
  4. le sisal teinte (vert, noir) ne se dit pas « naturel », comme `GRILLE_MATIERE` ;
  5. la ligne Structure dit la couleur relevee dans `specs.matieres` de la
     fiche, et les deux roses citent leurs perchoirs en fleur.

Chaque remplacement exige de trouver sa phrase dans le beige : si le beige
change, le script casse au lieu d'ecrire une bande a moitie adaptee.
"""
import copy
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fiches_a1_coloris import BEIGE, CLES, CONTENU, GRILLE_MATIERE, GRILLE_MATIERE_DEFAUT  # noqa: E402,F401
from interdits import INTERDITS_SITE  # noqa: E402

RACINE = Path(__file__).parent
SAUVEGARDE = RACINE / f"backup-a1-coloris-bandes-{date.today().isoformat()}"
GUIDE = "« Les 7 premiers jours »"   # un titre, pas un chiffre a sourcer
ROSES = ("rose-vert", "rose-bleu")

Q_BANDES = """query($id: ID!){ product(id:$id){ id handle status
  metafield(namespace:"fiche", key:"bandes"){ value } } }"""

Q_COLORIS = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle status
  bandes: metafield(namespace:"fiche", key:"bandes"){ value }
  dimensions: metafield(namespace:"specs", key:"dimensions"){ value }
  matieres: metafield(namespace:"specs", key:"matieres"){ value }
  dimensions_grille: metafield(namespace:"specs", key:"dimensions_grille"){ value }
  matiere: metafield(namespace:"specs", key:"matiere"){ value } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ metafields{ key } userErrors{ field message } } }"""


# ---------------------------------------------------------------- donnees pures

def remplacer(texte, ancien, nouveau):
    if ancien not in texte:
        raise ValueError(f"phrase du beige introuvable : {ancien!r}")
    return texte.replace(ancien, nouveau)


def bande(bandes, type_):
    trouvees = [b for b in bandes if b["type"] == type_]
    if len(trouvees) != 1:
        raise ValueError(f"{len(trouvees)} bande(s) {type_} dans le beige, une attendue")
    return trouvees[0]


def poteaux(specs):
    """« sisal 100 % naturel » ou « sisal teinté vert », lu dans la grille de la fiche."""
    m = re.search(r"poteaux (sisal .+)$", specs["matiere"])
    if not m:
        raise ValueError(f"specs.matiere sans poteaux : {specs['matiere']!r}")
    return m.group(1)


def structure(specs):
    """La couleur de la peluche, telle que `specs.matieres` la donne."""
    tete = specs["matieres"].split(" · ")[0]
    tete = remplacer(tete, "Structure en ", "")
    return tete.replace("revêtement peluche", "peluche")


def teinte(specs):
    return "naturel" not in poteaux(specs)


def adapter(bandes_beige, cle, specs):
    b = copy.deepcopy(bandes_beige)
    for x in b:
        x.pop("src", None)
        x.pop("alt", None)
    sisal = poteaux(specs)
    couleur = cle   # « vert » ou « noir » quand le sisal est teinte

    # Colonnes : les roses ont deux perchoirs en fleur, dont celui du sommet.
    col = bande(b, "colonnes")
    if cle in ROSES:
        col["chapo"] = remplacer(col["chapo"], "Celui-ci en propose deux, plus",
                                 "Celui-ci en propose deux, en forme de fleur, plus")
        haut = [c for c in col["colonnes"] if c[0] == "Tout en haut"]
        if len(haut) != 1:
            raise ValueError("colonne « Tout en haut » introuvable")
        haut[0][1] = remplacer(haut[0][1], "Le plateau du sommet", "Le perchoir en fleur du sommet")

    # Matieres : poids et entretien retires, sisal et peluche du coloris.
    mat = bande(b, "texte_image")
    if teinte(specs):
        mat["titre"] = remplacer(mat["titre"], "Du sisal naturel", f"Du sisal teinté {couleur}")
        mat["chapo"] = remplacer(mat["chapo"], "gainés de sisal 100 % naturel,",
                                 f"gainés de sisal teinté {couleur}, annoncé 100 % sisal par le fabricant,")
    lignes = []
    for k, v in mat["specs"]:
        if "poids" in k.lower() or "kg" in v.lower() or k == "Entretien":
            continue
        if k == "Poteaux":
            v = sisal
        elif k == "Structure":
            v = structure(specs)
        lignes.append([k, v])
        if k == "Poteaux" and cle in ROSES:
            lignes.append(["Perchoirs du haut", "deux, en forme de fleur"])
    if [k for k, _v in lignes if k in ("Poteaux", "Structure")] != ["Poteaux", "Structure"]:
        raise ValueError("grille matieres du beige sans Poteaux ou Structure")
    mat["specs"] = lignes

    # FAQ : les perchoirs des roses.
    if cle in ROSES:
        faq = bande(b, "faq")
        q = faq["questions"][0]
        q[1] = remplacer(q[1], "deux perchoirs et un hamac", "deux perchoirs en forme de fleur et un hamac")
    return b


def chaines(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from chaines(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from chaines(v)


def chiffres_hors_specs(bandes, specs):
    """Les nombres de la copy qui n'apparaissent dans aucun champ specs de la fiche."""
    permis = set(re.findall(r"\d+", " ".join(specs.values())))
    vus = set()
    for t in chaines(bandes):
        vus |= set(re.findall(r"\d+", t.replace(GUIDE, "")))
    return vus - permis


def verifier(bandes, cle, specs):
    pb = []
    tout = "\n".join(chaines(bandes))
    bas = tout.lower()
    for m in ("—", "–", "*"):
        if m in tout:
            pb.append(f"caractere interdit {m!r}")
    pb += [f"chaine interdite {m!r}" for m in INTERDITS_SITE if m in tout]
    if "kg" in bas or "poids" in bas:
        pb.append("poids (kg) present")
    if "housse" in bas:
        pb.append("entretien present")
    if teinte(specs) and "naturel" in bas:
        pb.append("« naturel » sur un sisal teinte")
    if "beige" in bas or "cdn.shopify.com" in bas:
        pb.append("reste du beige")
    for x in bandes:
        if "src" in x or "alt" in x:
            pb.append(f"src/alt sur la bande {x['type']}")
        if "image" in x and not (isinstance(x["image"], int) and 0 <= x["image"] < 10):
            pb.append(f"indice d'image hors galerie : {x['image']!r}")
    hors = chiffres_hors_specs(bandes, specs)
    if hors:
        pb.append(f"chiffres absents des specs : {sorted(hors)}")
    return pb


def a_plat(obj, chemin=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from a_plat(v, f"{chemin}.{k}")
    elif isinstance(obj, list):
        # Une paire [cle, valeur] se repere par sa cle : retirer une ligne de
        # grille ne doit pas faire passer toutes les suivantes pour changees.
        for i, v in enumerate(obj):
            if isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v):
                yield f"{chemin}[{v[0]}]", v[1]
            else:
                yield from a_plat(v, f"{chemin}[{i}]")
    else:
        yield chemin, obj


def diff(avant, apres):
    a, b = dict(a_plat(avant)), dict(a_plat(apres))
    for k in a:
        if k not in b:
            yield f"  - {k} : {str(a[k])[:90]}"
        elif a[k] != b[k]:
            yield f"  ~ {k}\n      beige  : {a[k]}\n      coloris: {b[k]}"
    for k in b:
        if k not in a:
            yield f"  + {k} : {b[k]}"


# ---------------------------------------------------------------- reseau

def lire_beige():
    from shopify import gql
    p = gql(Q_BANDES, {"id": BEIGE})["data"]["product"]
    return json.loads(p["metafield"]["value"])


def lire_coloris():
    from shopify import gql
    out = {}
    for cle in CLES:
        p = gql(Q_COLORIS, {"h": CONTENU[cle]["handle"]})["data"]["productByIdentifier"]
        if not p:
            sys.exit(f"[{cle}] fiche absente : {CONTENU[cle]['handle']}")
        specs = {k: (p[k] or {}).get("value") for k in ("dimensions", "matieres", "dimensions_grille", "matiere")}
        manque = [k for k, v in specs.items() if not v]
        if manque:
            sys.exit(f"[{cle}] specs manquantes : {manque}")
        out[cle] = {"id": p["id"], "status": p["status"], "specs": specs,
                    "bandes": json.loads(p["bandes"]["value"]) if p["bandes"] else None}
    return out


def construire():
    beige = lire_beige()
    fiches = lire_coloris()
    nouvelles, erreurs = {}, []
    for cle in CLES:
        b = adapter(beige, cle, fiches[cle]["specs"])
        pb = verifier(b, cle, fiches[cle]["specs"])
        erreurs += [f"[{cle}] {x}" for x in pb]
        nouvelles[cle] = b
    return beige, fiches, nouvelles, erreurs


def plan():
    beige, fiches, nouvelles, erreurs = construire()
    for cle in CLES:
        f = fiches[cle]
        etat = "aucune" if f["bandes"] is None else (
            "identiques" if f["bandes"] == nouvelles[cle] else "DIFFERENTES, seront remplacees")
        print(f"== {cle}  {CONTENU[cle]['handle']}  {f['status']}  bandes en place : {etat}")
        for ligne in diff(beige, nouvelles[cle]):
            print(ligne)
    print()
    print("controles : " + ("RAS" if not erreurs else "\n  " + "\n  ".join(erreurs)))
    return erreurs


def ecrire():
    from shopify import gql
    print(gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"])
    _beige, fiches, nouvelles, erreurs = construire()
    if erreurs:
        sys.exit("controles en echec, rien d'ecrit :\n  " + "\n  ".join(erreurs))
    pas_draft = [f"{c} ({fiches[c]['status']})" for c in CLES if fiches[c]["status"] != "DRAFT"]
    if pas_draft:
        sys.exit(f"fiche(s) plus en DRAFT, rien d'ecrit : {pas_draft}")
    anciennes = {c: fiches[c]["bandes"] for c in CLES if fiches[c]["bandes"] is not None}
    if anciennes:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "bandes-avant.json").write_text(
            json.dumps(anciennes, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  bandes precedentes sauvees dans {SAUVEGARDE.name}/")
    lot = [{"ownerId": fiches[c]["id"], "namespace": "fiche", "key": "bandes", "type": "json",
            "value": json.dumps(nouvelles[c], ensure_ascii=False)} for c in CLES]
    r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
    if r["userErrors"]:
        sys.exit(f"metafieldsSet : {r['userErrors']}")
    # Relecture : la donnee servie, pas l'accuse de reception.
    relu = lire_coloris()
    ko = [c for c in CLES if relu[c]["bandes"] != nouvelles[c]]
    if ko:
        sys.exit(f"relecture differente sur : {ko}")
    for c in CLES:
        print(f"  {c:11s} {relu[c]['status']}  {len(relu[c]['bandes'])} bandes relues, conformes")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--ecrire" in a:
        ecrire()
    else:
        sys.exit(1 if plan() else 0)
