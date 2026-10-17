#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose le carrousel de chaque coloris de l'arbre 184 cm sur sa fiche DRAFT.

  python3 a1_coloris_medias.py --plan                     etat, fichiers, alts, ce qui serait retire
  python3 a1_coloris_medias.py --ecrire                   les six coloris
  python3 a1_coloris_medias.py --ecrire gris noir         seulement ceux-la

Dix images par coloris, dans `assets/chat-a1-184-<coloris>/`, memes noms et meme
ordre que la serie beige : `fiche.bandes` (a1_coloris_bandes.py) pointe ces
images par leur indice, la galerie doit donc suivre cet ordre exactement.

Les alts partent de ceux du beige, lus par API : la couleur y est inseree,
le sisal teinte (vert, noir) n'y est pas dit naturel, et la synthese perd son
« 10 kg », le poids n'etant pas ecrit (voir `fiches_a1_coloris.py`).

Sequence, par fiche :
  1. televersement des dix PNG par staged upload (jamais de webp : le CDN ne
     le renegocie pas) et rattachement a la fiche ;
  2. attente des dix en READY, sinon arret sans rien retirer ;
  3. productReorderMedia, les dix en tete ;
  4. retrait du SEUL packshot fournisseur pose le 04/10 (`…-packshot.webp`,
     alt « … vue d'ensemble sur fond blanc »), apres relecture de son alt ;
  5. reordonnancement complet d'apres les alts, relu jusqu'a concordance : un
     retrait decale les index absolus.

Refus : fiche hors DRAFT, un des dix fichiers absent ou pas en PNG, ou une
galerie qui porte autre chose que ce packshot. Un media inattendu se
documente, il ne se supprime pas.
"""
import json
import re
import struct
import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fiches_a1_coloris import BEIGE, CLES, CONTENU, GRILLE_MATIERE  # noqa: E402

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SAUVEGARDE = RACINE / f"backup-a1-coloris-medias-{date.today().isoformat()}"
FICHIERS = ["01-packshot.png", "02-salon.png", "03-matiere.png", "04-stabilite.png",
            "05-hauteur.png", "06-niche.png", "07-sisal.png", "08-pieces.png",
            "09-synthese.png", "10-carton.png"]
DOSSIER = {"gris": "gris", "anthracite": "anthracite", "vert": "vert",
           "rose-vert": "rose-vert", "rose-bleu": "rose-bleu", "noir": "noir"}
# La peluche dominante, telle que `specs.matieres` la nomme (verifie par alts()).
PELUCHE = {"gris": "gris clair", "anthracite": "gris anthracite", "vert": "verte",
           "rose-vert": "rose", "rose-bleu": "rose", "noir": "noire"}

Q_BEIGE = """query($id: ID!){ product(id:$id){
  media(first:30){ nodes{ id alt ... on MediaImage{ image{ url } } } } } }"""

Q_FICHE = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle status
  media(first:30){ nodes{ id alt status mediaContentType ... on MediaImage{ image{ url } } } } } }"""

Q_UN = """query($id: ID!){ product(id:$id){ status
  media(first:30){ nodes{ id alt status ... on MediaImage{ image{ url } } } } } }"""

M_STAGED = """mutation($input:[StagedUploadInput!]!){
  stagedUploadsCreate(input:$input){
    stagedTargets{ url resourceUrl parameters{ name value } }
    userErrors{ field message } } }"""

M_MEDIA = """mutation($id: ID!, $media:[CreateMediaInput!]!){
  productUpdate(product:{id:$id}, media:$media){
    product{ media(first:30){ nodes{ id alt } } } userErrors{ field message } } }"""

M_REORDER = """mutation($id: ID!, $moves:[MoveInput!]!){
  productReorderMedia(id:$id, moves:$moves){ userErrors{ field message } } }"""

M_SUPPR = """mutation($id: ID!, $mediaIds:[ID!]!){
  productDeleteMedia(productId:$id, mediaIds:$mediaIds){
    deletedMediaIds userErrors{ field message } } }"""


# ---------------------------------------------------------------- donnees pures

def remplacer(texte, ancien, nouveau):
    if ancien not in texte:
        raise ValueError(f"alt du beige inattendu, {ancien!r} absent de {texte!r}")
    return texte.replace(ancien, nouveau, 1)


def nom_fichier(url):
    return (url or "").split("?")[0].rsplit("/", 1)[-1]


def alts(alts_beige, cle):
    """Les dix alts du coloris, derives des dix du beige dans l'ordre de FICHIERS."""
    if len(alts_beige) != 10:
        raise ValueError(f"{len(alts_beige)} alts beige, dix attendus")
    c = CONTENU[cle]["couleur_nom"].lower()
    if f"peluche {PELUCHE[cle]}" not in CONTENU[cle]["specs_matieres"]:
        raise ValueError(f"[{cle}] peluche {PELUCHE[cle]!r} absente de specs_matieres")
    teinte = cle in GRILLE_MATIERE
    sisal = f"sisal teinté {cle}" if teinte else "sisal naturel"
    a = list(alts_beige)
    out = [
        remplacer(a[0], "184 cm beige", f"184 cm {c}"),
        remplacer(a[1], "Arbre à chat 184 cm", f"Arbre à chat 184 cm {c}"),
        remplacer(remplacer(a[2], "Peluche beige", f"Peluche {PELUCHE[cle]}"), "sisal naturel", sisal),
        remplacer(a[3], "arbre à chat 184 cm", f"arbre à chat 184 cm {c}"),
        remplacer(a[4], "Arbre à chat de 184 cm", f"Arbre à chat {c} de 184 cm"),
        remplacer(a[5], "arbre à chat 184 cm", f"arbre à chat 184 cm {c}"),
        remplacer(remplacer(a[6], "sisal naturel", sisal), "de l'arbre à chat", f"de l'arbre à chat 184 cm {c}"),
        remplacer(a[7], "arbre à chat 184 cm", f"arbre à chat 184 cm {c}"),
        None,
        remplacer(a[9], "arbre à chat 184 cm", f"arbre à chat 184 cm {c}"),
    ]
    # La synthese du beige porte « 10 kg » : on ne la derive pas, on la reecrit.
    if "10 kg" not in a[8]:
        raise ValueError(f"alt de synthese beige inattendu : {a[8]!r}")
    out[8] = f"Arbre à chat 184 cm {c} : sept poteaux sisal, deux niches, huit niveaux"
    return out


def controler_alts(liste, cle):
    pb = []
    if len(set(liste)) != len(liste):
        pb.append("alts en double : l'ordre se pose par alt")
    for x in liste:
        bas = x.lower()
        if "beige" in bas or "kg" in bas:
            pb.append(f"reste du beige : {x!r}")
        if cle in GRILLE_MATIERE and "naturel" in bas:
            pb.append(f"« naturel » sur sisal teinte : {x!r}")
        if any(m in x for m in ("—", "–", "*")):
            pb.append(f"caractere interdit : {x!r}")
    return pb


def png_ou_raison(chemin):
    """(largeur, hauteur) lues dans l'IHDR, ou une raison de refus."""
    if not chemin.exists():
        return "absent"
    tete = chemin.read_bytes()[:24]
    if tete[:8] != b"\x89PNG\r\n\x1a\n":
        return "pas un PNG"
    return struct.unpack(">II", tete[16:24])


def etat_galerie(noeuds, cle, attendus):
    """('vide'|'packshot'|'reprise'|'posee'|'refus', packshot ou None, detail)."""
    vieux_alt = CONTENU[cle]["alt"]
    vieux = [n for n in noeuds if n["alt"] == vieux_alt
             and re.search(r"-packshot\.webp$", nom_fichier((n.get("image") or {}).get("url")))]
    autres = [n for n in noeuds if n not in vieux]
    alts_autres = [n["alt"] for n in autres]
    if len(vieux) > 1:
        return "refus", None, f"{len(vieux)} packshots fournisseur"
    if not noeuds:
        return "vide", None, "galerie vide"
    if not autres and len(vieux) == 1:
        return "packshot", vieux[0], "packshot fournisseur seul"
    if sorted(alts_autres) == sorted(attendus):
        return ("reprise" if vieux else "posee"), (vieux[0] if vieux else None), \
            "dix images deja posees" + (", packshot encore la" if vieux else "")
    inattendus = [a for a in alts_autres if a not in attendus]
    return "refus", None, f"galerie inattendue ({len(noeuds)} medias, hors liste : {inattendus[:3]})"


# ---------------------------------------------------------------- reseau

def gql(*a, **k):
    from shopify import gql as _gql
    return _gql(*a, **k)


def alts_beige():
    noeuds = gql(Q_BEIGE, {"id": BEIGE})["data"]["product"]["media"]["nodes"]
    noms = [nom_fichier((n.get("image") or {}).get("url")) for n in noeuds]
    if noms != FICHIERS:
        sys.exit(f"galerie beige hors de l'ordre attendu : {noms}")
    return [n["alt"] for n in noeuds]


def fiche(cle):
    p = gql(Q_FICHE, {"h": CONTENU[cle]["handle"]})["data"]["productByIdentifier"]
    if not p:
        sys.exit(f"[{cle}] fiche absente : {CONTENU[cle]['handle']}")
    return p


def preparer(cle, ab):
    """Tout ce qui peut faire refuser, avant la moindre ecriture."""
    p = fiche(cle)
    attendus = alts(ab, cle)
    pb = controler_alts(attendus, cle)
    if p["status"] != "DRAFT":
        pb.append(f"fiche en {p['status']}, pas en DRAFT")
    dossier = ASSETS / f"chat-a1-184-{DOSSIER[cle]}"
    fichiers = {f: png_ou_raison(dossier / f) for f in FICHIERS}
    etat, vieux, detail = etat_galerie(p["media"]["nodes"], cle, attendus)
    if etat in ("refus", "vide"):
        pb.append(detail)
    if etat in ("packshot",):
        pb += [f"{f} : {r}" for f, r in fichiers.items() if isinstance(r, str)]
    return {"cle": cle, "p": p, "attendus": attendus, "dossier": dossier, "fichiers": fichiers,
            "etat": etat, "vieux": vieux, "detail": detail, "pb": pb}


def stager(chemin, nom_distant):
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    d = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE", "httpMethod": "POST"}]})["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(x["name"], x["value"]) for x in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def attendre_ready(cle, oid, attendus, essais=40):
    for _ in range(essais):
        noeuds = gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]
        statut = {n["alt"]: n["status"] for n in noeuds if n["alt"] in attendus}
        if any(s == "FAILED" for s in statut.values()):
            sys.exit(f"[{cle}] media en FAILED, packshot laisse en place : "
                     f"{[a for a, s in statut.items() if s == 'FAILED']}")
        if len(statut) == 10 and all(s == "READY" for s in statut.values()):
            return
        time.sleep(3)
    sys.exit(f"[{cle}] les dix ne sont pas READY apres {essais * 3} s, packshot laisse en place : {statut}")


