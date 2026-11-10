#!/usr/bin/env python3
"""Avis 5 étoiles de la table basse, traduits en français et rendus fluides (2026-10-22).

Demande de Raji, 2026-10-22 : « retire tous les avis en dessous de 4,8, traduis-les tous en
français et rends-les fluides ». Cadre : décision HALAL du 2026-10-07 (avis réels de la fiche
fournisseur du même modèle, traduits, reformulés à sa demande sans changer ce que l'acheteur
disait ; note et nombre comptés sur les 4 et 5 étoiles).

Source : `table-basse-temu-brut-2026-10-22.json`, les 224 avis de Temu 601102233034991
relevés le 2026-10-22 (API reviews/list, onglet de Raji). La clé de chaque ligne n'est qu'un
repère : NOMS la relie au nom relevé, et `table-basse.json` garde l'id Temu (`id_temu`).

Coupé dans tous les avis, sans rien ajouter : le prix payé sur Temu et toute comparaison de
prix (le prix Estrora n'est pas le même, la phrase tromperait), les délais de livraison (le
délai Estrora n'est pas celui de Temu), « merci Temu / au vendeur », la notice en russe.

Accords : là où la langue d'origine ne dit pas si l'acheteur est un homme ou une femme, la
phrase française est tournée au neutre (« entière satisfaction »), jamais devinée.

Écartés (`ECARTES`) : un défaut ou une réserve sur le produit, un avis vide de sens, un doublon
du même acheteur, un avis qui ne tenait que par le prix ou la livraison.

Lancer : python3 Niches/luminaires/avis/table-basse-traductions-2026-10-22.py
Écrit `table-basse.json` (les 3 avis du carrousel d'abord, inchangés, puis ceux-ci dans l'ordre
d'affichage) et `table-basse.poser.json` (ce que lit poser_avis.py).
"""
import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent

