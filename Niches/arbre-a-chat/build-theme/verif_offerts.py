#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle la tache 8 : la fiche jouet, la remise qui la soutient, les bundles.

Trois sujets distincts, un seul fichier de controle parce que les trois
sont la meme decision (le bloc formules offre le jouet sur trois familles,
pas une seule) vue sous trois angles : la promesse ecrite sur la fiche, la
remise qui l'encaisse si le client ajoute le jouet lui-meme, et les anciens
bundles que le bloc remplace.

Ruling 3 du scan de pre-vol (tache 8) : ces controles catalogue live vont
ici, pas dans verif_formules.py qui ne lit qu'un fichier Liquid local.

Usage : python3 verif_offerts.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verif_paliers import gql  # noqa: E402

RACINE = Path(__file__).parent

JOUET = "jouet-a-macher-a-lherbe-a-chat"

# Les treize anciens packs que le bloc formules remplace (brief tache 8).
BUNDLES = ["bundle-salon", "bundle-salon-170", "bundle-salon-184",
           "bundle-salon-sol-plafond", "bundle-salon-double-niche",
           "bundle-salon-compact", "bundle-salon-nid-ferme", "bundle-durabilite",
           "composition-feuille-souris", "coin-sieste-planches-hamac",
           "duo-canape-griffoir-planches", "pack-parcours-3-hamac",
           "mur-complet-parcours-hamac"]

# La remise BXGY qui offrait le jouet quand le client l'ajoutait lui-meme au
# panier depuis sa fiche a ete SUPPRIMEE le 13/09 (revue finale, point 2) :
# etendue le matin meme aux trois collections arbres-a-chat/griffoirs/
# arbres-muraux, elle partageait alors son declencheur avec les quatre
# regles CH-REMISE-* sur les memes produits. Eprouve sur trois vrais
# paniers (Massif+griffoir+jouet, griffoir vertical+feuille+jouet,
# parcours 5+hamac+jouet) : Shopify consomme la ligne declencheuse pour
# UNE seule des regles concurrentes, jamais les deux. Sur les deux paniers
# eprouves, la regle de famille (CH-REMISE-ARBRES, CH-REMISE-GRIFFOIRS)
# gagnait systematiquement et le jouet repartait facture 4,90 EUR alors
# qu'annonce offert. Le jouet reste une INCLUSION PHYSIQUE au carton
# (fiche.offerts, ecrire_offerts_jouet.py) : il ne part plus jamais comme
# ligne de panier depuis le bloc formules, la remise n'aurait plus servi
# qu'au client ajoutant le jouet seul, pour un cout (le conflit) superieur
# au benefice. `_remise_jouet_absente` ci-dessous prouve la suppression au
# lieu de supposer qu'un ID reste valide indefiniment.
REMISE_JOUET = "gid://shopify/DiscountAutomaticNode/2629797675391"

# Formulations qui reservaient le cadeau aux arbres, relevees sur la fiche
# live le 13/09 avant correction, sur descriptionHtml + fiche.bandes +
# fiche.benefices + global.description_tag reunis (tags HTML retires avant
# recherche : un <strong> au milieu d'une phrase ne doit pas la cacher).
# Une seule occurrence par phrase suffit a faire echouer le check : ce
# n'est pas une liste des quatre passages du brief, elle couvre aussi les
# occurrences trouvees en relisant la fiche entiere (specs, bloc « Offert »,
# FAQ, benefices) que le brief demandait de chercher sans les lister.
INTERDITS = [
    "Offert avec votre arbre",
    "Offert avec un arbre",
    "sans arbre",
    "avec tout arbre à chat",
    "chaque arbre du catalogue",
    "carton de tout arbre à chat",
    "chaque fiche d'arbre",
    "pour toute commande d'un arbre à chat",
]

# Les nouvelles formulations qui doivent avoir pris leur place (les quatre
# passages du brief ; les reformulations de specs/FAQ/benefices ne sont pas
# reprises mot pour mot ici, INTERDITS suffit a prouver qu'elles ont change).
NOUVELLES_FORMULATIONS = [
    "Offert avec toute formule complète",
    "Ce jouet vous est offert dès que vous choisissez une formule complète",
    "Offert avec une formule, facturé seul",
    "Dès que vous choisissez une formule complète, ce jouet est offert",
]

