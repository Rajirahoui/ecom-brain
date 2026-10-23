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


# --- Produits importés en plus le 23/10 (N1, N2, N4, N8, N9), gardés après contrôle ---------------

def oie(v):
    c = v.lower()
    return dict(
        titre=f"Peluche oie {c}, 50 cm, toute molle",
        seo_titre=f"Peluche oie {c} 50 cm, toute molle | Calinuage",
        seo_desc=(f"Une grande peluche oie {c} de 50 cm, toute molle, aux longues pattes orange. Elle se serre "
                  "comme un coussin et fait rire. Livraison offerte."),
        tags=["peluche:oie", "serie:oie-50"],
        accroche="Une grande oie toute molle, qui se laisse serrer.",
        benefices=["50 cm de câlins tout mous", "Longues pattes et bec orange", "Sept coloris au choix"],
        pourquoi=_pourquoi("La grande oie qu'on serre fort", [
            ("Toute molle", "Son corps se laisse aller dans les bras, ses ailes se plient : on la serre comme un gros coussin."),
            ("Une vraie dégaine", "Un long cou, un bec orange et deux grandes pattes qui pendent : impossible de ne pas sourire."),
            ("Sept coloris", "Blanche, grise, beige, jaune, rose, bleue ou arc-en-ciel : chacun choisit la sienne.")]),
        histoire=[f"Elle s'étale de tout son long, ailes ouvertes et pattes en arrière : cette oie {c} de 50 cm est une invitation au câlin.",
                  "Son poil est doux, son corps tout mou. Elle se pose sur le canapé, se serre devant un dessin animé et suit partout."],
        details=["Taille : 50 cm", "Toucher : peluche douce, corps tout mou", f"Coloris : {c}"],
        dimensions="50 cm", matiere="Peluche douce, rembourrage en fibre")


def ours_boucle(v):
    c = v.lower()
    return dict(
        titre=f"Peluche ours {c} tout bouclé, 29 cm",
        seo_titre=f"Peluche ours {c} tout bouclé, 29 cm | Calinuage",
        seo_desc=(f"Un ours en peluche {c} au poil tout bouclé, assis, 29 cm. Le nounours classique, doux et "
                  "rassurant, à offrir ou à garder. Livraison offerte."),
        tags=["peluche:ours", "serie:ours-boucle"],
        accroche="Le nounours d'autrefois, tout bouclé.",
        benefices=["Un poil bouclé si doux", "29 cm, assis, la bonne taille", "Beige ou brun, au choix"],
        pourquoi=_pourquoi("Le nounours qu'on garde toute sa vie", [
            ("Un vrai classique", "Ses oreilles rondes, son museau et ses petits yeux noirs : c'est l'ours en peluche tel qu'on l'imagine."),
            ("Tout bouclé", "Son poil frisé est doux sous les doigts. On le caresse, on le serre, il ne se lasse jamais."),
            ("À offrir", "Un cadeau qui traverse les années, et qu'on retrouve un jour sur l'étagère de sa chambre d'adulte.")]),
        histoire=[f"Assis, les pattes en avant, cet ours {c} a le poil tout bouclé et un museau tout doux.",
                  "Avec ses 29 cm, il se prend dans les bras et trouve sa place partout. Il existe en beige et en brun."],
        details=["Taille : 29 cm, assis", "Toucher : poil bouclé très doux", f"Coloris : {c}"],
        dimensions="29 cm", matiere="Peluche bouclée, rembourrage en fibre")


def singe(v):
    c = v.lower()
    return dict(
        titre=f"Peluche singe {c} à longs bras, 70 cm",
        seo_titre=f"Peluche singe {c} à longs bras, 70 cm | Calinuage",
        seo_desc=(f"Une peluche singe {c} de 70 cm aux très longs bras, qui s'accroche partout grâce à ses "
                  "mains à scratch. Le copain des jeux. Livraison offerte."),
        tags=["peluche:singe", "serie:singe-70"],
        accroche="Il s'accroche à tout, surtout à vous.",
        benefices=["Des bras de 70 cm qui s'enroulent", "Mains à scratch, il s'accroche", "Quatre coloris rigolos"],
        pourquoi=_pourquoi("Le singe qui s'accroche partout", [
            ("Des bras immenses", "Ses longs bras s'enroulent autour du cou pour un câlin, ou autour du bras pour une promenade."),
            ("Il s'accroche", "Ses mains se ferment par un scratch : il se suspend au lit, à la poussette, au portemanteau."),
            ("Quatre couleurs", "Rose, rouge, orange ou brun : un singe plein de gaieté pour la chambre.")]),
        histoire=[f"Ce singe {c} a une bouille rieuse, une longue queue et surtout des bras immenses.",
                  "Ses mains se referment par un scratch : il s'accroche, se suspend et fait le clown. 70 cm de bonne humeur."],
        details=["Longueur : 70 cm, bras compris", "Mains à scratch", f"Coloris : {c}"],
        dimensions="70 cm", matiere="Peluche douce, rembourrage en fibre")