def ordonner(cle, oid, attendus):
    """Les dix en tete dans l'ordre des alts, relu jusqu'a concordance."""
    noeuds = gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]
    par_alt = {n["alt"]: n["id"] for n in noeuds}
    moves = [{"id": par_alt[a], "newPosition": str(i)} for i, a in enumerate(attendus)]
    r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
    if r["userErrors"]:
        sys.exit(f"[{cle}] ordre : {r['userErrors']}")
    for _ in range(10):
        lu = [n["alt"] for n in gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]]
        if lu[:10] == attendus:
            return lu
        time.sleep(3)
    sys.exit(f"[{cle}] galerie hors d'ordre apres productReorderMedia : {lu}")


def poser(prep):
    cle, oid, attendus = prep["cle"], prep["p"]["id"], prep["attendus"]
    if prep["etat"] == "packshot":
        lot = [{"originalSource": stager(prep["dossier"] / f, f"ch-a1-184-{DOSSIER[cle]}-{f}"),
                "mediaContentType": "IMAGE", "alt": a} for f, a in zip(FICHIERS, attendus)]
        d = gql(M_MEDIA, {"id": oid, "media": lot})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] medias : {d['userErrors']}")
        print(f"  {cle} : dix PNG televerses et rattaches")
    attendre_ready(cle, oid, attendus)
    print(f"  {cle} : dix READY")
    ordonner(cle, oid, attendus)

    vieux = prep["vieux"]
    if vieux:
        # Relu juste avant de retirer : on ne supprime que ce qu'on a identifie.
        actuel = {n["id"]: n for n in gql(Q_UN, {"id": oid})["data"]["product"]["media"]["nodes"]}
        n = actuel.get(vieux["id"])
        if not n or n["alt"] != CONTENU[cle]["alt"] \
                or not nom_fichier((n.get("image") or {}).get("url")).endswith("-packshot.webp"):
            sys.exit(f"[{cle}] le packshot a change depuis la lecture, rien de retire : {n}")
        if len(actuel) != 11:
            sys.exit(f"[{cle}] {len(actuel)} medias au lieu de 11, rien de retire")
        SAUVEGARDE.mkdir(exist_ok=True)
        registre = SAUVEGARDE / "packshots-retires.json"
        deja = json.loads(registre.read_text(encoding="utf-8")) if registre.exists() else {}
        deja[cle] = {"handle": prep["p"]["handle"], "id": n["id"], "alt": n["alt"],
                     "url": (n.get("image") or {}).get("url")}
        registre.write_text(json.dumps(deja, ensure_ascii=False, indent=1), encoding="utf-8")
        s = gql(M_SUPPR, {"id": oid, "mediaIds": [n["id"]]})["data"]["productDeleteMedia"]
        if s["userErrors"]:
            sys.exit(f"[{cle}] retrait du packshot : {s['userErrors']}")
        print(f"  {cle} : packshot fournisseur retire ({n['id']}, consigne dans {SAUVEGARDE.name}/)")

    # Le retrait decale les index absolus : on reordonne et on relit.
    lu = ordonner(cle, oid, attendus)
    if lu != attendus:
        sys.exit(f"[{cle}] galerie finale differente de l'attendu : {lu}")
    print(f"  {cle} : galerie finale conforme, {len(lu)} medias")