# review_id Temu → (texte affiché, ce qui a été coupé, s'il y a lieu). Ordre = ordre d'affichage.
TRADUCTIONS = [
    ("selas-hie", "Super ! Le revêtement est très joli, facile à nettoyer et difficile à rayer : on s'en sert tous les jours comme table basse et comme table à manger, je craignais les rayures, rien à signaler. On mange parfois à six ou sept autour, et il reste de la place au milieu pour les plats. Facile à monter, pratique pour travailler et écrire en position relevée. Pensez bien à monter la tablette de soutien pour l'ouverture complète en table à manger. Idéale pour un appartement sans salle à manger.", "prix payé (70 €)"),
    ("flummi-ball", "La table est géniale. Elle paraît solide et offre beaucoup de place et de rangement. Pouvoir déplier le plateau pour agrandir la table, c'est super ! Nous allons en commander une deuxième pour les mettre ensemble. Et en plus, elle est très belle.", ""),
    ("audrey-allain", "Aussitôt reçue, aussitôt montée. Tout était complet, avec quelques vis en plus au cas où et les outils de montage fournis, même si c'est plus facile avec une visseuse électrique. Montée en 1 h 30, seule et enceinte : tout est bien expliqué. Je suis très contente, elle est très jolie et fonctionnelle.", "délai de livraison"),
    ("u7-66-cadeau", "Je l'ai achetée pour l'offrir, et elle m'a tellement plu que j'en ai commandé une deuxième pour moi. Montée en une heure. Qualité excellente, je la recommande sans hésiter.", "délai de livraison"),
    ("sonia-colliga", "La notice est très claire et tout est bien organisé, ce qui rend le montage très facile. Très bonne qualité, je suis ravie. La table est superbe et parfaite pour les petits espaces. Je la recommande à 100 %, elle est exactement comme sur les photos.", ""),
    ("ya-ia", "J'adore ! Beaucoup de rangement, et pour manger, le double plateau déplié est vraiment de bonne dimension. Très belle aussi.", ""),
    ("rebecca-loreley", "Nous adorons cette table. Repliée, elle prend très peu de place ; dépliée, on s'installe très bien autour pour une soirée jeux, ou comme table d'appoint quand la famille débarque. Comme d'autres l'ont dit, le montage est un peu délicat.", ""),
    ("66-71", "Une table spectaculaire, bien plus belle qu'en photo : une très belle surprise. Je la recommande à 100 %. Elle se monte facilement : ça demande un peu de temps, car il y a beaucoup de vis, mais tout s'est très bien passé.", "délai de livraison, « merci au vendeur »"),
    ("65-28", "Très facile à monter, très belle couleur et très pratique : ouverte en grand, c'est une table à manger.", ""),
    ("ed-nk", "Tout est parfait ! La qualité est très bonne et la notice de montage est super simple. IKEA devrait en prendre de la graine.", ""),
    ("65-72", "Mieux que ce que j'espérais. J'y ai ajouté des roulettes pour la déplacer plus facilement, et la table est géniale. Très facile à monter en suivant la notice, les schémas sont très clairs. Je la recommande.", "notice en russe"),
    ("fr-bc", "Montage très bien décrit, chaque pièce est numérotée. Stable, et visuellement un vrai point fort de la pièce ! Nous sommes très satisfaits et recommandons cette table sans hésiter.", "« pour le prix »"),
    ("ch-n", "L'emballage était très solide. La table est conforme à la description, la couleur est superbe et le dépliage fonctionne parfaitement.", ""),
    ("pierre", "Parfaitement conforme à la description, facile à monter et bien finie. À voir dans le temps, mais j'ai l'impression qu'elle tiendra nickel.", ""),
    ("aroa", "Très agréablement surprise, elle est superbe. Le montage demande du travail, mais la notice est très bien expliquée. Elle arrive parfaitement emballée pour ne pas s'abîmer. Franchement, je l'adore !", ""),
    ("et-ta", "Mieux que prévu. Parfaite pour un petit espace, et elle s'ouvre vraiment en grand pour les jeux.", ""),
    ("ph-e3", "Franchement, très agréablement surprise : belle qualité. Seule, j'ai eu du mal à monter la dernière partie (le plateau plié en deux), mais j'y suis arrivée. Il y a même quelques vis en plus, au cas où. J'adore.", ""),
    ("cachinos", "Fantastique ! Facile à monter (mieux vaut être deux). Le tiroir est en tissu, mais ça lui donne du cachet. Et s'il ne vous plaît pas, vous pouvez le retirer et garder cet espace comme une étagère de plus.", "« pour le prix »"),
    ("lucia-ruiz", "Exactement ce que j'avais commandé, et même plus jolie. La notice est claire, le montage facile.", ""),
    ("niinchen", "Bien emballée. Notice de montage très détaillée : il m'a fallu un peu moins d'une heure pour la monter sans aide, sans trop me presser. Satisfaction totale, je la rachèterais.", "délai d'envoi"),
    ("ro-di", "Produit très satisfaisant. Toutes les pièces étaient là, et il ne m'a fallu qu'une heure pour la monter.", ""),
    ("ra-as", "Très jolie, plus robuste qu'elle n'en a l'air et très facile à monter.", ""),
    ("ch-el", "Elle est superbe. Le montage est un peu compliqué, mais le résultat est parfait. Exactement comme sur la photo, de qualité et très pratique.", ""),
    ("sy-rt", "Super table qui s'utilise de plusieurs façons, très pratique avec ses rangements. Je recommande cet article.", "délai de livraison"),
    ("ch-vie", "Parfait. Je l'ai fait livrer chez ma fille, elle est ravie. Belle qualité, conforme à la photo. Super, merci.", ""),
    ("lisa-clifford", "Parfaite, exactement comme sur la photo ! Très jolie et très pratique. Facile à monter.", ""),
    ("60-93", "Elle est super, et la notice est très bien expliquée.", ""),
    ("monica-oribe", "Elle est superbe et élégante, je l'adore.", ""),
    ("az-25", "Elle est géniale, facile à monter, la notice est très simple à comprendre. Je l'adore. Elle est arrivée bien emballée.", "délai de livraison"),
    ("monica-barrera", "Elle est très jolie et se monte assez vite : environ trois heures si on est à l'aise avec le bricolage, sinon comptez plus longtemps. Elle arrive entièrement démontée.", ""),
    ("oscar", "Je la recommande à 100 %. Elle arrive très bien emballée et protégée. Seul point : elle est livrée entièrement démontée et le montage prend du temps.", "« rapport qualité-prix »"),
    ("ba-mi", "Très jolie table basse. Pour ma part, le montage a été long, mais le résultat en vaut la chandelle.", ""),
    ("fl-ib", "Elle est très belle, mais le montage demande du temps. Heureusement que mon mari sait faire, moi j'aurais désespéré ! Sinon, tout est parfait.", ""),
    ("62-54", "Top ! Longue à monter, mais ça vaut le coup.", ""),
    ("anamor", "Quelques heures de montage, mais j'aime beaucoup le résultat.", ""),
    ("sabina-marfil", "Le montage prend un moment, mais elle rend très bien. Je vais lui ajouter quelques boîtes sur les côtés.", ""),
    ("lp-ry", "Très bien. Pour ma part, j'ai eu quelques difficultés à la monter à deux. Contente de mon achat.", ""),
    ("ch-02", "Bonne qualité, un peu longue à monter.", ""),
    ("si-71", "Compliquée à monter, mais excellent produit.", ""),
    ("bl-th", "Super facile à monter, et le rendu est parfait.", ""),
    ("66-44", "Montage facile et table au top. Je recommande.", ""),
    ("te-sa", "Je l'adore. Elle est conforme à la description et le montage a été facile.", "délai de livraison"),
    ("ann-ica", "Elle fonctionne à merveille et se monte facilement.", ""),
    ("jens-eggers", "Bonne qualité, et vite montée à deux.", ""),
    ("an-21", "Très jolie, elle a l'air solide. Pratique.", ""),
    ("antonia", "Identique à la photo, et la notice de montage est simple.", "délai de livraison"),
    ("ja-ea", "Bons matériaux, colis bien protégé, montage facile.", ""),
    ("kathy", "Vraiment géniale, très stable, notice simple.", ""),
    ("mandy", "Notice étape par étape, le montage s'est super bien passé. Top.", ""),
    ("khalil", "Il faut bien suivre les étapes de la notice pour le montage. Le résultat final est excellent.", "délai de livraison, « rapport qualité-prix », « merci Temu »"),
    ("jacqueline", "Super table, un vrai coup de cœur. On ne s'y attendait pas. Je la rachèterais sans hésiter.", ""),
    ("ma-bo", "Montée tout de suite, et ma femme l'adore déjà.", ""),
    ("s-er", "Table très stable. Superbe qualité !", ""),
    ("dasha", "Très bonne qualité ! Je la recommande.", ""),
    ("va-ge", "Un produit vraiment magnifique, qui a l'air de bonne qualité. Agréablement surpris.", ""),
    ("ro-ns", "Très bon matériau. Entière satisfaction.", "délai de livraison"),
    ("isabel", "Elle rend très bien dans notre salon.", ""),
    ("josema", "Mieux que ce que j'attendais, elle est géniale.", ""),
    ("silvia", "Je l'adore, identique au site.", ""),
    ("wa-os", "Conforme à la description, rien à redire.", ""),
    ("elodie", "Conforme à ce que je recherchais.", ""),
    ("61-23", "Très belle table de salon.", ""),
    ("61-19", "Belle table, pratique.", ""),
    ("ce-86", "Elle est magnifique.", ""),
    ("xander", "Elle est parfaite.", ""),
    ("al-84", "Excellente.", ""),
    ("60-67", "Un bon meuble.", ""),
    ("di-53", "Très bien.", ""),
    ("es-ne", "Parfaite.", ""),
    ("patricia", "Parfaite.", ""),
    ("17-03", "Super.", ""),
    ("saskia", "Super table.", ""),
    ("vi-02", "Tout simplement géniale.", ""),
    ("al-78", "Entière satisfaction !", ""),
]