# Les trois mentions de « arbre » qui ne conditionnent aucune gratuite et
# doivent survivre telles quelles : description produit, alt d'une photo,
# phrase de signature. Si ce compte bouge, une phrase legitime a disparu ou
# une phrase de gratuite a ete oubliee : les deux sont un echec.
LEGITIMES = [
    "Sur l'arbre",
    "carton d'un arbre, avant fermeture",
    "Un arbre ou un griffoir s'adopte",
]


def _texte_brut(html):
    return re.sub(r"<[^>]+>", "", html)


def _champs_jouet():
    q = """{ products(first:1, query:"handle:%s"){ nodes{
             descriptionHtml
             metafields(first:20){ nodes{ namespace key value } } } } }""" % JOUET
    n = gql(q)["data"]["products"]["nodes"]
    if not n:
        return None
    p = n[0]
    mf = {f"{m['namespace']}.{m['key']}": m["value"] for m in p["metafields"]["nodes"]}
    return {
        "descriptionHtml": p["descriptionHtml"],
        "fiche.bandes": mf.get("fiche.bandes", "") or "",
        "fiche.benefices": mf.get("fiche.benefices", "") or "",
        "global.description_tag": mf.get("global.description_tag", "") or "",
    }


def _combine(champs):
    return " ".join([
        _texte_brut(champs["descriptionHtml"]),
        champs["fiche.bandes"],
        champs["fiche.benefices"],
        champs["global.description_tag"],
    ])


def catalogue_complet():
    """Tout le catalogue (33 produits), templateSuffix inclus.

    Bug trouve en ecrivant ce controle (etape 2 du TDD) : la recherche
    `query:"template_suffix:ch-bundle"` suggeree par le brief ne filtre
    rien du tout chez Shopify, elle rend 30 produits sur 33 quel que soit
    le motif teste (avec ou sans quotes). `template_suffix` n'est pas un
    champ de recherche reconnu par l'API products : mieux vaut relire tout
    le catalogue et filtrer soi-meme en Python sur la valeur exacte du
    champ, plutot que faire confiance a un filtre serveur qui se tait au
    lieu d'echouer.
    """
    q = '{ products(first:100){ nodes{ handle status onlineStoreUrl templateSuffix } } }'
    return gql(q)["data"]["products"]["nodes"]


def statuts_bundles():
    return {p["handle"]: (p["status"], p["onlineStoreUrl"])
            for p in catalogue_complet() if p["handle"] in BUNDLES}


def handles_template_bundle():
    return {p["handle"] for p in catalogue_complet() if p["templateSuffix"] == "ch-bundle"}


def tous_les_produits():
    return {p["handle"]: p["status"] for p in catalogue_complet()}


def remise_jouet_node():
    q = '{ automaticDiscountNode(id: "%s") { id } }' % REMISE_JOUET
    return gql(q)["data"]["automaticDiscountNode"]


CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("la fiche jouet ne reserve plus le cadeau aux arbres")
def _jouet_formulations_interdites():
    champs = _champs_jouet()
    assert champs is not None, f"{JOUET} introuvable au catalogue"
    combine = _combine(champs)
    for interdit in INTERDITS:
        assert interdit not in combine, f"reste : « {interdit} »"


@check("les quatre nouvelles formulations sont posees sur la fiche")
def _jouet_nouvelles_formulations():
    champs = _champs_jouet()
    combine = _combine(champs)
    for texte in NOUVELLES_FORMULATIONS:
        assert texte in combine, f"absente : « {texte} »"


@check("seules les trois mentions legitimes de « arbre » survivent")
def _jouet_mentions_legitimes():
    champs = _champs_jouet()
    combine = _combine(champs)
    total = len(re.findall(r"arbre", combine, re.I))
    assert total == len(LEGITIMES), (
        f"{total} mention(s) de « arbre » sur la fiche, {len(LEGITIMES)} attendue(s)")
    for texte in LEGITIMES:
        assert texte in combine, f"mention legitime disparue : « {texte} »"


@check("la remise BXGY du jouet reste supprimee (conflit de declencheur avec CH-REMISE-*, 13/09)")
def _remise_jouet_absente():
    d = remise_jouet_node()
    assert d is None, f"la remise existe encore : {d} (voir le ruling du 13/09 en tete de fichier)"


