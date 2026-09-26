#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Porte les cinq longueurs dans la copy des quatre fiches de poteau.

  python3 copy_longueurs.py --lire            ce qui sera change, sans rien ecrire
  python3 copy_longueurs.py --ecrire          ecrit les 4 fiches

Quatre changements par fiche, et rien d'autre :
  1. `specs.dimensions` annonce les cinq longueurs ;
  2. `specs.matieres` perd « Compatibilite etablie pour Le Massif uniquement » ;
  3. une bande « Les longueurs » s'insere apres « Ce que vous recevez » ;
  4. la bande de compatibilite et la FAQ disent de MESURER avant de choisir.

Pourquoi le retrait de la promesse : depuis le 27/09 la boutique vend cinq
longueurs, et personne n'a mesure celle montee sur Le Massif. Annoncer « prevu
pour Le Massif » sans dire laquelle laisserait l'acheteur choisir au hasard.
La compatibilite MECANIQUE (diametre 6,5, insert M8 aux deux bouts) reste, elle
est etablie.

Les bandes sont repérées par leur type et leur kicker, jamais par leur index :
inserer une bande decalait tout ce qui suit.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from longueurs_poteau import FIBRES, HANDLES  # noqa: E402

URLS = Path(__file__).parent / "urls_longueurs.json"

DIMENSIONS = ("Longueurs : 10, 20, 30, 40 et 50 cm · Diamètre : 6,5 cm · Insert fileté M8 à chaque "
              "extrémité · Visserie fournie : une vis M8 de 3,5 cm et une tige double filetage de "
              "7 cm. Cotes annoncées par le fabricant.")
MATIERES = {
    "ecru": ("Corde de sisal enroulée serré sur toute la longueur. La compatibilité se vérifie sur "
             "la longueur et le diamètre, mesure à l'appui."),
    "vert": ("Corde de sisal teintée vert, enroulée serré sur toute la longueur. La compatibilité se "
             "vérifie sur la longueur et le diamètre, mesure à l'appui."),
    "brun": ("Corde de sisal teintée brun, enroulée serré sur toute la longueur. La compatibilité se "
             "vérifie sur la longueur et le diamètre, mesure à l'appui."),
    "jute": ("Corde de jute enroulée serré sur toute la longueur. Le jute est une fibre distincte du "
             "sisal, au toron plus gros. La compatibilité se vérifie sur la longueur et le diamètre, "
             "mesure à l'appui."),
}
SPEC_LONGUEURS = ["Longueurs", "10, 20, 30, 40 ou 50 cm"]

COMPAT_TITRE = "Mesurez le poteau que vous remplacez. Deux cotes suffisent."
COMPAT_PARAS = [
    ("Un poteau de rechange se choisit sur deux mesures : sa longueur, et son diamètre. Le diamètre "
     "est le même sur les cinq, 6,5 cm. La longueur, elle, doit être celle du poteau que vous "
     "retirez, sans quoi le plateau du dessus ne retombe pas à sa place."),
    ("Prenez un mètre ruban sur le poteau usé, d'un plateau à l'autre, et commandez cette longueur. "
     "Si le vôtre est entre deux tailles ou si sa fixation ne ressemble pas à un insert fileté M8, "
     "écrivez-nous avant de commander : on répond avant l'achat, pas après."),
]
COMPAT_NOTE = ("Les cotes ci-dessus sont celles publiées par le fabricant. Nous ne les avons pas "
               "encore mesurées nous-mêmes sur pièce.")

BANDE_LONGUEURS_TITRE = "De 10 à 50 cm, le même poteau, la même fixation."
BANDE_LONGUEURS_CHAPO = (
    "Un arbre ne monte pas ses poteaux à la même longueur d'un étage à l'autre : le bas est souvent "
    "court, les montants du milieu longs. Les cinq tailles couvrent les deux, et se vissent toutes "
    "de la même façon.")
BANDE_LONGUEURS_SPECS = [
    ["10 cm", "les entretoises courtes, entre deux plateaux serrés"],
    ["20 cm", "les étages bas d'un arbre compact"],
    ["30 cm", "la longueur la plus courante"],
    ["40 cm", "les montants d'un grand arbre"],
    ["50 cm", "les colonnes d'un seul tenant"],
]

FAQ_LONGUEUR = ["Quelle longueur je prends ?",
                ("Celle du poteau que vous retirez, mesurée d'un plateau à l'autre. Les cinq "
                 "longueurs partagent le même diamètre de 6,5 cm et le même insert M8 : c'est la "
                 "seule cote qui change d'une référence à l'autre.")]
FAQ_COMPAT = ["Il va sur n'importe quel arbre à chat ?",
              ("Il va sur un arbre dont les poteaux font 6,5 cm de diamètre et se fixent par un "
               "insert fileté M8, à la longueur que vous mesurez. Pour le reste, écrivez-nous à "
               "contact@chateliers.com avec la mesure : on vous répond avant que vous commandiez.")]
FAQ_QUANTITE = ["J'en prends combien ?",
                ("Un par poteau à remplacer. Les lots de deux et de quatre existent pour ceux qui "
                 "préfèrent en avoir d'avance plutôt que de recommander en urgence : leur prix suit "
                 "la longueur choisie.")]

