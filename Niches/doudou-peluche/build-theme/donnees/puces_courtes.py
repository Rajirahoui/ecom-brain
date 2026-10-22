"""Puces de fiche raccourcies à 38 caractères (22/10) : une puce = une ligne sur téléphone.

Même sens, aucune promesse ajoutée. Réécrit le métachamp cal.benefices des fiches en ligne et,
pour que les générateurs ne remettent pas les anciennes, les mêmes chaînes dans fiches_peluches.py
et fiches_couleurs.py.
Usage : python3 donnees/puces_courtes.py [--fichiers]
"""
import json
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402

MAX = 38
COURTES = {
    "Un poil si doux qu'on la serre sans y penser": "Un poil si doux qu'on la serre",
    "16 cm : du lit au cartable, elle suit partout": "16 cm, elle suit partout",
    "14 animaux dans la série, à offrir ou à collectionner": "14 animaux à collectionner",
    "Un poil soyeux qu'on ne se lasse pas de caresser": "Un poil soyeux, doux à caresser",
    "35 cm allongée, parfaite pour se blottir contre elle": "35 cm allongée, pour se blottir",
    "Un corps tout mou qui épouse chaque câlin": "Un corps mou qui épouse le câlin",
    "Un sourire brodé qui met de bonne humeur": "Un sourire brodé qui met en joie",
    "De grands yeux qui font fondre au premier regard": "De grands yeux qui font fondre",
    "25 cm allongé : parfait pour la sieste sur l'oreiller": "25 cm allongé, parfait pour la sieste",
    "Un poil doux et velouté, qu'on caresse sans fin": "Un poil doux et velouté",
    "Les yeux fermés, il donne envie de faire la sieste": "Les yeux fermés, il invite à la sieste",
    "40 cm tout ronds, à serrer comme un oreiller": "40 cm tout ronds, comme un oreiller",
    "Poil long et duveteux, si doux sous la joue": "Poil long, si doux sous la joue",
    "Une longue frange et un poil ébouriffé, irrésistibles": "Longue frange et poil ébouriffé",
    "25 cm assise : elle trône sur le lit ou l'étagère": "25 cm assise, elle trône sur le lit",
    "Tout rond, tout doux : on a envie de le serrer": "Tout rond, tout doux, à serrer fort",
    "3 tailles, du mini pour le sac au coussin câlin": "3 tailles, du mini au coussin câlin",
    "Un grand sourire plein de dents, plus rigolo qu'effrayant": "Un sourire plein de dents, rigolo",
    "De 40 à 100 cm : du copain de lit au géant de la chambre": "De 40 à 100 cm, du copain au géant",
    "Une bouille boudeuse qui fait rire aux éclats": "Une bouille boudeuse qui fait rire",
    "Poil bouclé et longues oreilles, si doux à serrer": "Poil bouclé et longues oreilles",
    "Oreilles noires, pour une bouille unique": "Oreilles noires, bouille unique",
    "Poil blanc tout bouclé, doux comme une vraie toison": "Poil blanc bouclé comme une toison",
    "42 cm allongé : il prend toute la place sur le lit": "42 cm allongé, il prend tout le lit",
    "Oreilles roses et truffe noire, si attendrissant": "Oreilles roses et truffe noire",
    "Toute rousse, comme ses cousines d'Écosse": "Rousse comme les vaches d'Écosse",
    "Toute noire et blanche, pour une chambre pleine de gaieté": "Noire et blanche, pleine de gaieté",
    "Il a l'air féroce, mais c'est un vrai nounours": "L'air féroce, mais un vrai nounours",
    "Ses petites dents sont en tissu, toutes douces": "Ses petites dents sont en tissu",
    "Un regard tendre, loin du grand méchant loup": "Un regard tendre, rien de méchant",
    "Poil frisé gris et blanc, si doux sous la main": "Poil frisé gris et blanc, si doux",
    "17 cm : il tient dans les bras comme dans le sac": "17 cm, il tient dans les bras",
    "Oreilles violettes, pour une bouille unique": "Oreilles violettes, bouille unique",
    "Toute noire, comme ses cousines d'Écosse": "Noire comme les vaches d'Écosse",
    "Toute blanche, comme ses cousines d'Écosse": "Blanche comme les vaches d'Écosse",
    "Toute rose, pour une chambre pleine de gaieté": "Toute rose, pleine de gaieté",
    "Toute bleue, pour une chambre pleine de gaieté": "Toute bleue, pleine de gaieté",
    "Toute violette, pour une chambre pleine de gaieté": "Toute violette, pleine de gaieté",
}
assert all(len(c) <= MAX for c in COURTES.values()), [c for c in COURTES.values() if len(c) > MAX]


def poser(env):
    verifier_boutique(env, "016bth-kb.myshopify.com")
    produits, apres = [], None
    while True:
        r = graphql(env, """query($a: String) { products(first: 100, after: $a) { nodes { id handle
          m: metafield(namespace: "cal", key: "benefices") { value } } pageInfo { hasNextPage endCursor } } }""", {"a": apres})["data"]["products"]
        produits += r["nodes"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        apres = r["pageInfo"]["endCursor"]
    a_poser = []
    for p in produits:
        if not p["m"]:
            continue
        avant = json.loads(p["m"]["value"])
        apres_ = [COURTES.get(b, b) for b in avant]
        trop = [b for b in apres_ if len(b) > MAX]
        if trop:
            print("RESTE LONG", p["handle"], trop)
        if apres_ != avant:
            a_poser.append({"ownerId": p["id"], "namespace": "cal", "key": "benefices",
                            "type": "list.single_line_text_field", "value": json.dumps(apres_, ensure_ascii=False)})
    for i in range(0, len(a_poser), 25):
        r = graphql(env, """mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { userErrors { field message } } }""",
                    {"m": a_poser[i:i + 25]})["data"]["metafieldsSet"]
        if r["userErrors"]:
            raise RuntimeError(r["userErrors"])
    print(len(a_poser), "fiches mises à jour")


def fichiers():
    for nom in ("fiches_peluches.py", "fiches_couleurs.py"):
        f = ICI / "donnees" / nom
        t = f.read_text()
        for long_, court in COURTES.items():
            t = t.replace(long_, court)
        f.write_text(t)
        print("source alignée :", nom)


if __name__ == "__main__":
    if "--fichiers" in sys.argv:
        fichiers()
    else:
        poser(charger_env("~/.shopify-calinuage.env"))
