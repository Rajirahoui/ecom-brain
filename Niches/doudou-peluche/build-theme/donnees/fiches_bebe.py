"""Fiches bébé importées par DSERS le 23/10 : doudous plats, couverture doudou, plaid, lange.

Données lues dans `_donnees/bebe-2026-10-23.json` (relevé du 23/10) ; prix validés par Raji le 23/10.
Même moteur que les peluches (`fiches_peluches.poser_fiche`), produits laissés en DRAFT.
Aucune promesse de sommeil : rien de mou dans le lit de bébé (recommandation couchage).
Couverture et plaid sont scindés ensuite (une couleur ou un animal = une fiche) par fiches_couleurs.py.
Usage : python3 donnees/fiches_bebe.py [cle]   (sans cle : toutes les fiches)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from boutique import charger_env, verifier_boutique  # noqa: E402
import fiches_peluches as fp  # noqa: E402

GID = "gid://shopify/Product/"


def slug(t):
    import re
    import unicodedata
    t = unicodedata.normalize("NFKD", t.lower().replace("œ", "oe")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _de(a):
    return f"d'{a}" if a[0] in "aeiouéèhy" else f"de {a}"


def _photos(ids, alt, refus=()):
    return [(i, alt) for i in ids if i not in refus]


def _pourquoi(titre, cartes):
    return {"titre": titre, "cartes": [{"titre": a, "texte": b} for a, b in cartes]}


# --- Gabarits des familles scindées (v = libellé de la valeur : « Lapin gris », « Vert sauge »...) ---

def couverture(v):
    a = v.lower()
    return dict(
        titre=f"Couverture doudou {a}, 76 x 76 cm",
        seo_titre=f"Couverture doudou {a}, toute douce | Calinuage",
        seo_desc=(f"Une couverture toute douce de 76 x 76 cm avec une tête {_de(a)} en peluche. Elle se roule "
                  "en doudou et se déplie en plaid. Livraison offerte."),
        tags=["format:couverture", f"motif:{slug(v)}"],
        accroche="Roulée, c'est un doudou. Dépliée, une couverture.",
        benefices=['Roulée, déroulée : toujours son refuge',
                   'Sa petite tête se niche contre sa joue',
                   'Le cadeau de naissance qui fait fondre'],
        pourquoi=_pourquoi('Deux en un, et tout en douceur', [
            ('Son refuge tout doux', 'Roulée sur elle-même, la couverture devient une peluche à serrer. Sa petite tête toute douce se niche contre la joue, et le calme revient.'),
            ('Partout avec lui', "Dépliée, elle couvre les genoux en promenade, dans la poussette ou sur le canapé. Où qu'il soit, il retrouve sa douceur."),
            ('Un cadeau qui fait fondre', "Livrée roulée et nouée d'un ruban, elle se glisse telle quelle dans le paquet. Les parents l'ouvrent, et fondent.")]),
        histoire=[f"Une tête {_de(a)} en peluche, un grand carré tout doux : cette couverture se roule en doudou ou se déplie en plaid.",
                  "Son polyester au toucher velours est très doux. Avec ses 76 x 76 cm, elle accompagne les promenades en "
                  "poussette et les câlins sur le canapé."],
        details=["Taille : 76 x 76 cm dépliée", "Matière : polyester au toucher velours", f"Animal : {a}"],
        dimensions="76 x 76 cm", matiere="Polyester au toucher velours")


def plaid(v):
    c = v.lower()
    return dict(
        titre=f"Plaid bébé tricoté {c}, 90 x 70 cm, 100 % coton",
        seo_titre=f"Plaid bébé tricoté {c} en coton | Calinuage",
        seo_desc=(f"Un plaid bébé tricoté {c} en 100 % coton, 90 x 70 cm, avec ses petits jours ajourés et son "
                  "bord picot. Livraison offerte."),
        tags=["textile:plaid", "cadeau"],
        accroche="Une maille douce, des petits jours, et beaucoup de tendresse.",
        benefices=["Une maille d'antan pleine de tendresse",
                   'Bien au chaud pour les balades',
                   "Le cadeau qu'on garde des années"],
        pourquoi=_pourquoi("La douceur d'une maille d'antan", [
            ('Tricoté comme autrefois', "Ses petits jours ajourés et son bord picot rappellent le tricot de nos grand-mères. Une douceur qu'on reconnaît au premier toucher."),
            ('Au chaud en promenade', 'Posé sur ses jambes dans la poussette ou sur le transat, il garde bébé bien au chaud, tout en coton.'),
            ('Le cadeau qui se transmet', 'Il se plie joliment dans une boîte, se garde après les premiers mois, et se transmet parfois au petit frère ou à la petite sœur.')]),
        histoire=[f"Un plaid {c} tricoté en 100 % coton, avec de petits jours ajourés et un bord picot tout autour.",
                  "Il se pose sur les jambes dans la poussette, se plie dans le sac à langer, et apporte une touche douce à la chambre."],
        details=["Taille : 90 x 70 cm", "Matière : 100 % coton", "Maille ajourée, bord picot"],
        dimensions="90 x 70 cm", matiere="100 % coton")


COUVERTURE_ANIMAUX = {"1layer brown rabbit": "Lapin gris", "1layer white sheep": "Agneau blanc", "1layer brown": "Éléphant taupe",
                      "1layer pink elephant": "Éléphant rose", "1layer blue bear": "Ours bleu"}
PLAID_COULEURS = {"82W1641": "Beige", "82W1641 1": "Rose", "82W1641 2": "Crème", "82W1641 3": "Vert sauge", "82W1641 4": "Bleu"}

# --- Une page par imprimé (doudou plat) et par coloris (oie), Raji 23/10 : SEO, une requête par page ---
DOUDOU_PLAT_MOTIFS = {  # au féminin : la phrase suit toujours « gaze »
    "Petites fleurs": "semée de petits brins de fleurs des champs", "Pissenlits": "semée d'aigrettes de pissenlit",
    "Bouquet": "couverte de bouquets de fleurs ocre et jaunes", "Arc-en-ciel gris": "semée de petits arcs-en-ciel bruns sur fond grège",
    "Fleurs jaunes": "semée de petites fleurs jaunes", "Blanc uni": "toute blanche, sans motif",
    "Arc-en-ciel": "semée d'arcs-en-ciel aux tons doux", "Oursons câlins": "semée d'oursons qui se font un câlin",
    "Oursons": "semée de petits oursons bruns", "Léopard": "imprimée de taches léopard brun chocolat",
    "Têtes d'ours": "semée de petites têtes d'ours brunes",
}


def doudou_plat(v):
    m = DOUDOU_PLAT_MOTIFS[v]
    a = v.lower()
    return dict(
        titre=f"Doudou plat lapin {a}, gaze de coton",
        seo_titre=f"Doudou plat lapin {a} en gaze | Calinuage",
        seo_desc=f"Doudou plat lapin en gaze de coton {m}, 30 x 30 cm, aux quatre coins noués."
                 + (" Doux et léger, à offrir." if len(m) < 30 else "") + " Livraison offerte.",
        tags=["format:plat", "animal:lapin", "cadeau", f"motif:{slug(v)}"],
        accroche=f"{v}, sur un carré de gaze tout doux.",
        benefices=["Doudou oublié ? Son jumeau l'attend",
                   'Son odeur, sa douceur : son monde',
                   "Le tout premier ami, celui qu'on garde"],
        pourquoi=_pourquoi('Son doudou, et son jumeau', [
            ('Le drame du doudou oublié', "Oublié à la crèche, perdu au parc : avec la formule 1 + 1, le second coûte 5 € de moins, et son jumeau l'attend à la maison."),
            ('Son odeur, son petit monde', f'Sa gaze de coton {m} se froisse dans la main et se pose contre la joue. Il le serre, le respire, et tout redevient doux.'),
            ('Le tout premier ami', 'Quatre coins noués, deux longues oreilles : de quoi tenir, tirer, serrer. Ce petit carré devient son tout premier compagnon.')]),
        histoire=[f"Une petite tête de lapin aux oreilles souples, un carré de gaze {m} : c'est le doudou plat {a}, "
                  "celui que l'on garde contre soi.",
                  "Sa gaze de coton est légère et respirante, ses quatre coins noués se tiennent bien en main. "
                  "Le même doudou existe en dix autres imprimés, à voir juste au-dessus."],
        details=["Taille : 30 x 30 cm", "Poids : 38 g", "Matière : gaze de coton", f"Imprimé : {a}"],
        dimensions="30 x 30 cm", matiere="Gaze de coton")


OIE_COLORIS = {  # au féminin : la phrase suit toujours « gaze »
    "Rose à nœuds": "rose semée de petits nœuds", "Gris oursons": "grise imprimée de têtes d'ours colorées",
    "Blanc dinosaures": "blanche imprimée de petits dinosaures", "Gris lapins": "grise imprimée de petits lapins",
    "Kaki étoiles": "crème semée de petites étoiles kaki", "Moutarde imprimé": "moutarde imprimée de feuillages",
    "Vert cerises": "vert d'eau semée de petites cerises", "Vichy vert": "en vichy vert et blanc",
    "Fleuri": "crème à petites fleurs brunes", "Kaki": "kaki unie", "Gris": "grise unie", "Vert sapin": "vert sapin unie",
    "Rose": "rose poudré unie", "Brique": "brique unie", "Bleu": "bleue unie", "Crème": "crème unie, bec et pattes moutarde",
}


def oie(v):
    c = OIE_COLORIS[v]
    a = v.lower()
    return dict(
        titre=f"Doudou oie personnalisé {a}, prénom brodé",
        seo_titre=f"Doudou personnalisé oie {a} | Calinuage",
        seo_desc=(f"Un doudou plat oie en gaze {c}, avec le prénom de l'enfant brodé. Un cadeau de naissance qui se "
                  "garde. Livraison offerte."),
        tags=["format:plat", "format:perso", "animal:oie", "cadeau", f"coloris:{slug(v)}"],
        accroche=f"Son prénom, brodé sur l'oie {a}.",
        benefices=['Son prénom, brodé pour toujours',
                   'On reconnaît son doudou entre mille',
                   "Le cadeau de naissance qu'on garde"],
        pourquoi=_pourquoi("Un doudou qui n'est qu'à lui", [
            ("Son prénom, rien qu'à lui", 'Le prénom de votre enfant est brodé sur la gaze. Le jour où il saura le lire, il saura aussi que ce doudou a toujours été le sien.'),
            ('Reconnu entre mille', 'Chez la nounou, à la crèche, chez mamie : son prénom brodé dit à tout le monde que ce doudou-là est le sien.'),
            ("Le cadeau qu'on garde", 'Un doudou brodé ne se perd pas dans la pile des cadeaux. Il se garde, longtemps après.')]),
        histoire=[f"Une tête d'oie toute ronde, un grand triangle de gaze {c}, deux petites pattes : ce doudou plat se tient "
                  "d'une main et se serre contre soi.",
                  "Le prénom de votre enfant est brodé sur la gaze. La même oie existe en quinze autres coloris, à voir juste au-dessus."],
        details=["Prénom brodé sur la gaze", "Matière : gaze", f"Coloris : {a}"],
        dimensions="", matiere="Gaze")


FICHES_BEBE = {
    "doudou-plat-lapin": {
        "id": GID + "16108589449547", "releve": "B1", "statut": "DRAFT", "type": "Doudou", "format": "plat",
        "titre": "Doudou plat lapin en gaze de coton, 11 imprimés",
        "handle": "doudou-plat-lapin-gaze-de-coton",
        "seo_titre": "Doudou plat lapin en gaze de coton | Calinuage",
        "seo_desc": "Un doudou plat lapin en gaze de coton, 30 x 30 cm, aux quatre coins noués. Onze imprimés doux à "
                    "choisir, à offrir ou à garder. Livraison offerte.",
        "tags": ["format:plat", "animal:lapin", "cadeau"],
        "accroche": "Une petite tête de lapin, un carré de gaze tout doux.",
        "benefices": ["Gaze de coton douce et légère", "30 x 30 cm, se glisse partout", "11 imprimés au choix"],
        "pourquoi": _pourquoi("Le doudou qu'on attrape d'une main", [
            ("Doux comme un lange", "Sa gaze de coton est fine et souple. Elle se froisse dans la main et se pose contre la joue."),
            ("Des coins à attraper", "Quatre coins noués, deux longues oreilles : de quoi tenir, tirer, serrer. Les petites mains adorent."),
            ("Léger, il suit partout", "38 g à peine : il tient dans le sac à langer, la poussette, la poche du manteau.")]),
        "histoire": ["Une petite tête de lapin aux oreilles souples, un carré de gaze plié comme un mouchoir : c'est le doudou "
                     "plat, celui que l'on garde contre soi.",
                     "Sa gaze de coton est légère et respirante. Ses quatre coins noués se tiennent bien en main. Petites fleurs, "
                     "oursons, arc-en-ciel ou léopard : onze imprimés pour trouver le sien."],
        "details": ["Taille : 30 x 30 cm", "Poids : 38 g", "Matière : gaze de coton", "11 imprimés"],
        "dimensions": "30 x 30 cm", "matiere": "Gaze de coton",
        "options": {"Color": ("Imprimé", {"Floral": "Petites fleurs", "Dandelion": "Pissenlits", "Multifloral": "Bouquet",
                                          "Grey rainbow": "Arc-en-ciel gris", "Yellow flower": "Fleurs jaunes", "White": "Blanc uni",
                                          "White rainbow": "Arc-en-ciel", "Double bear": "Oursons câlins", "Single bear": "Oursons",
                                          "Leopard": "Léopard", "Bear head": "Têtes d'ours"})},
        "prix": {"*": "19.90"},
        "photos": _photos(["74926453391691", "74926453424459", "74926453457227", "74926453489995", "74926453522763",
                           "74926453555531", "74926453588299", "74926453621067", "74926453653835", "74926453686603",
                           "74926453719371", "74926453752139", "74926453784907", "74926453817675", "74926453850443",
                           "74926453883211", "74926453915979"],
                          "Doudou plat lapin en gaze de coton aux quatre coins noués", refus={"74926453555531"}),
    },
    "doudou-oie-prenom": {
        "id": GID + "16108597018955", "releve": "B3", "statut": "DRAFT", "type": "Doudou", "format": "plat",
        "titre": "Doudou oie personnalisé, prénom brodé",
        "handle": "doudou-oie-personnalise",
        "seo_titre": "Doudou oie personnalisé au prénom brodé | Calinuage",
        "seo_desc": "Un doudou plat oie en gaze, avec le prénom de l'enfant brodé. Seize coloris, du crème au vichy vert. "
                    "Un cadeau qui se garde. Livraison offerte.",
        "tags": ["format:plat", "format:perso", "animal:oie", "cadeau"],
        "accroche": "Son prénom, brodé sur son tout premier doudou.",
        "benefices": ["Le prénom brodé sur la gaze", "16 coloris, unis ou imprimés", "Bec, pattes et coins à attraper"],
        "pourquoi": _pourquoi("Un doudou qui n'est qu'à lui", [
            ("Son prénom, rien qu'à lui", "Le prénom de l'enfant est brodé sur la gaze. On reconnaît son doudou entre mille, chez la nounou comme chez mamie."),
            ("Une oie pleine de caractère", "Un long cou, un bec, deux pattes qui dépassent : l'oie a une vraie bouille, et des recoins à attraper."),
            ("Le cadeau qu'on garde", "Un doudou brodé ne se perd pas dans la pile des cadeaux. Il se garde, longtemps après.")]),
        "histoire": ["Une tête d'oie toute ronde, un grand triangle de gaze, deux petites pattes : ce doudou plat se tient "
                     "d'une main et se serre contre soi.",
                     "Le prénom de votre enfant est brodé sur la gaze. Seize coloris, des tons unis aux imprimés vichy, cerises ou étoiles."],
        "details": ["Prénom brodé sur la gaze", "Matière : gaze", "16 coloris"],
        "dimensions": "", "matiere": "Gaze",
        "options": {"Color": ("Coloris", {"Pink Bow": "Rose à nœuds", "Gray Bear": "Gris oursons", "White dinosaur": "Blanc dinosaures",
                                          "Gray Rabbit": "Gris lapins", "Khaki Star": "Kaki étoiles", "Khaki Umbrella": "Moutarde imprimé",
                                          "Green Cherry": "Vert cerises", "Green Square": "Vichy vert", "Khaki Flower": "Fleuri",
                                          "Khaki": "Kaki", "Gray": "Gris", "Black Green": "Vert sapin", "Pink": "Rose",
                                          "Wine Red": "Brique", "Blue": "Bleu", "Beige": "Crème"})},
        "prix": {"*": "29.90"},
        "photos": _photos(["74926482817355", "74926482850123", "74926482882891", "74926482915659", "74926482948427",
                           "74926482981195", "74926483013963", "74926483046731", "74926483079499", "74926483112267",
                           "74926483145035", "74926483177803", "74926483210571", "74926483243339", "74926483276107",
                           "74926483308875", "74926483341643", "74926483374411", "74926483407179", "74926483439947",
                           "74926483472715", "74926483505483"],
                          "Doudou plat oie en gaze", refus={"74926482850123", "74926482981195"}),
    },
    "couverture-doudou": {
        "id": GID + "16108589482315", "releve": "B4", "statut": "DRAFT", "type": "Couverture", "format": "plat",
        **couverture("Lapin gris"), "handle": "couverture-doudou-lapin-gris",
        "options": {"Color": ("Animal", COUVERTURE_ANIMAUX)},
        "options_retirees": ["Ships From"],
        "supprimer": [{"Color": c} for c in ("2layer pink elephant", "2layer brown bear", "2layer white sheep", "2layer brown rabbit")],
        "prix": {"*": "34.90"},
        "photos": _photos(["74926454473035", "74926454505803", "74926454538571", "74926454571339", "74926454604107",
                           "74926454636875", "74926454669643", "74926454702411", "74926454735179", "74926454767947",
                           "74926454800715", "74926454833483", "74926454866251", "74926454899019", "74926454931787"],
                          "Couverture doudou à tête d'animal, roulée et nouée d'un ruban"),
    },
    "plaid-bebe": {
        "id": GID + "16108589515083", "releve": "B5", "statut": "DRAFT", "type": "Plaid", "format": "textile",
        **plaid("Rose"), "handle": "plaid-bebe-tricote-rose",
        "options": {"Color": ("Coloris", PLAID_COULEURS)},
        "prix": {"*": "39.90"},
        "photos": _photos(["74926454047051", "74926454079819", "74926454112587", "74926454145355", "74926454178123",
                           "74926454210891", "74926454243659", "74926454276427", "74926454309195", "74926454341963",
                           "74926454374731"], "Plaid bébé tricoté en coton, petits jours ajourés et bord picot"),
    },
    "lange-oursons": {
        "id": GID + "16108589547851", "releve": "B6", "statut": "DRAFT", "type": "Lange", "format": "textile",
        "titre": "Lange bébé en mousseline, oursons, 80 x 65 cm",
        "handle": "lange-bebe-mousseline-oursons",
        "seo_titre": "Lange bébé en mousseline imprimé oursons | Calinuage",
        "seo_desc": "Un lange en mousseline imprimé oursons, 80 x 65 cm, bordé de franges. Léger et doux, il sert du "
                    "matin au soir, à la maison comme en balade. Livraison offerte.",
        "tags": ["textile:lange", "cadeau"],
        "accroche": "Léger comme un voile, doux comme un câlin.",
        "benefices": ['Léger comme un voile sur sa peau', 'De la poussette au parc, toujours là', "Le cadeau de naissance plein d'oursons"],
        "pourquoi": _pourquoi('Le lange qui sert à tout', [
            ('Léger comme un voile', "Sa mousseline est fine et douce : posée sur l'épaule, sur la poussette ou contre la joue, elle ne pèse rien."),
            ('Toujours sous la main', "Sur l'épaule pour le rot, sur la poussette contre le soleil, dans le sac pour le change : il est de tous les moments."),
            ("Un cadeau plein d'oursons", "Ses oursons qui se font des câlins et ses franges douces attendrissent dès l'ouverture du paquet.")]),
        "histoire": ["Un grand carré de mousseline imprimé d'oursons, bordé de franges : le lange est l'accessoire qu'on attrape "
                     "tous les jours.",
                     "Coton et polyester, il est léger et doux. Ses 80 x 65 cm couvrent l'épaule au moment du rot ou servent de "
                     "petite couverture les jours chauds."],
        "details": ["Taille : 80 x 65 cm", "Matière : mousseline coton et polyester", "Imprimé oursons, bord à franges"],
        "dimensions": "80 x 65 cm", "matiere": "Mousseline coton et polyester",
        "options": {"Color": ("Taille", {"80X65cm": "80 x 65 cm"})},
        "prix": {"*": "24.90"},
        "photos": _photos(["74926455030091", "74926455062859", "74926455095627", "74926455128395", "74926455161163"],
                          "Lange bébé en mousseline imprimé oursons, bord à franges"),
    },
}

# Scission (une couleur ou un animal = une fiche) par fiches_couleurs.poser_famille, apres le carrousel.
# Aucune slide de famille partagee : la couverture « lapin » sur la fiche « ours bleu » serait fausse.
FAMILLES_BEBE = {
    "couverture-doudou": dict(option="Animal", vedette="Lapin gris", pastilles="Animal", gabarit=couverture, slides=[],
                              fiches=FICHES_BEBE, statut="DRAFT", type="Couverture", format="plat"),
    "plaid-bebe": dict(option="Coloris", vedette="Rose", pastilles="Coloris", gabarit=plaid, slides=[],
                       fiches=FICHES_BEBE, statut="DRAFT", type="Plaid", format="textile"),
}
FAMILLES_BEBE["doudou-plat-lapin"] = dict(option="Imprimé", vedette="Têtes d'ours", pastilles="Imprimé", gabarit=doudou_plat,
                                         slides=["05", "07"], fiches=FICHES_BEBE, statut="DRAFT", type="Doudou", format="plat")
# Toutes les slides de l'oie montrent le coloris crème : aucune ne va sur une autre page. Fiche standard (pas de gabarit
# perso, qui montrait un ours illustré) : elle porte le champ prénom des produits format:perso (23/10).
FAMILLES_BEBE["doudou-oie-prenom"] = dict(option="Coloris", vedette="Crème", pastilles="Coloris", gabarit=oie, slides=[],
                                         fiches=FICHES_BEBE, statut="DRAFT", type="Doudou", format="plat")
VALEURS_BEBE = {"couverture-doudou": list(COUVERTURE_ANIMAUX.values()), "plaid-bebe": list(PLAID_COULEURS.values()),
                "doudou-plat-lapin": list(DOUDOU_PLAT_MOTIFS), "doudou-oie-prenom": list(OIE_COLORIS)}


def poser(env, cles=None, transport=None):
    verifier_boutique(env, fp.BOUTIQUE, transport=transport)
    for cle in cles or FICHES_BEBE:
        fp.poser_fiche(env, cle, transport=transport, fiches=FICHES_BEBE)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"), sys.argv[1:] or None)