# Clé courte → nom tel que relevé sur Temu (la clé ci-dessus n'est qu'un repère lisible).
NOMS = {
    "selas-hie": "Selas Hié", "flummi-ball": "Flummi Ball", "audrey-allain": "Audrey Allain",
    "u7-66-cadeau": "u7***66", "sonia-colliga": "sonia colliga", "ya-ia": "ya***ia",
    "rebecca-loreley": "Rebecca “Black Loreley” Loreley", "66-71": "66***71", "65-28": "65***28",
    "ed-nk": "ed***nk", "65-72": "65***72", "fr-bc": "fr***bc", "ch-n": "Ch***n ", "pierre": "Pierre Acheteenligne",
    "aroa": "Aroa De La Vega", "et-ta": "et***ta", "ph-e3": "ph***e3", "cachinos": "Cachiños De Min",
    "lucia-ruiz": "Lucia Ruiz", "niinchen": "Niinchen", "ro-di": "ro***di", "ra-as": "ra***as",
    "ch-el": "ch***el", "sy-rt": "sy***rt", "ch-vie": " ch.....y s..vie", "lisa-clifford": "Lisa Clifford",
    "60-93": "60***93", "monica-oribe": "Mónica Oribe Parellada", "az-25": "az***25",
    "monica-barrera": "Mònica Barrera Ferrer", "oscar": "Óscar", "ba-mi": "Ba***mi", "fl-ib": "Fl**ib",
    "62-54": "62***54", "anamor": "Anamor", "sabina-marfil": "Sabina Marfil", "lp-ry": "lp*ry",
    "ch-02": "ch***02", "si-71": "si***71", "bl-th": "bl***th", "66-44": "66***44", "te-sa": "te***sa",
    "ann-ica": "Ann Ica", "jens-eggers": "Jens Eggers", "an-21": "an***21", "antonia": "Antonia Espinosa Hurtado",
    "ja-ea": "ja***ea", "kathy": "kathy matrikel", "mandy": "Mandy Zirol", "khalil": "Khalil Habash",
    "jacqueline": "Jacqueline Sylvester", "ma-bo": "ma*bo", "s-er": "s.***er", "dasha": "Dasha Dmitrenko",
    "va-ge": "va***ge", "ro-ns": "ro***ns", "isabel": "Isabel Ubeira Noguera", "josema": "josema bosqued",
    "silvia": "Silvia A. A", "wa-os": "wa***os", "elodie": "ELODIE DELAIRE", "61-23": "61***23",
    "61-19": "61***19", "ce-86": "ce***86", "xander": "Xander Lacatis", "al-84": "al***84",
    "60-67": "60***67", "di-53": "di***53", "es-ne": "es***ne", "patricia": "patricia cabello",
    "17-03": "17***03", "saskia": "Saskia Ramm", "vi-02": "vi***02", "al-78": "al***78",
}