def plan(cles):
    ab = alts_beige()
    refus = 0
    for cle in cles:
        x = preparer(cle, ab)
        p = x["p"]
        print(f"== {cle}  {p['handle']}  {p['status']}  {len(p['media']['nodes'])} media(s) : {x['detail']}")
        presents = sum(1 for r in x["fichiers"].values() if not isinstance(r, str))
        print(f"   dossier {x['dossier'].relative_to(RACINE.parent)}  {presents}/10 PNG")
        for f, a in zip(FICHIERS, x["attendus"]):
            r = x["fichiers"][f]
            taille = r if isinstance(r, str) else f"{r[0]}x{r[1]}"
            print(f"   {f:17s} {taille:11s} {a}")
        if x["vieux"]:
            v = x["vieux"]
            print(f"   a retirer apres READY : {v['id']}  {nom_fichier(v['image']['url'])}  « {v['alt']} »")
        if x["pb"]:
            refus += 1
            print("   REFUS : " + " ; ".join(x["pb"]))
        elif x["etat"] == "posee":
            print("   rien a televerser, ordre seulement")
        else:
            print("   pret pour --ecrire")
    return refus


def ecrire(cles):
    print(gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"])
    ab = alts_beige()
    preps = [preparer(c, ab) for c in cles]
    refus = [f"[{x['cle']}] " + " ; ".join(x["pb"]) for x in preps if x["pb"]]
    if refus:
        sys.exit("refus, rien d'ecrit :\n  " + "\n  ".join(refus))
    for x in preps:
        poser(x)


if __name__ == "__main__":
    a = sys.argv[1:]
    choisis = [c for c in a if not c.startswith("--")]
    inconnus = [c for c in choisis if c not in CLES]
    if inconnus:
        sys.exit(f"coloris inconnu(s) : {inconnus}. Connus : {' '.join(CLES)}")
    cles = choisis or list(CLES)
    if "--ecrire" in a:
        ecrire(cles)
    else:
        sys.exit(1 if plan(cles) else 0)