@check("exactement les treize bundles repertories portent le template ch-bundle")
def _bundles_exacts():
    vus = handles_template_bundle()
    assert vus == set(BUNDLES), f"ecart : {vus ^ set(BUNDLES)}"


@check("les treize produits-bundle sont en DRAFT et hors storefront")
def _bundles_draft():
    statuts = statuts_bundles()
    for h in BUNDLES:
        assert h in statuts, f"{h} absent du catalogue"
        statut, url = statuts[h]
        assert statut == "DRAFT", f"{h} est {statut}"
        assert url is None, f"{h} reste accessible : {url}"


@check("aucun produit hors de la liste n'est passe en DRAFT au passage")
def _rien_d_autre_en_draft():
    tous = tous_les_produits()
    hors_draft = {h for h, s in tous.items() if s != "ACTIVE"}
    inattendu = hors_draft - set(BUNDLES)
    assert not inattendu, f"en DRAFT sans etre dans la liste des bundles : {inattendu}"


@check("fiche.offerts n'est plus jamais lu comme exigeant 'jouet' (fusion du 13/09)")
def _offerts_ne_reclame_plus_jouet():
    """Jusqu'a la fusion du 13/09, ce fichier exigeait l'INVERSE de ce qui
    suit : que toute fiche eligible au jouet (OFFERTS_JOUET, paliers.py)
    porte 'jouet' dans son metachamp fiche.offerts. Depuis la fusion du bloc
    carton dans l'accordeon, paliers.calculer() retire 'jouet' de
    fiche.offerts INCONDITIONNELLEMENT avant tout calcul (base_offerts) et
    le rajoute lui-meme, palier par palier, selon OFFERTS_JOUET + le palier
    (pack ou non) : que le metachamp porte 'jouet' ou pas ne change plus
    rien au rendu. Ce check ne verifie donc plus une presence, mais que le
    calcul reste correct meme quand fiche.offerts NE porte PAS 'jouet' (cas
    de toutes les fiches accessoires : poteau, herbe, jouet lui-meme) :
    aucune ne doit lever ni faire apparaitre 'jouet' hors d'un palier pack
    d'une famille eligible.
    """
    from verif_paliers import catalogue  # noqa: E402 (import tardif, evite un cycle au chargement)
    from paliers import calculer, OFFERTS_JOUET  # noqa: E402
    cat = catalogue()
    for h in ("poteau-sisal-de-rechange", "herbe-a-chat-sechee", JOUET):
        assert h not in OFFERTS_JOUET, f"{h} ne devrait pas etre dans OFFERTS_JOUET"
        for p in calculer(h, cat):
            assert "jouet" not in p["offerts"], (
                f"{h} : palier {p['cle']} porte 'jouet' alors que la fiche "
                f"n'est pas dans OFFERTS_JOUET")


@check("le-massif porte desormais un metachamp fiche.offerts normal, plus de carton en dur")
def _offerts_massif_normalise():
    """Fusion du 13/09 (revue du proprietaire, sangle absente de tous les
    paliers) : le-massif etait le seul produit sans metachamp fiche.offerts,
    son carton ecrit en dur dans sections/ch-fiche.liquid. Ce hardcode a
    disparu (ecrire_offerts_massif.py a pose le metachamp, paliers.calculer()
    le lit comme toute autre fiche) : plus de check dedie sur le Liquid, un
    metachamp normal suffit desormais.
    """
    q = """{ products(first:1, query:"handle:le-massif"){ nodes{
             metafield(namespace:"fiche", key:"offerts"){ value } } } }"""
    nodes = gql(q)["data"]["products"]["nodes"]
    assert nodes, "le-massif introuvable au catalogue"
    mf = nodes[0]["metafield"]
    valeur = json.loads(mf["value"]) if mf else None
    assert valeur == ["sangle", "guide"], (
        f"fiche.offerts sur le-massif = {valeur}, attendu ['sangle', 'guide']")


def main():
    rate = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok    {nom}")
        except AssertionError as e:
            rate += 1
            print(f"  RATE  {nom} : {e}")
        except Exception as e:
            rate += 1
            print(f"  RATE  {nom} : {type(e).__name__} : {e}")
    print(f"\n{len(CHECKS) - rate}/{len(CHECKS)} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