OIE = {"White": "Blanche", "Grey": "Grise", "Brown": "Beige", "Yellow": "Jaune", "Pink": "Rose", "Blue": "Bleue", "Color": "Arc-en-ciel"}
OURS_BOUCLE = {"A": "Beige", "B": "Brun"}
SINGE = {"01": "Rose", "02": "Rouge", "03": "Orange", "04": "Brun"}

FICHES_NOUV.update({
    "oie-50": {**BASE, "id": GID + "16108589678923", **oie("Blanche"), "handle": "peluche-oie-blanche",
        "options": {"Color": ("Coloris", OIE)}, "options_retirees": ["Height"],
        "prix": {"*": "24.90"}, "couts": {"*": 7.50},
        "photos": _photos(["74926456176971", "74926456209739", "74926456242507", "74926456275275", "74926456340811",
                           "74926456373579", "74926456406347", "74926456439115", "74926456471883", "74926456504651",
                           "74926456537419", "74926456570187"], "Grande peluche oie toute molle")},
    "ours-boucle": {**BASE, "id": GID + "16108589646155", **ours_boucle("Beige"), "handle": "peluche-ours-beige-tout-boucle",
        "options": {"Color": ("Coloris", OURS_BOUCLE)}, "options_retirees": ["Height"],
        "prix": {"*": "34.90"}, "couts": {"*": 11.09},
        "photos": _photos(["74926455914827", "74926455947595", "74926455980363", "74926456013131", "74926456045899",
                           "74926456078667", "74926456111435", "74926456144203"], "Peluche ours tout bouclé assis")},
    "singe": {**BASE, "id": GID + "16108589121867", **singe("Rose"), "handle": "peluche-singe-rose-a-longs-bras",
        "options": {"Color": ("Coloris", SINGE)},
        "prix": {"*": "24.90"}, "couts": {"*": 6.48},
        "photos": _photos(["74926449262923", "74926449361227", "74926449393995", "74926449426763", "74926449459531"],
                          "Peluche singe à longs bras")},
    "avocat": {**BASE, "id": GID + "16108588990795",
        "titre": "Peluche avocat 45 ou 60 cm, toute ronde",
        "handle": "peluche-avocat",
        "seo_titre": "Peluche avocat tout rond, 45 ou 60 cm | Calinuage",
        "seo_desc": "Une peluche avocat toute ronde, avec son gros noyau, ses petites jambes et un clin d'œil. En 45 "
                    "ou 60 cm, le coussin qui fait sourire. Livraison offerte.",
        "tags": ["peluche:avocat"],
        "accroche": "Un avocat qui fait un clin d'œil, forcément, on craque.",
        "benefices": ["Un gros noyau tout doux", "Un clin d'œil et des jambes", "45 ou 60 cm, comme un coussin"],
        "pourquoi": _pourquoi("Le fruit le plus câlin", [
            ("Une bouille rigolote", "Un clin d'œil, des joues roses et deux petites jambes : il a l'air de bien s'amuser."),
            ("Comme un coussin", "Tout rond et moelleux, il se cale dans le dos sur le canapé ou se serre devant un film."),
            ("Un cadeau qui étonne", "Pour ceux qui ont déjà toutes les peluches animaux : celui-là, ils ne l'attendent pas.")]),
        "histoire": ["Vert tendre, un gros noyau marron au milieu, un clin d'œil et deux petites jambes : cet avocat a tout "
                     "pour plaire.",
                     "Tout rond et moelleux, il sert de coussin autant que de peluche. En 45 ou 60 cm."],
        "details": ["Tailles : 45 ou 60 cm", "Toucher : peluche douce, rembourrage en fibre", "Noyau et jambes en peluche marron"],
        "dimensions": "45 ou 60 cm", "matiere": "Peluche douce, rembourrage en fibre",
        "options": {"Height": ("Taille", {"45cm": "45 cm", "60cm": "60 cm"})}, "options_retirees": ["Color"],
        "supprimer": [{"Height": "85cm"}],
        "prix": {"45 cm": "34.90", "60 cm": "74.90"}, "couts": {"45 cm": 10.16, "60 cm": 26.66},
        "photos": _photos(["74926448017739", "74926448050507", "74926448083275", "74926448116043", "74926448148811",
                           "74926448181579", "74926448214347"], "Peluche avocat tout rond avec son noyau")},
    "ours-coeur": {**BASE, "id": GID + "16108588958027",
        "titre": "Peluche ours cœur « Love », 25 cm",
        "handle": "peluche-ours-coeur-love",
        "seo_titre": "Peluche ours avec cœur « Love », 25 cm | Calinuage",
        "seo_desc": "Un ours en peluche beige de 25 cm qui tient un grand cœur rouge brodé « Love ». Pour dire je "
                    "t'aime sans un mot, à offrir à tout âge. Livraison offerte.",
        "tags": ["peluche:ours"],
        "accroche": "Il tient son cœur dans ses pattes.",
        "benefices": ["Un grand cœur rouge brodé", "25 cm, assis, tout doux", "Le cadeau qui dit je t'aime"],
        "pourquoi": _pourquoi("Un je t'aime en peluche", [
            ("Un message tout simple", "Son cœur rouge porte le mot « Love » brodé : pas besoin d'en dire plus."),
            ("Tout doux", "Un poil beige soyeux, un museau crème, de petits yeux noirs : un nounours qu'on a envie de serrer."),
            ("Pour toutes les occasions", "Une naissance, un anniversaire, une Saint-Valentin ou juste un mot doux.")]),
        "histoire": ["Assis, il serre contre lui un grand cœur rouge brodé du mot « Love ».",
                     "Son poil beige est soyeux, son museau tout doux. 25 cm de tendresse à offrir sans attendre d'occasion."],
        "details": ["Taille : 25 cm, assis", "Toucher : poil soyeux", "Cœur rouge brodé « Love »"],
        "dimensions": "25 cm", "matiere": "Peluche douce, rembourrage en fibre",
        "options": {"Height": ("Taille", {"25cm": "25 cm"})}, "options_retirees": ["Color"],
        "prix": {"*": "24.90"}, "couts": {"*": 6.05},
        "photos": _photos(["74926447821131", "74926447853899", "74926447952203"], "Peluche ours beige avec cœur rouge Love")},
})

