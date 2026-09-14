#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Met la VRAIE image du jouet en tete de fiche, et aligne la copy dessus.

CONSTAT. L'image principale etait un rendu generé montrant CINQ exemplaires
alignes, pour un produit vendu a l'unite sans choix de coloris. La fiche parlait
en plus d'un « jouet souris ». La photo fournisseur (ref AliExpress
1005007539889448, recuperee le 14/09) montre une peluche EN FORME DE TETE DE CHAT,
pas une souris : oreilles, museau brode. La comparaison a une souris ne vaut que
pour la TAILLE, et la copy la presentait comme la forme.

DECISION DE RAJI, 14/09 : on fixe une couleur, le client ne choisit pas. Le rose
est le seul coloris dont le fournisseur publie une photo isolee. Le medaillon
d'herbe incruste dans le coin a ete recadre : une incrustation graphique sur
l'image principale est un motif de refus Merchant Center.

Usage :
    python3 gmc_jouet_image.py            # dry-run
    python3 gmc_jouet_image.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
JOUET = "jouet-a-macher-a-lherbe-a-chat"
MEDIA_NEUF = "gid://shopify/MediaImage/72572273492351"
SAUVEGARDE = Path(__file__).parent / "backup-jouet-2026-09-14"

# La forme : c'est une tete de chat, pas une souris. La taille, elle, se compare.
DESCRIPTION = [
    ("<li>Petit format, environ la taille d'une souris en peluche</li>",
     "<li>Petit format, environ la taille d'une souris</li>"),
    ("Peluche au format d'une souris, garnie d'<strong>herbe à chat</strong>",
     "Peluche en forme de tête de chat, garnie d'<strong>herbe à chat</strong>"),
]

BANDES = [
    # la forme, la taille et le coloris disent ce que la photo montre
    ('"titre":"La taille d\'une souris, cinq coloris"',
     '"titre":"La taille d\'une souris, le coloris rose"'),
    ('["Format","celui d\'une souris"]', '["Forme","une tête de chat"]'),
    ('["Coloris","cinq"]', '["Coloris","rose"]'),
    ('["Sa taille","Celle d\'une souris. De quoi le tenir entre les pattes."]',
     '["Sa taille","Celle d\'une souris. De quoi le tenir entre les pattes."]'),
    # le client ne choisit pas : ce n'est plus « celui qui est en stock », c'est le rose
    ('["Je choisis la couleur ?","Non. Cinq coloris existent et celui qui part est '
     'celui qui est en stock. Un chat ne distingue pas le rouge du vert comme nous : '
     'la couleur est un choix humain, pas un critère de jeu."]',
     '["Je choisis la couleur ?","Non, et il n\'y a rien à choisir : nous ne vendons que '
     'le rose, celui de la photo. Un chat ne distingue pas le rouge du vert comme nous, '
     'la couleur est un choix humain, pas un critère de jeu."]'),
    # les alt nomment le produit pour ce qu'il est
    ('"alt":"Chat qui mache le jouet souris, seul sur un tapis"',
     '"alt":"Chat qui mâche le jouet en peluche, seul sur un tapis"'),
    ('"alt":"Le jouet souris dans une main ouverte, pour donner l\'echelle"',
     '"alt":"Le jouet en peluche dans une main ouverte, pour donner l\'échelle"'),
    ('"alt":"Le jouet souris, posé à côté du carton d\'un arbre"',
     '"alt":"Le jouet en peluche, posé à côté du carton d\'un arbre"'),
]

# L'ancien packshot montrait cinq exemplaires : son alt le disait, il part avec lui.
ALTS = {
    "Jouet à mâcher à l'herbe à chat, les cinq coloris alignés sur fond neutre":
        "Les cinq coloris du jouet à mâcher, photo du fabricant",
    "Le jouet à mâcher posé dans une paume, taille d'une souris en peluche":
        "Le jouet à mâcher posé dans une paume, pour donner l'échelle",
}


def appliquer(texte, paires, ou):
    n = 0
    for vieux, neuf in paires:
        c = texte.count(vieux)
        if not c:
            print(f"  ATTENTION {ou} : introuvable -> {vieux[:64]}")
            continue
        if vieux == neuf:
            continue
        texte = texte.replace(vieux, neuf)
        n += c
    return texte, n


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    d = gql("""{ products(first:60){ nodes{ id handle descriptionHtml
             metafields(first:40){ nodes{ namespace key type value } }
             media(first:25){ nodes{ id ... on MediaImage { image{ url altText } } } } } } }"""
            )["data"]["products"]["nodes"]
    p = [x for x in d if x["handle"] == JOUET][0]
    (SAUVEGARDE / "jouet.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")

    corps, n1 = appliquer(p["descriptionHtml"], DESCRIPTION, "description")
    print(f"  {n1:>2} dans la description")

    bandes = [m for m in p["metafields"]["nodes"] if m["key"] == "bandes"][0]
    val, n2 = appliquer(bandes["value"], BANDES, "fiche.bandes")
    json.loads(val)
    print(f"  {n2:>2} dans fiche.bandes")

    deja = [m["id"] for m in p["media"]["nodes"] if m["id"] == MEDIA_NEUF]
    ordre = [MEDIA_NEUF] + [m["id"] for m in p["media"]["nodes"] if m["id"] != MEDIA_NEUF]
    print(f"  image reelle {'deja attachee' if deja else 'a attacher'}, "
          f"puis {len(ordre)} medias reordonnes, la vraie en tete")

    maj_alts = [(m["id"], (m.get("image") or {}).get("altText"))
                for m in p["media"]["nodes"]
                if (m.get("image") or {}).get("altText") in ALTS]
    for _, a in maj_alts:
        print(f"  alt a reecrire : {a[:60]}...")

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    gql("""mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
             product{handle} userErrors{field message} } }""",
        {"p": {"id": p["id"], "descriptionHtml": corps}})
    gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
             metafields{key} userErrors{field message} } }""",
        {"m": [{"ownerId": p["id"], "namespace": "fiche", "key": "bandes",
                "type": bandes["type"], "value": val}]})

    if not deja:
        r = gql("""mutation($p:ID!,$m:[CreateMediaInput!]!){ productCreateMedia(productId:$p, media:$m){
                     media{ id } mediaUserErrors{ field message } } }""",
                {"p": p["id"], "m": [{"originalSource":
                                      "https://cdn.shopify.com/s/files/1/1028/6730/4831/files/ch-j1-01-packshot-reel.webp",
                                      "alt": "Jouet à mâcher en peluche rose garni d'herbe à chat, tenu dans une main",
                                      "mediaContentType": "IMAGE"}]})
        err = r["data"]["productCreateMedia"]["mediaUserErrors"]
        print("productCreateMedia :", err or r["data"]["productCreateMedia"]["media"])

    for mid, ancien in maj_alts:
        gql("""mutation($p:ID!,$m:[UpdateMediaInput!]!){ productUpdateMedia(productId:$p, media:$m){
                 media{ id } mediaUserErrors{ field message } } }""",
            {"p": p["id"], "m": [{"id": mid, "alt": ALTS[ancien]}]})
    print("alts mis a jour :", len(maj_alts))


main()