Q = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle descriptionHtml
  b: metafield(namespace:"fiche", key:"bandes"){ value }
  d: metafield(namespace:"specs", key:"dimensions"){ value }
  m: metafield(namespace:"specs", key:"matieres"){ value } } }"""

M_META = """mutation($m:[MetafieldsSetInput!]!){
  metafieldsSet(metafields:$m){ userErrors{ field message } } }"""

M_DESC = """mutation($id: ID!, $html: String!){
  productUpdate(product:{id:$id, descriptionHtml:$html}){ userErrors{ field message } } }"""


def _bande(bandes, type_, kicker):
    for b in bandes:
        if b.get("type") == type_ and b.get("kicker") == kicker:
            return b
    return None


def description(html):
    """Ajoute la ligne des longueurs et retire la promesse de longueur."""
    h = html.replace(
        "<li>6,5 cm de diamètre</li>",
        "<li>Cinq longueurs : 10, 20, 30, 40 et 50 cm, toutes en 6,5 cm de diamètre</li>")
    h = h.replace(
        "Cette pièce est prévue pour Le Massif. Sur un autre arbre, mesurez le diamètre du poteau "
        "et son entraxe, puis écrivez-nous à",
        "Mesurez la longueur du poteau que vous retirez, d'un plateau à l'autre, et son diamètre. "
        "Si sa fixation ne ressemble pas à un insert fileté M8, écrivez-nous à")
    return h


def bandes_reprises(fibre, bandes, url_schema):
    """Rend la liste de bandes mise a jour, sans jamais adresser par index."""
    out = []
    for b in bandes:
        b = json.loads(json.dumps(b))  # copie
        if b.get("type") == "texte_image" and b.get("kicker") == "Ce que vous recevez":
            specs = [s for s in b["specs"] if s[0] != "Longueurs"]
            if not any(s[0] == "Diamètre" for s in specs):
                specs.insert(0, ["Diamètre", "6,5 cm"])
            i = [k for k, s in enumerate(specs) if s[0] == "Diamètre"][0]
            specs.insert(i, list(SPEC_LONGUEURS))
            b["specs"] = specs
            out.append(b)
            out.append({
                "type": "texte_image", "kicker": "Les longueurs",
                "titre": BANDE_LONGUEURS_TITRE, "chapo": BANDE_LONGUEURS_CHAPO,
                "specs": [list(s) for s in BANDE_LONGUEURS_SPECS],
                "image": 7, "src": url_schema,
                "alt": f"Les cinq longueurs du poteau de rechange en {fibre}, de 10 a 50 cm",
            })
            continue
        if b.get("type") == "image_texte" and b.get("kicker") == "La compatibilité":
            b["titre"] = COMPAT_TITRE
            b["paras"] = list(COMPAT_PARAS)
            b["note"] = COMPAT_NOTE
            # L'ALT decrit l'image servie, pas le texte de la bande : l'image
            # montre toujours l'insert filete face a son logement.
            b["alt"] = "Insert filete M8 du poteau presente face au logement d'un arbre"
            out.append(b)
            continue
        if b.get("type") == "faq":
            qs = []
            for q in b["questions"]:
                if q[0].startswith("Il va sur"):
                    qs.append(list(FAQ_COMPAT))
                elif q[0].startswith("J'en prends"):
                    qs.append(list(FAQ_QUANTITE))
                else:
                    qs.append(list(q))
            if not any(q[0] == FAQ_LONGUEUR[0] for q in qs):
                qs.insert(0, list(FAQ_LONGUEUR))
            b["questions"] = qs
            b["titre"] = "Quatre questions sur ce poteau de rechange"
            out.append(b)
            continue
        out.append(b)
    return out


def urls():
    if not URLS.exists():
        sys.exit(f"{URLS.name} absent : televerser les schemas d'abord.")
    return json.loads(URLS.read_text(encoding="utf-8"))


def passe(ecrire=False):
    u = urls()
    for fibre in FIBRES:
        p = gql(Q, {"h": HANDLES[fibre]})["data"]["productByIdentifier"]
        bandes = json.loads(p["b"]["value"])
        neuves = bandes_reprises(fibre, bandes, u[fibre])
        html = description(p["descriptionHtml"])
        print(f"{fibre:5s} {p['handle']} : {len(bandes)} -> {len(neuves)} bandes"
              f" | description {'changee' if html != p['descriptionHtml'] else 'INCHANGEE'}")
        if not ecrire:
            continue
        lot = [
            {"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
             "type": "json", "value": json.dumps(neuves, ensure_ascii=False)},
            {"ownerId": p["id"], "namespace": "specs", "key": "dimensions",
             "type": "multi_line_text_field", "value": DIMENSIONS},
            {"ownerId": p["id"], "namespace": "specs", "key": "matieres",
             "type": "multi_line_text_field", "value": MATIERES[fibre]},
        ]
        r = gql(M_META, {"m": lot})["data"]["metafieldsSet"]
        if r["userErrors"]:
            sys.exit(f"[{fibre}] metachamps : {r['userErrors']}")
        r = gql(M_DESC, {"id": p["id"], "html": html})["data"]["productUpdate"]
        if r["userErrors"]:
            sys.exit(f"[{fibre}] description : {r['userErrors']}")
        print(f"      ecrit")


if __name__ == "__main__":
    passe(ecrire="--ecrire" in sys.argv)
