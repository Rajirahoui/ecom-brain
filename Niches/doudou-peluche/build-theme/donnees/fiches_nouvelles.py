"""Peluches importées par DSERS le 23/10 (E2 à E6) : girafe, dinosaures, tortue, hérisson.

Relevé : `_donnees/peluches-2026-10-23.json` ; prix validés par Raji le 23/10 (palier le plus bas
qui passe x2,5, port 1,99). Même moteur que les peluches du 20/10, produits laissés en DRAFT.
Dinosaures : une couleur ou un animal = une fiche (fiches_couleurs.poser_famille, après carrousel).
Photos retirées : femme ou fillette, main d'enfant, texte étranger, autre article.
Usage : python3 donnees/fiches_nouvelles.py [cle]   (sans cle : toutes les fiches)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from boutique import charger_env, verifier_boutique  # noqa: E402
import fiches_couleurs as fc  # noqa: E402
import fiches_peluches as fp  # noqa: E402

GID = "gid://shopify/Product/"
BASE = {"statut": "DRAFT", "type": "Peluche", "format": "peluche"}


def _pourquoi(titre, cartes):
    return {"titre": titre, "cartes": [{"titre": a, "texte": b} for a, b in cartes]}


def _photos(ids, alt):
    return [(i, alt) for i in ids]


# --- Gabarits des dinosaures (v = « Tricératops turquoise », « T-rex vert »...) ---------------------

def dino_pastel(v):
    a = v.lower() if not v.startswith("T-rex") else v
    return dict(
        titre=f"Peluche {a}, 30 ou 50 cm, toute ronde",
        seo_titre=f"Peluche {a}, 30 ou 50 cm | Calinuage",
        seo_desc=(f"Une peluche {a} toute ronde, aux couleurs douces, en 30 ou 50 cm. Cinq dinosaures à "
                  "collectionner pour les fans de dinos. Livraison offerte."),
        tags=["peluche:dinosaure", "serie:dino-pastel"],
        accroche="Un dinosaure tout rond, aux couleurs de bonbon.",
        benefices=["Tout rond, tout doux à serrer", "30 ou 50 cm, au choix", "Cinq dinosaures à collectionner"],
        pourquoi=_pourquoi("Le dinosaure le plus câlin du jurassique", [
            ("Des couleurs toutes douces", "Turquoise, vert tendre, violet, corail ou beige : des tons pastel qui changent des dinosaures qui font peur."),
            ("Une bouille ronde", "Un gros ventre, de petites pattes, de grands yeux : on a envie de le serrer dès qu'on le voit."),
            ("À collectionner", "Tricératops, brontosaure, ptérodactyle, T-rex, stégosaure : chacun a sa forme, et les fans de dinos les veulent tous.")]),
        histoire=[f"Ce {a} a troqué ses griffes contre un gros ventre moelleux et une bouille toute ronde.",
                  "En 30 cm, il suit partout ; en 50 cm, c'est un vrai coussin à câlins. Il a quatre copains dinosaures dans la même série."],
        details=["Tailles : 30 ou 50 cm", "Toucher : peluche douce, rembourrage en fibre", f"Dinosaure : {a}"],
        dimensions="30 ou 50 cm", matiere="Peluche douce, rembourrage en fibre")


def dino_doux(v):
    a = v.lower() if not v.startswith("T-rex") else v
    return dict(
        titre=f"Peluche {a} tout doux, 30 cm",
        seo_titre=f"Peluche {a} tout doux, 30 cm | Calinuage",
        seo_desc=(f"Une peluche {a} à poil long et doux, 30 cm, avec une broderie sur le flanc. Quatre "
                  "dinosaures à réunir. Livraison offerte."),
        tags=["peluche:dinosaure", "serie:dino-doux"],
        accroche="Un poil tout doux, une vraie bouille de dinosaure.",
        benefices=["Un poil long, si doux au toucher", "30 cm, la bonne taille à câliner", "Quatre dinosaures à réunir"],
        pourquoi=_pourquoi("Un petit dinosaure tout en douceur", [
            ("Doux comme un nuage", "Son poil long et moelleux invite au câlin. On le caresse sans s'arrêter."),
            ("Juste à la bonne taille", "Avec ses 30 cm, il se prend dans les bras, se glisse dans le sac et trouve sa place sur l'étagère."),
            ("Toute une bande", "Tricératops, stégosaure, brachiosaure ou T-rex : quatre dinosaures pour composer sa propre bande.")]),
        histoire=[f"Ce {a} a un poil long et doux, de grands yeux noirs et une petite broderie sur le flanc.",
                  "Avec ses 30 cm, il accompagne les jeux, les histoires et les câlins. Trois autres dinosaures l'attendent dans la même série."],
        details=["Taille : 30 cm", "Toucher : poil long et doux, rembourrage en fibre", "Une broderie sur le flanc"],
        dimensions="30 cm", matiere="Poil long et doux, rembourrage en fibre")


DINO_PASTEL = {"1": "Tricératops turquoise", "2": "Brontosaure vert", "3": "Ptérodactyle violet", "4": "T-rex corail", "5": "Stégosaure beige"}
DINO_DOUX = {"A": "Tricératops vert", "B": "Stégosaure vert", "C": "Brachiosaure turquoise", "D": "T-rex vert"}
# Coût DSERS par valeur finale (relevé 23/10), pour le test de coefficient.
COUT_PASTEL = {"1": (9.14, 18.02), "2": (7.35, 14.56), "3": (7.95, 18.41), "4": (9.92, 20.53), "5": (7.61, 15.69)}
PRIX_PASTEL = {"1": ("29.90", "54.90"), "2": ("24.90", "44.90"), "3": ("24.90", "54.90"), "4": ("29.90", "59.90"), "5": ("24.90", "44.90")}

FICHES_NOUV = {
    "girafe": {**BASE, "id": GID + "16108589351243",
        "titre": "Peluche girafe 20 ou 30 cm, toute tachetée",
        "handle": "peluche-girafe",
        "seo_titre": "Peluche girafe toute tachetée, 20 ou 30 cm | Calinuage",
        "seo_desc": "Une peluche girafe debout, toute tachetée, avec sa petite crinière et ses grands yeux. En 20 "
                    "ou 30 cm, à offrir ou à câliner. Livraison offerte.",
        "tags": ["peluche:girafe"],
        "accroche": "Un long cou, des taches partout, et un grand sourire.",
        "benefices": ["Des taches et une petite crinière", "20 ou 30 cm, au choix", "Debout sur ses quatre pattes"],
        "pourquoi": _pourquoi("La girafe qui fait sourire", [
            ("Une vraie bouille", "De grands yeux, un museau crème et un sourire brodé : elle a l'air ravie d'être là."),
            ("Tenue debout", "Sur ses quatre pattes brunes, elle se tient droite sur l'étagère comme sur le tapis."),
            ("Deux tailles", "20 cm pour la poche du sac, 30 cm pour les bras : choisissez la sienne.")]),
        "histoire": ["Un long cou, des petites cornes, une crinière brune et des taches orange partout : cette girafe a "
                     "tout d'une grande, en version câlin.",
                     "Elle se tient debout sur ses quatre pattes et regarde avec ses grands yeux. En 20 ou 30 cm, elle trouve "
                     "sa place partout."],
        "details": ["Tailles : 20 ou 30 cm", "Toucher : peluche douce, rembourrage en fibre", "Debout sur quatre pattes"],
        "dimensions": "20 ou 30 cm", "matiere": "Peluche douce, rembourrage en fibre",
        "options": {"Height": ("Taille", {"20cm": "20 cm", "30cm": "30 cm"})}, "options_retirees": ["Color"],
        "prix": {"20 cm": "19.90", "30 cm": "29.90"}, "couts": {"20 cm": 5.42, "30 cm": 9.15},
        "photos": _photos(["74926452146507", "74926452179275", "74926452212043", "74926452244811", "74926452277579",
                           "74926452310347"], "Peluche girafe tachetée debout")},
    "dino-pastel": {**BASE, "id": GID + "16108589384011", **dino_pastel("Tricératops turquoise"),
        "handle": "peluche-triceratops-turquoise",
        "options": {"Color": ("Dinosaure", DINO_PASTEL), "Height": ("Taille", {"30cm": "30 cm", "50cm": "50 cm"})},
        "prix": {f"{DINO_PASTEL[n]}|{t}": p for n, ps in PRIX_PASTEL.items() for t, p in zip(("30 cm", "50 cm"), ps)},
        "couts": {f"{DINO_PASTEL[n]}|{t}": c for n, cs in COUT_PASTEL.items() for t, c in zip(("30 cm", "50 cm"), cs)},
        "photos": _photos(["74926452474187", "74926452506955", "74926452572491", "74926452670795", "74926452703563",
                           "74926452736331", "74926452769099", "74926452801867"], "Peluche dinosaure pastel toute ronde")},
    "dino-doux": {**BASE, "id": GID + "16108589416779", **dino_doux("Tricératops vert"),
        "handle": "peluche-triceratops-vert-tout-doux",
        "options": {"Color": ("Dinosaure", DINO_DOUX)},
        "prix": {"*": "24.90"}, "couts": {"*": 7.33},
        "photos": _photos(["74926452932939", "74926453096779", "74926453129547", "74926453162315", "74926453195083",
                           "74926453227851"], "Peluche dinosaure à poil doux")},
    "tortue": {**BASE, "id": GID + "16108589285707",
        "titre": "Peluche tortue de mer 22 ou 28 cm, toute verte",
        "handle": "peluche-tortue-de-mer",
        "seo_titre": "Peluche tortue de mer verte, 22 ou 28 cm | Calinuage",
        "seo_desc": "Une peluche tortue de mer toute verte, avec sa carapace à motifs et ses grandes nageoires. En 22 "
                    "ou 28 cm, pour les amoureux de l'océan. Livraison offerte.",
        "tags": ["peluche:tortue"],
        "accroche": "Elle nage tout droit vers vos bras.",
        "benefices": ["Une carapace à jolis motifs", "De grandes nageoires toutes douces", "22 ou 28 cm, au choix"],
        "pourquoi": _pourquoi("Une petite tortue venue de l'océan", [
            ("Fidèle à la vraie", "Sa carapace dessinée et sa tête ronde rappellent les tortues de mer des documentaires."),
            ("Douce de partout", "Ses grandes nageoires souples s'enroulent autour du bras, son ventre est moelleux."),
            ("Pour les amoureux de la mer", "Le cadeau parfait après une visite à l'aquarium ou des vacances au bord de l'eau.")]),
        "histoire": ["Une tête ronde aux grands yeux noirs, une carapace à motifs et quatre grandes nageoires : cette "
                     "tortue de mer a quitté l'océan pour un câlin.",
                     "Toute verte et toute douce, elle se pose sur l'étagère ou se glisse dans le sac. En 22 ou 28 cm."],
        "details": ["Tailles : 22 ou 28 cm", "Toucher : peluche douce, rembourrage en fibre", "Carapace à motifs"],
        "dimensions": "22 ou 28 cm", "matiere": "Peluche douce, rembourrage en fibre",
        "options": {"Height": ("Taille", {"22cm": "22 cm", "28cm": "28 cm"})}, "options_retirees": ["Color"],
        "prix": {"22 cm": "24.90", "28 cm": "34.90"}, "couts": {"22 cm": 6.44, "28 cm": 10.29},
        "photos": _photos(["74926451720523", "74926451818827", "74926451851595", "74926451917131"], "Peluche tortue de mer verte")},
    "herisson": {**BASE, "id": GID + "16108589252939",
        "titre": "Peluche hérisson tout doux, de 11 à 22 cm",
        "handle": "peluche-herisson",
        "seo_titre": "Peluche hérisson tout doux, de 11 à 22 cm | Calinuage",
        "seo_desc": "Une peluche hérisson assise, au ventre beige et aux piquants tout doux. En 11, 13, 17 ou 22 cm, "
                    "le petit compagnon des câlins. Livraison offerte.",
        "tags": ["peluche:herisson"],
        "accroche": "Ses piquants ne piquent pas, promis.",
        "benefices": ["Des piquants tout doux au toucher", "Un ventre beige à câliner", "Quatre tailles, de 11 à 22 cm"],
        "pourquoi": _pourquoi("Le hérisson qu'on peut serrer", [
            ("Des piquants en peluche", "Son dos imite les piquants du hérisson, mais en poil long et doux. On le caresse dans tous les sens."),
            ("Une petite bouille", "Un museau rond, de petites oreilles et des pattes en avant : il a l'air d'attendre un câlin."),
            ("La taille qu'il vous faut", "11 cm pour la poche, 22 cm pour les bras : quatre tailles pour le même petit hérisson.")]),
        "histoire": ["Assis sur son derrière, les pattes en avant, ce petit hérisson a un ventre beige tout doux et un dos "
                     "de piquants... en peluche.",
                     "Il ne pique pas : son dos se caresse comme un nuage. Choisissez sa taille, de 11 à 22 cm."],
        "details": ["Tailles : 11, 13, 17 ou 22 cm", "Toucher : peluche douce, dos à poil long", "Assis, pattes en avant"],
        "dimensions": "11, 13, 17 ou 22 cm", "matiere": "Peluche douce, rembourrage en fibre",
        "options": {"Height": ("Taille", {"11cm": "11 cm", "13cm": "13 cm", "17cm": "17 cm", "22cm": "22 cm"})},
        "options_retirees": ["Color"],
        "prix": {"11 cm": "19.90", "13 cm": "24.90", "17 cm": "29.90", "22 cm": "39.90"},
        "couts": {"11 cm": 4.40, "13 cm": 7.68, "17 cm": 9.29, "22 cm": 12.50},
        "photos": _photos(["74926451589451"], "Peluche hérisson assis, ventre beige")},
}

FAMILLES_NOUV = {
    "dino-pastel": dict(option="Dinosaure", vedette="Tricératops turquoise", pastilles="Dinosaure", gabarit=dino_pastel,
                        slides=[], fiches=FICHES_NOUV, **{k: v for k, v in BASE.items()}),
    "dino-doux": dict(option="Dinosaure", vedette="Tricératops vert", pastilles="Dinosaure", gabarit=dino_doux,
                      slides=[], fiches=FICHES_NOUV, **{k: v for k, v in BASE.items()}),
}
VALEURS_NOUV = {"dino-pastel": list(DINO_PASTEL.values()), "dino-doux": list(DINO_DOUX.values())}


def poser(env, cles=None, transport=None):
    verifier_boutique(env, fp.BOUTIQUE, transport=transport)
    for cle in cles or FICHES_NOUV:
        fp.poser_fiche(env, cle, transport=transport, fiches=FICHES_NOUV)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"), sys.argv[1:] or None)
