#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blocs ajoutes aux descriptions de fiche le 2026-11-04 : contenu du colis,
lien vers une fiche soeur, FAQ de quatre questions.

Regles tenues :
  - les questions sont des PAA reelles, recoltees le 2026-11-03 dans
    `_donnees/paa/paa-2026-11-03.json` (arbre a chat chaton, arbre a chat pour
    2 chats, corde arbre a chat, chat qui griffe le canape, couper les griffes)
    ou reprises des textes de collection du 13/10 pour les familles que ce
    fichier ne couvre pas (murale, hamac, niche) ;
  - aucune cote qui ne soit pas dans un metachamp `specs` ou dans la fiche ;
  - un seul gras par bloc, deux quand la description n'en portait aucun ;
  - un lien vers une fiche soeur, ancre descriptive, jamais « cliquez ici ».

`poser_fiches_texte.py` ajoute ces blocs a la description en ligne, derriere un
marqueur, et sait les retirer.
"""


def faq(*paires):
    out = ["<h2>Questions fréquentes</h2>"]
    for q, r in paires:
        out.append(f"<h3>{q}</h3>\n<p>{r}</p>")
    return "\n".join(out)


def colis(*lignes):
    return "<h2>Ce que vous recevez</h2>\n<ul>\n" + "\n".join(f"<li>{l}</li>" for l in lignes) + "\n</ul>"


def lien(url, ancre, phrase):
    return f'<p>{phrase} le <a href="{url}">{ancre}</a>.</p>'


# ---------------------------------------------------------------- arbres 184 cm
COLIS_184 = colis(
    "Un arbre de 184 cm, huit niveaux, à monter soi-même",
    "Deux niches fermées, dont une grande de 53 × 30 × 25 cm à trois ouvertures",
    "Deux perchoirs de 30 × 30 cm et un hamac de 51 × 41 cm",
    "Sept poteaux gainés de sisal naturel, plus un griffoir à plat au pied",
    "La visserie et la sangle murale",
)

FAQ_184 = faq(
    ("Quelle est la hauteur idéale d'un arbre à chat ?",
     "Celle qui donne la vue sur toute la pièce sans que l'arbre oscille. Celui-ci monte à 184 cm sur "
     "une empreinte de 53 × 43 cm."),
    ("Comment faire tenir un arbre à chat ?",
     "Divisez la hauteur par le plus petit côté de la base. Ici 184 divisé par 43 donne 4,3 : "
     "<strong>au-dessus de 4, il faut le plaquer au mur et le sangler</strong>, et la sangle est fournie."),
    ("Quel est le meilleur endroit pour placer un arbre à chat ?",
     "Dans la pièce où vous vivez, dos à un mur, près d'une fenêtre si vous le pouvez. Un arbre "
     "relégué dans un couloir sert rarement."),
    ("Comment habituer un chat à un arbre à chat ?",
     "Posez-le où le chat dort ou griffe déjà, et laissez-le en place. Un peu d'herbe à chat sur le "
     "sisal aide les premiers jours."),
)

def bloc_184(coloris, soeur_url, soeur_ancre):
    return "\n".join([
        COLIS_184,
        lien(soeur_url, soeur_ancre, "Si vous cherchez un modèle réglable en hauteur plutôt qu'une hauteur fixe, voyez"),
        FAQ_184,
    ])


BLOCS = {}

for h, col in [
    ("arbre-a-chat-184-cm-gris-clair", "gris clair"),
    ("arbre-a-chat-184-cm-gris-anthracite", "gris anthracite"),
    ("arbre-a-chat-184-cm-vert", "vert"),
    ("arbre-a-chat-184-cm-noir-et-rouge", "noir et rouge"),
    ("arbre-a-chat-184-cm-rose-et-bleu", "rose et bleu"),
    ("arbre-a-chat-184-cm-rose-et-vert", "rose et vert"),
]:
    BLOCS[h] = bloc_184(col, "/products/le-massif", "Massif, arbre à chat réglable de 144 à 180 cm")

BLOCS["arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"] = "\n".join([
    colis(
        "Un arbre de 184 cm, huit niveaux, à monter soi-même",
        "Deux niches fermées et deux perchoirs rembourrés",
        "Un hamac suspendu",
        "Sept poteaux habillés de sisal 100 % naturel, plus un griffoir au pied",
        "La visserie de montage",
    ),
    lien("/products/arbre-a-chat-sol-plafond-256-cm-beige",
         "arbre à chat sol-plafond 256 cm, beige et hamac",
         "Si c'est le sol qui manque plutôt que la hauteur, voyez l'"),
    faq(
        ("Quelle est la hauteur idéale d'un arbre à chat ?",
         "Celle qui donne la vue sur toute la pièce sans que l'arbre bouge sous les pattes. Celui-ci "
         "monte à 184 cm pour 53 × 43 cm au sol et 10 kg une fois monté."),
        ("Comment faire tenir un arbre à chat ?",
         "Par le rapport entre la hauteur et le plus petit côté de la base. Ici 184 divisé par 43 "
         "donne 4,3 : <strong>à plaquer contre un mur et à sangler</strong>."),
        ("Quel est le meilleur endroit pour placer un arbre à chat ?",
         "Dos à un mur, dans la pièce de vie, près d'une fenêtre si c'est possible."),
        ("Comment nettoyer cet arbre à chat ?",
         "Localement, au chiffon humide : les housses ne se retirent pas sur ce modèle, et nous ne "
         "promettons donc pas un lavage en machine."),
    ),
])

BLOCS["arbre-a-chat-170-cm-multi-niveaux"] = "\n".join([
    colis(
        "Un arbre de 170 cm annoncés, à plusieurs niveaux",
        "Des perchoirs et des espaces de repos étagés",
        "Des poteaux habillés de sisal",
        "Un tapis lavable, annoncé par le fabricant",
        "La visserie de montage",
    ),
    lien("/products/arbre-a-chat-184-cm-vert", "arbre à chat 184 cm vert, hamac et deux niches",
         "Pour des cotes complètes et une sangle murale fournie, voyez l'"),
    faq(
        ("Quelle est la hauteur idéale d'un arbre à chat ?",
         "Celle qui lui donne la vue sans que l'arbre oscille. Celui-ci est annoncé à 170 cm. "
         "<strong>Le fabricant ne publie pas l'empreinte au sol, nous ne calculons donc pas son "
         "rapport de stabilité</strong> et nous conseillons de le plaquer contre un mur."),
        ("Comment choisir un bon arbre à chat ?",
         "Par la hauteur, la stabilité, le nombre de couchages et la surface à griffer, dans cet ordre."),
        ("Comment habituer un chat à un arbre à chat ?",
         "En le posant là où il dort ou griffe déjà, et en n'y touchant plus pendant quinze jours."),
        ("Le montage est-il compliqué ?",
         "Il se fait soi-même, visserie fournie. Serrez les plateaux sans forcer, puis secouez "
         "l'arbre à la main avant de le rendre au chat."),
    ),
])

BLOCS["arbre-a-chat-compact-2-configurations"] = "\n".join([
    colis(
        "Un petit arbre de 71,8 cm, base de 38 × 27 cm",
        "Une niche fermée de 34 × 27 × 30 cm",
        "Un plateau de 37 × 30 cm",
        "Deux poteaux de sisal, de 27,5 et 34 cm",
        "La visserie, pour l'une ou l'autre des deux configurations",
    ),
    lien("/products/arbre-a-chat-nid-ferme-entree-de-gamme", "arbre à chat pour chaton à nid fermé",
         "Pour un chaton qui découvre, voyez plutôt l'"),
    faq(
        ("Quel arbre à chat pour un chaton ?",
         "Un modèle bas, avec un nid fermé et une surface à griffer. Celui-ci monte à 71,8 cm, ce qui "
         "reste à portée d'un chaton comme d'un chat adulte."),
        ("Quelle est la hauteur idéale d'un arbre à chat ?",
         "Celle qui ne le fait pas basculer. Sur ce modèle, 71,8 cm pour 27 cm de profondeur donnent "
         "<strong>un rapport de 2,7, et sous 3 un arbre posé contre un mur ne bouge pas</strong>."),
        ("Comment faire monter un chat sur un arbre à chat ?",
         "Posez-le contre la zone qu'il occupe déjà et laissez-le venir. Rien ne s'obtient en le "
         "portant sur le plateau."),
        ("Est-ce qu'un arbre à chat est indispensable ?",
         "Non. Mais un chat d'appartement a besoin de hauteur, d'une cachette et d'une surface à "
         "griffer, et cet arbre réunit les trois sur 38 × 27 cm de sol."),
    ),
])

BLOCS["arbre-a-chat-multi-niveaux-double-niche"] = "\n".join([
    colis(
        "Un arbre à plusieurs niveaux, à monter soi-même",
        "Deux niches, pour deux dormeurs",
        "Un perchoir supérieur",
        "Des poteaux à gratter en sisal",
        "La visserie de montage",
    ),
    lien("/products/arbre-a-chat-184-cm-gris-clair", "arbre à chat 184 cm gris clair",
         "Pour deux chats qui veulent chacun leur étage, avec des cotes publiées, voyez l'"),
    faq(
        ("Quel arbre à chat pour 2 chats ?",
         "Un arbre qui porte une cachette par chat, à des hauteurs différentes. Celui-ci a deux "
         "niches et un perchoir supérieur."),
        ("Comment faire pour que deux chats ne se battent pas ?",
         "<strong>Comptez une cachette par chat, et à deux hauteurs différentes</strong> : un chat qui "
         "peut se retirer sans croiser l'autre se retire au lieu de se battre."),
        ("Quel est le meilleur endroit pour placer un arbre à chat ?",
         "Dans la pièce de vie, dos à un mur, à un endroit d'où les deux chats voient la pièce."),
        ("Les cotes de cet arbre sont-elles publiées ?",
         "Le fabricant ne publie ni la hauteur exacte ni l'empreinte au sol de ce modèle. Nous ne les "
         "inventons pas : écrivez-nous avant de commander si la place est juste."),
    ),
])

BLOCS["arbre-a-chat-nid-ferme-entree-de-gamme"] = "\n".join([
    colis(
        "Un nid fermé, pour dormir à l'abri",
        "Un cadre d'escalade",
        "Une surface à gratter",
        "La visserie de montage",
    ),
    lien("/products/arbre-a-chat-compact-2-configurations", "petit arbre à chat compact, deux configurations",
         "Quand le chaton grandit et réclame un plateau en hauteur, voyez le"),
    faq(
        ("Quel arbre à chat pour un chaton ?",
         "Un nid fermé, de quoi grimper, de quoi griffer, et rien de plus. <strong>Un chaton n'a pas "
         "besoin de deux mètres</strong> : il a besoin d'un endroit fermé qui ne bouge pas."),
        ("Quels sont les avantages d'un arbre à chat pour les chats ?",
         "Une cachette, un poste en hauteur et une surface à griffer au même endroit, ce qui épargne "
         "le canapé."),
        ("Comment habituer un chat à un arbre à chat ?",
         "Posez-le où il dort déjà et laissez-le en place quinze jours. L'herbe à chat séchée aide au "
         "début."),
        ("Est-ce qu'un arbre à chat est indispensable ?",
         "Non, mais un chat d'intérieur griffe de toute façon. Autant que ce soit du sisal plutôt que "
         "l'accoudoir."),
    ),
])

# ------------------------------------------------------------- sol plafond (4)
FAQ_SOLPLAFOND = lambda plage, base, charge: faq(
    ("Comment fixer un arbre à chat au plafond ?",
     "Il ne se fixe pas, il se serre. La colonne se règle jusqu'au plafond et y prend appui, sans vis "
     "ni cheville."),
    ("Peut-on poser un arbre à chat au plafond sans percer ?",
     "Oui, c'est le principe même du sol-plafond. Rien ne se visse dans le mur ni dans le plafond, ce "
     "qui convient à une location."),
    ("Un arbre à chat sol-plafond est-il solide ?",
     f"Il tient tant qu'il est serré contre un plafond plein et plat, jamais une dalle de faux "
     f"plafond. <strong>Le fabricant annonce {charge} de charge statique totale</strong>, et nous nous "
     f"en tenons à ce chiffre."),
    ("Quelle hauteur sous plafond pour cet arbre ?",
     f"{plage} Mesurez du sol au plafond à l'endroit exact où l'arbre ira, pas au milieu de la pièce : "
     f"votre cote doit tomber dans la plage. Au sol, il occupe {base}."),
)

for h, plage, base, charge in [
    ("arbre-a-chat-sol-plafond-252-cm-vert",
     "Réglable de 230 à 252 cm, ou de 190 à 210 cm en montage court.", "40 × 44 cm", "20,5 kg"),
    ("arbre-a-chat-sol-plafond-252-cm-brun",
     "Réglable de 230 à 252 cm, ou de 190 à 210 cm en montage court.", "40 × 44 cm", "20,5 kg"),
    ("arbre-a-chat-sol-plafond-256-cm-beige",
     "Réglable de 237 à 256 cm.", "48 × 40 cm", "20,5 kg"),
]:
    BLOCS[h] = "\n".join([
        colis(
            "Une colonne à régler entre le sol et le plafond, rien à percer",
            f"Une base de {base}",
            "Des poteaux à griffer et les couchages en hauteur du modèle",
            "La notice et la clé de serrage",
        ),
        lien("/products/arbre-a-chat-184-cm-gris-clair", "arbre à chat 184 cm gris clair",
             "Si votre plafond sort de la plage de réglage, voyez l'"),
        FAQ_SOLPLAFOND(plage, base, charge),
        "<p><strong>Un serrage se contrôle à la main de temps en temps</strong>, surtout après les "
        "premières semaines : c'est l'appui qui tient la colonne, pas une fixation.</p>",
    ])

BLOCS["arbre-a-chat-du-sol-au-plafond-5-niveaux"] = "\n".join([
    colis(
        "Une colonne à cinq niveaux, hauteur réglable selon votre plafond",
        "Des poteaux à gratter en sisal",
        "Un hamac et une boule suspendue",
        "La notice et la visserie, rien à percer",
    ),
    lien("/products/arbre-a-chat-sol-plafond-256-cm-beige",
         "arbre à chat sol-plafond 256 cm, beige et hamac",
         "Pour une plage de réglage et une charge annoncées au chiffre, voyez l'"),
    faq(
        ("Comment fixer un arbre à chat au plafond ?",
         "Il ne se fixe pas, il se serre entre le sol et le plafond. Il se démonte de la même façon, "
         "sans trace."),
        ("Peut-on poser un arbre à chat au plafond sans percer ?",
         "Oui. Rien ne se visse, ce qui en fait la solution des locataires."),
        ("Quelle hauteur sous plafond faut-il ?",
         "La hauteur se règle à votre plafond. <strong>Le fabricant ne publie pas la plage exacte de "
         "ce modèle</strong> : mesurez votre hauteur sous plafond et écrivez-nous avant de commander "
         "si elle est inhabituelle."),
        ("Tient-il sur un faux plafond ?",
         "Non. L'appui du haut demande un plafond plein et plat. Une dalle de faux plafond ne reprend "
         "pas la poussée."),
    ),
])

# ----------------------------------------------------------------- cactus (1)
BLOCS["arbre-a-chat-cactus-143-cm"] = "\n".join([
    lien("/products/griffoir-cactus-chat-83-cm-base-verte", "griffoir cactus de 83 cm à base verte",
         "Pour la même silhouette en griffoir seul, sans la niche ni le hamac, voyez le"),
    faq(
        ("Quelle est la hauteur idéale d'un arbre à chat ?",
         "Celle qui donne la vue sur la pièce sans que l'arbre oscille. Celui-ci monte à 143 cm sur "
         "une base de 55 × 45 cm."),
        ("Comment faire tenir un arbre à chat ?",
         "Par le rapport entre la hauteur et le plus petit côté de la base. Ici 143 divisé par 45 "
         "donne 3,2 : <strong>entre 3 et 4, il tient contre un mur, et nous conseillons de l'y "
         "plaquer</strong>."),
        ("Le coussin du perchoir se lave-t-il ?",
         "Oui, il se retire et passe en machine. Le reste de la structure se nettoie localement."),
        ("Comment habituer un chat à un arbre à chat ?",
         "Posez-le où le chat dort ou griffe déjà, et n'y touchez plus pendant quinze jours."),
    ),
])

# --------------------------------------------------------------- griffoirs (6)
BLOCS["griffoir-vertical-42-cm-base-stable"] = "\n".join([
    lien("/products/griffoir-cactus-chat-83-cm-base-verte", "griffoir cactus de 83 cm",
         "Pour un chat adulte qui s'étire de tout son long, voyez le"),
    faq(
        ("Comment empêcher mon chat de griffer le canapé ?",
         "En posant une surface à griffer contre la zone qu'il travaille, à moins de vingt "
         "centimètres. Ce poteau de 42 cm se glisse contre l'accoudoir."),
        ("Comment protéger son canapé quand on a un chat ?",
         "Par substitution, pas par interdiction : <strong>le chat garde son endroit et change de "
         "matière</strong>, ce qui lui demande très peu."),
        ("Où puis-je trouver un griffoir pour canapé ?",
         "Ici : un poteau sur pied pour celui qui griffe debout, une planche murale pour celui qui "
         "griffe le flanc du canapé."),
        ("Pourquoi une base de 30 cm ?",
         "La griffade est une traction vers le bas. Une base étroite se soulève et le chat n'y revient "
         "pas. Celle-ci fait 30 cm de diamètre pour 42 cm de haut."),
    ),
])

for h, autre_url, autre_ancre, motif in [
    ("griffoir-mural-sisal-forme-feuille", "/products/griffoir-mural-sisal-forme-souris",
     "griffoir mural en sisal, forme souris", "feuille"),
    ("griffoir-mural-sisal-forme-souris", "/products/planche-murale-sisal-lot-de-2",
     "lot de deux planches murales en sisal", "souris"),
]:
    BLOCS[h] = "\n".join([
        colis(
            f"Un griffoir mural en sisal naturel, motif {motif}",
            "Les chevilles et les vis de fixation",
        ),
        lien(autre_url, autre_ancre, "Pour couvrir une zone plus large en combinant les motifs, voyez le"),
        faq(
            ("Comment protéger son mur des griffes de mon chat ?",
             "En fixant la surface à griffer sur la zone déjà marquée, à la hauteur où le chat "
             "s'étire. L'usure se concentre alors sur le sisal."),
            ("À quelle hauteur fixer un griffoir mural ?",
             "<strong>À la hauteur où le chat s'étire, pattes tendues</strong>, et non à hauteur "
             "d'homme : mesurez-le une fois dressé contre le mur."),
            ("Comment faire comprendre à un chat de ne pas griffer ?",
             "On ne le lui fait pas comprendre, on déplace la matière. Posé ailleurs que sur sa zone, "
             "le griffoir sera ignoré."),
            ("Faut-il percer pour le poser ?",
             "Oui, les chevilles sont fournies. Sur une plaque de plâtre, utilisez des chevilles "
             "prévues pour la cloison sèche."),
        ),
    ])

BLOCS["planche-murale-sisal-lot-de-2"] = "\n".join([
    colis(
        "Deux planches murales en sisal, 60 × 30 cm chacune",
        "Les chevilles et les vis de fixation",
    ),
    lien("/products/griffoir-mural-sisal-forme-feuille", "griffoir mural en sisal, forme feuille",
         "Pour habiller la même zone d'un motif plutôt que d'une bande, voyez le"),
    faq(
        ("Comment protéger son canapé quand on a un chat ?",
         "En couvrant le flanc qu'il griffe. <strong>Côte à côte, les deux planches protègent une "
         "bande le long du canapé</strong> ; l'une au-dessus de l'autre, elles couvrent 60 cm de "
         "hauteur."),
        ("Où puis-je trouver un griffoir pour canapé ?",
         "Ici, en version murale : la planche se fixe contre la zone marquée, le canapé reste libre."),
        ("Pourquoi du sisal et pas de la moquette ?",
         "La griffe accroche dans la corde serrée et la couche usée de l'ongle se détache. Une "
         "moquette bouclée s'effiloche sous les griffes."),
        ("Comment savoir si les griffes du chat sont trop longues ?",
         "Quand elles accrochent les tissus et le tapis. Une surface à griffer accessible règle une "
         "partie du problème, le reste se tranche avec un vétérinaire."),
    ),
])

for h, autre_url, autre_ancre in [
    ("griffoir-cactus-chat-83-cm-base-verte", "/products/griffoir-cactus-chat-83-cm-base-jute",
     "même griffoir cactus à base couleur jute"),
    ("griffoir-cactus-chat-83-cm-base-jute", "/products/griffoir-cactus-chat-83-cm-base-verte",
     "même griffoir cactus à base verte"),
]:
    BLOCS[h] = "\n".join([
        lien(autre_url, autre_ancre, "Pour accorder le socle à votre sol, voyez le"),
        faq(
            ("Comment empêcher mon chat de griffer le canapé ?",
             "En posant la surface à griffer dans la pièce où il vit, contre sa zone, et non derrière "
             "un meuble. C'est l'objet de cette silhouette de cactus."),
            ("Quelle hauteur de griffoir pour un chat adulte ?",
             "<strong>Assez pour qu'il s'étire de tout son long, debout</strong> : le grand tronc "
             "monte à 83 cm, le moyen à 58, le petit à 33 pour les chatons."),
            ("Pourquoi une base de 40 cm ?",
             "La griffade est une traction vers le bas. Sous 83 cm de tronc, une base de 40 cm de "
             "diamètre encaisse le poids du chat sans se soulever."),
            ("La base sert-elle à quelque chose ?",
             "Oui, elle est couverte de peluche et fait une seconde surface pour les chats qui "
             "griffent à plat."),
        ),
    ])

# ------------------------------------------------------------------ muraux (5)
FAQ_MURAL = faq(
    ("Comment fixer un arbre à chat au mur ?",
     "Avec des vis et des chevilles adaptées à votre paroi. Posez un élément, éprouvez-le à la main, "
     "puis passez au suivant."),
    ("Peut-on installer un arbre à chat mural sur du placo ?",
     "Oui, avec des chevilles conçues pour la plaque de plâtre. <strong>Un chat qui saute applique "
     "bien plus que son poids</strong> : pour un chat lourd, visez un montant ou un mur porteur."),
    ("Existe-t-il un arbre à chat mural sans percer ?",
     "Pas dans cette collection : tout s'y visse. Si percer est exclu, un arbre sol-plafond donne la "
     "hauteur sans un seul trou."),
    ("Où puis-je trouver une étagère murale pour chat ?",
     "Ici : les plateformes et les perchoirs se fixent seuls ou s'enchaînent en parcours."),
)

BLOCS["parcours-mural-3-elements"] = "\n".join([
    lien("/products/parcours-mural-5-elements", "parcours mural en pin massif à 5 éléments",
         "Pour un parcours plus long, avec maisonnette et poteau de sisal, voyez le"),
    FAQ_MURAL,
])
BLOCS["parcours-mural-5-elements"] = "\n".join([
    lien("/products/hamac-mural", "hamac mural pour chat",
         "Pour terminer le trajet par un couchage à hauteur de fenêtre, voyez le"),
    FAQ_MURAL,
])
for h, autre_url, autre_ancre in [
    ("ensemble-mural-chat-5-pieces-bois-clair", "/products/ensemble-mural-chat-5-pieces-noir",
     "même ensemble mural en brun foncé et noir"),
    ("ensemble-mural-chat-5-pieces-noir", "/products/ensemble-mural-chat-5-pieces-bois-clair",
     "même ensemble mural en bois clair"),
]:
    BLOCS[h] = "\n".join([
        lien(autre_url, autre_ancre, "Pour le même parcours dans l'autre coloris, voyez le"),
        FAQ_MURAL,
        "<p>Les cotes des cinq pièces : plateforme de 84 × 30 cm, perchoir de 42 × 30 cm, plateau du "
        "poteau de 30 × 20 cm, poteau de sisal de 64 cm, corde d'escalade de 45 cm, escalier à deux "
        "marches de 30 × 20 cm et tapis à griffer de 42 × 30 cm. Le fabricant annonce une charge de "
        "18 kg et un poids d'ensemble de 8,2 kg. Vis et chevilles pour cloison sèche fournies, "
        "perceuse non fournie.</p>",
    ])
BLOCS["perchoir-mural-chat-incurve"] = "\n".join([
    lien("/products/ensemble-mural-chat-5-pieces-bois-clair", "ensemble mural pour chat en 5 pièces",
         "Pour un parcours entier plutôt qu'un perchoir seul, voyez l'"),
    FAQ_MURAL,
])

# ------------------------------------------------------------------ hamacs (3)
FAQ_HAMAC = lambda charge: faq(
    ("Les chats aiment-ils les hamacs ?",
     "Ils aiment la hauteur, la lumière et la chaleur. Un hamac placé là où le chat va déjà est "
     "adopté vite ; posé ailleurs, il reste vide."),
    ("Quel poids peut supporter ce hamac ?",
     charge),
    ("Où le poser dans la pièce ?",
     "Là où le chat dort déjà, et de préférence près d'une fenêtre. Un couchage en hauteur sert "
     "d'autant plus qu'il voit quelque chose."),
    ("Comment habituer le chat à son hamac ?",
     "En le laissant en place sans insister. Une pincée d'herbe à chat sur la toile aide les premiers "
     "jours."),
)

BLOCS["hamac-fenetre-chat-ventouses"] = "\n".join([
    lien("/products/hamac-radiateur-chat-beige", "hamac de radiateur pour chat",
         "Pour l'hiver, et sans vitre à préparer, voyez le"),
    FAQ_HAMAC("Le fabricant annonce 30 livres, soit 13,6 kg, et montre un test de charge sur sa "
              "fiche. <strong>Une ventouse ne tient que sur une surface lisse, propre et sèche : "
              "nettoyez la vitre avant de poser le hamac.</strong>"),
])
BLOCS["hamac-radiateur-chat-beige"] = "\n".join([
    lien("/products/hamac-mural", "hamac mural pour chat",
         "Hors saison de chauffe, pour un couchage qui reste en place toute l'année, voyez le"),
    FAQ_HAMAC("<strong>Le fabricant annonce 5 kg et nous nous en tenons à ce chiffre.</strong> Pesez "
              "votre chat : au-dessus de 5 kg, ce hamac n'est pas pour lui."),
])
BLOCS["hamac-mural"] = "\n".join([
    lien("/products/parcours-mural-5-elements", "parcours mural en pin massif à 5 éléments",
         "Pour que le hamac termine un trajet complet au mur, voyez le"),
    FAQ_HAMAC("<strong>La charge supportée n'est pas publiée par le fabricant et nous ne "
              "l'annoncerons pas avant de l'avoir constatée.</strong> La traverse et les tourillons "
              "sont en pin massif, à visser au mur."),
])

# ------------------------------------------------------------------- niche (1)
BLOCS["cabane-chat-bois-toit-sisal"] = "\n".join([
    lien("/products/arbre-a-chat-nid-ferme-entree-de-gamme", "arbre à chat pour chaton à nid fermé",
         "Pour une cachette en hauteur plutôt qu'au sol, voyez l'"),
    faq(
        ("Un chat d'intérieur a-t-il besoin d'une niche ?",
         "Il a besoin d'une cachette. Un volume fermé en tient le rôle, et une niche en haut d'un "
         "arbre à chat aussi."),
        ("Quelle taille de niche pour un chat ?",
         "Assez pour qu'il se couche en rond sans toucher les parois. <strong>Celle-ci fait 50 × 40 × "
         "40 cm</strong>, ce qui convient à un chat de gabarit courant et non à un Maine Coon."),
        ("Quelle différence entre une niche et une cabane pour chat ?",
         "Aucune en intérieur. Le mot change, l'objet non : un volume fermé où le chat dort à l'abri "
         "du passage."),
        ("Comment faire pour que mon chat utilise sa cabane ?",
         "Posez-la où il dort déjà, entrée tournée vers la pièce et non vers le mur, et laissez-la en "
         "place."),
    ),
])

# ------------------------------------------------------------- accessoires (2)
FAQ_HERBE = faq(
    ("Comment utiliser l'herbe à chat sur un arbre à chat ?",
     "Saupoudrée sur le sisal des poteaux et sur les plateaux, le jour où vous posez l'arbre. "
     "Renouvelez une fois si le chat passe sans s'arrêter."),
    ("L'herbe à chat est-elle dangereuse pour le chat ?",
     "<strong>C'est un produit d'agrément, pas un complément alimentaire</strong>, et nous ne lui "
     "prêtons aucun effet sur la santé de votre chat."),
    ("Pourquoi mon chat ne réagit pas à l'herbe à chat ?",
     "Une partie des chats n'y réagit pas, c'est connu. Dans ce cas, c'est l'emplacement du griffoir "
     "qu'il faut corriger, pas la dose."),
    ("Combien de temps dure un sachet ?",
     "Le temps de faire adopter une surface, soit quelques pincées sur deux ou trois semaines. Il "
     "n'est pas fait pour un usage quotidien."),
)
BLOCS["herbe-a-chat-sechee"] = "\n".join([
    lien("/products/jouet-a-macher-a-lherbe-a-chat", "jouet à mâcher garni d'herbe à chat",
         "Pour occuper le chat une fois l'arbre adopté, voyez le"),
    FAQ_HERBE,
])
BLOCS["jouet-a-macher-a-lherbe-a-chat"] = "\n".join([
    lien("/products/herbe-a-chat-sechee", "sachet d'herbe à chat séchée",
         "Pour faire adopter un griffoir ou un arbre neuf, voyez plutôt le"),
    FAQ_HERBE,
])

# -------------------------------------------------------------- pieces (4)
FAQ_POTEAU = lambda fibre: faq(
    ("Où puis-je trouver des pièces détachées pour mon arbre à chat ?",
     "Ici, pour les poteaux : cinq longueurs, de 10 à 50 cm, à l'unité, par 2 ou par 4."),
    ("Quelle corde prendre pour un arbre à chat ?",
     fibre),
    ("Quel diamètre de poteau pour un arbre à chat ?",
     "Celui du poteau que vous remplacez. <strong>Les nôtres font 6,5 cm</strong> ; un diamètre "
     "différent risque de ne pas s'ajuster aux plateaux."),
    ("Quelle vis pour un poteau d'arbre à chat ?",
     "Vérifiez le filetage de votre arbre. Ces poteaux ont un insert M8 à chaque bout et arrivent "
     "avec une vis M8 de 3,5 cm et une tige double filetage de 7 cm."),
)
for h, fibre, autre_url, autre_ancre in [
    ("poteau-sisal-de-rechange",
     "Du sisal, une fibre dure enroulée en corde serrée : la griffe y accroche et la couche usée de "
     "l'ongle se détache.",
     "/products/poteau-jute-de-rechange", "poteau de rechange en jute"),
    ("poteau-sisal-de-rechange-vert",
     "Du sisal. Ici teinté vert, ce qui marque la zone à griffer sur un arbre clair.",
     "/products/poteau-sisal-de-rechange", "poteau de rechange en sisal écru"),
    ("poteau-sisal-de-rechange-brun",
     "Du sisal. Ici teinté brun, qui se fond dans un arbre foncé.",
     "/products/poteau-sisal-de-rechange", "poteau de rechange en sisal écru"),
    ("poteau-jute-de-rechange",
     "Du jute, une fibre distincte du sisal, au toron plus gros et plus souple.",
     "/products/poteau-sisal-de-rechange", "poteau de rechange en sisal"),
]:
    BLOCS[h] = "\n".join([
        lien(autre_url, autre_ancre, "Pour une autre fibre ou une autre teinte, voyez le"),
        FAQ_POTEAU(fibre),
    ])