# Noms relevés des avis 5 étoiles écartés, et pourquoi.
ECARTES = {
    "Ginger Red": "arrivée endommagée (choc sur le plateau)",
    "Jose Rey": "« Ok » et émojis, rien à lire",
    "C": "« Pero T », phrase coupée",
    "An**l ": "réserve : le tiroir pourrait être en bois",
    "Emanuela Marchese": "défaut : a dû percer de nouveaux trous",
    "Sylvia Meier": "réserve : notice en cyrillique seulement",
    "u7***66@2025-11-10": "doublon du même acheteur (son 2e avis, livraison et montage)",
    "65***69": "mise en garde en capitales sur la notice",
    "so***lo": "réserves : plateau « bancal » à l'ouverture, grince sans WD40",
    "lo***nt": "pas encore montée",
    "Steffi Jackstadt": "mise en garde : doigts pincés au repliage",
    "Alexander Bus": "ne parle que de la livraison",
    "le***er": "ne tient que par le prix et la comparaison avec l'Allemagne",
    "Nathalie Münzel": "éraflure due au transport",
    "Nicole Schulz": "mise en garde : doigts, amortisseurs puissants",
    "15***59": "ne parle que du rapport qualité-prix",
    "I. K.": "réserve : charnières visibles, vis à poser à l'envers",
}

MOIS = {"janv.": "janvier", "févr.": "février", "mars": "mars", "avr.": "avril", "mai": "mai", "juin": "juin",
        "juil.": "juillet", "août": "août", "sept.": "septembre", "oct.": "octobre", "nov.": "novembre",
        "déc.": "décembre"}


def date_longue(temu):
    j, m, a = temu.replace("le ", "").split(" ")
    return "%s %s %s" % ("1er" if j == "1" else j, MOIS[m], a)


def main():
    brut = json.loads((ICI / "table-basse-temu-brut-2026-10-22.json").read_text())
    cinq = [a for a in brut if a["score"] == 5 and (a.get("comment") or "").strip()]
    par_nom = {}
    for a in cinq:
        par_nom.setdefault(a["name"], []).append(a)

    actuels = json.loads((ICI / "table-basse.json").read_text())
    carrousel = [a for a in actuels if a.get("carrousel")]

    nouveaux = []
    for cle, texte, coupe in TRADUCTIONS:
        nom = NOMS[cle]
        candidats = sorted(par_nom[nom], key=lambda a: -a["time"])
        a = candidats[0]
        traduction = (a.get("review_lang") or {}).get("translate_comment")
        avis = {
            "texte": texte,
            "texte_temu": traduction or a["comment"].strip(),
            "date": date_longue(a["concat_time_lang"]),
            "note": 5,
            "nom": nom,
            "id_temu": a["review_id"],
        }
        if traduction:
            avis["texte_origine"] = a["comment"].strip()
        if coupe:
            avis["coupe"] = coupe
        nouveaux.append(avis)

    ids = [a["id_temu"] for a in nouveaux]
    assert len(ids) == len(set(ids)), "un avis Temu pris deux fois"
    tous_ids = {a["review_id"] for a in cinq}
    assert set(ids) <= tous_ids

    (ICI / "table-basse.json").write_text(json.dumps(carrousel + nouveaux, ensure_ascii=False, indent=1) + "\n")
    poser = json.loads((ICI / "table-basse.poser.json").read_text())
    poser = [a for a in poser if a.get("carrousel")]
    poser += [{"texte": a["texte"], "note": 5, "date": a["date"], "nom": a["nom"]} for a in nouveaux]
    (ICI / "table-basse.poser.json").write_text(json.dumps(poser, ensure_ascii=False, indent=1) + "\n")
    print("%d avis du carrousel + %d avis traduits ; %d écartés" % (len(carrousel), len(nouveaux), len(ECARTES)))


if __name__ == "__main__":
    main()