FAMILLES_NOUV = {
    "dino-pastel": dict(option="Dinosaure", vedette="Tricératops turquoise", pastilles="Dinosaure", gabarit=dino_pastel,
                        slides=[], fiches=FICHES_NOUV, **{k: v for k, v in BASE.items()}),
    "dino-doux": dict(option="Dinosaure", vedette="Tricératops vert", pastilles="Dinosaure", gabarit=dino_doux,
                      slides=[], fiches=FICHES_NOUV, **{k: v for k, v in BASE.items()}),
}
FAMILLES_NOUV.update({
    "oie-50": dict(option="Coloris", vedette="Blanche", pastilles="Coloris", gabarit=oie, slides=[], fiches=FICHES_NOUV, **BASE),
    "ours-boucle": dict(option="Coloris", vedette="Beige", pastilles="Coloris", gabarit=ours_boucle, slides=[], fiches=FICHES_NOUV, **BASE),
    "singe": dict(option="Coloris", vedette="Rose", pastilles="Coloris", gabarit=singe, slides=[], fiches=FICHES_NOUV, **BASE),
})
VALEURS_NOUV = {"dino-pastel": list(DINO_PASTEL.values()), "dino-doux": list(DINO_DOUX.values()),
                "oie-50": list(OIE.values()), "ours-boucle": list(OURS_BOUCLE.values()), "singe": list(SINGE.values())}


def poser(env, cles=None, transport=None):
    verifier_boutique(env, fp.BOUTIQUE, transport=transport)
    for cle in cles or FICHES_NOUV:
        fp.poser_fiche(env, cle, transport=transport, fiches=FICHES_NOUV)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"), sys.argv[1:] or None)
