#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire trois promesses que l'execution du store ne peut pas tenir.

Trouvees par la sweep du 14/09, puis VERIFIEES une par une contre l'Admin API
avant toute ecriture (les agents de verification de la sweep avaient tous echoue
sur la limite de session, donc leurs trouvailles etaient brutes).

LOT 1, le jouet annonce OFFERT.
  Constat : aucune des quatre remises automatiques actives ne contient
  jouet-a-macher-a-lherbe-a-chat. CH-REMISE-ARBRES donne un griffoir,
  CH-REMISE-GRIFFOIRS un griffoir mural, CH-REMISE-MURAUX un hamac,
  CH-REMISE-PIECES de l'herbe. Le client voit OFFERT, paie, et ne recoit rien.
  Geste : le jouet sort des listes fiche.offerts (20 produits) et des tableaux
  offerts de fiche.paliers (12 produits), et sa propre fiche cesse de l'annoncer.

LOT 2, le guide et le jouet annonces DANS LE CARTON.
  Constat : la page Livraison dit « votre arbre est commande aupres de notre
  fabricant partenaire au moment de votre achat, puis expedie directement ».
  Le vendeur ne touche jamais le colis, il ne peut donc rien y glisser.
  Geste : la FAQ du carton ne liste plus que ce que le fabricant met dedans.

LOT 3, le guide dit LIVRE AVEC CHAQUE ARBRE.
  Le guide existe vraiment et il est lisible en ligne. C'est le mot « livre »
  qui est faux, pas le cadeau. On ne retire pas le guide, on dit ou il est.

LOT 4, la charge et le diametre annonces SUR CHAQUE FICHE.
  Constat : zero arbre sur sept publie une charge. Le diametre n'existe que sur
  les quatre poteaux de rechange et un griffoir. Et deux fiches disent le
  contraire mot pour mot : « La charge supportee n'est pas publiee par le
  fabricant et nous ne l'annoncerons pas. » La promesse se contredit elle-meme.
  Geste : la promesse dit desormais ce que les fiches font vraiment.

Usage :
    python3 gmc_promesses.py            # dry-run
    python3 gmc_promesses.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-promesses-2026-09-14"

# --- LOT 2 et 3 et 4 : chaines du theme ---------------------------------------
THEME_REMPLACEMENTS = [
    # lot 3 : le guide est en ligne, il n'est pas glisse dans le carton
    ("Lisible en ligne, envoyé avec chaque arbre", "Lisible en ligne, dès la commande"),
    ("GUIDE OFFERT, LIVRÉ AVEC CHAQUE ARBRE", "GUIDE OFFERT, À LIRE EN LIGNE"),
    # lot 4 : la promesse de cotes dit ce que les fiches font vraiment
    ("Hauteur, charge et diamètre des poteaux en clair",
     "Les cotes constatées, en clair"),
    ("Chaque fiche publie la hauteur, la charge et le diamètre des poteaux.",
     "Chaque fiche publie les cotes constatées, et dit lesquelles manquent."),
    ("Chaque fiche CHATELIERS publie la hauteur, la charge et le diamètre des poteaux.",
     "Chaque fiche CHATELIERS publie les cotes constatées, et dit lesquelles manquent."),
    ("Hauteur totale, empreinte au sol, diamètre des poteaux et charge par plateau, en clair sur chaque fiche.",
     "Les cotes constatées, en clair sur chaque fiche."),
    ("Cotes publiées : hauteur, empreinte, diamètre",
     "Les cotes constatées, publiées"),
]

FICHIERS_THEME = [
    "sections/ch-accueil.liquid",
    "sections/ch-collection.liquid",
    "sections/ch-guide.liquid",
    "sections/ch-guide7.liquid",
    "sections/ch-histoire.liquid",
    "sections/ch-header.liquid",
    "snippets/ch-mega-panneau.liquid",
]

# --- LOT 2 : la FAQ du carton -------------------------------------------------
CARTON = [
    ("Toutes les pièces à plat, la visserie et la notice, le guide et le jouet à mâcher.",
     "Toutes les pièces à plat, la visserie et la notice."),
    ("Tous les modules, les tenons et la notice, le guide et le jouet à mâcher.",
     "Tous les modules, les tenons et la notice."),
]

# --- LOT 1 : la fiche du jouet ------------------------------------------------
JOUET = "jouet-a-macher-a-lherbe-a-chat"
JOUET_BANDES = [
    ('"kicker":"Offert","titre":"Il part dans le carton de toute formule complète, sans rien demander"',
     '"kicker":"Le prix","titre":"Quatre euros quatre-vingt-dix, à ajouter à la commande si vous le voulez"'),
    ('["Il est offert, vraiment ?","Oui, avec toute formule complète du catalogue. '
     'Il apparaît dans la liste du carton sur chaque fiche concernée. Commandé seul, il est facturé 4,90 €."]',
     '["Il se commande seul ?","Oui. Il coûte 4,90 € et s\'ajoute à n\'importe quelle commande, '
     'seul ou avec un arbre."]'),
    ('"alt":"Le jouet souris pose dans le carton d\'un arbre, avant fermeture"',
     '"alt":"Le jouet souris, posé à côté du carton d\'un arbre"'),
]

LIRE_THEME = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
ECRIRE_THEME = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""
LIRE_PRODUITS = """{ products(first:60){ nodes{ id handle status
        metafields(first:40){ nodes{ namespace key type value } } } } }"""


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    total = 0

    # ---- theme -----------------------------------------------------------
    a_pousser = []
    noeuds = gql(LIRE_THEME, {"id": THEME, "f": FICHIERS_THEME})["data"]["theme"]["files"]["nodes"]
    assert len(noeuds) == len(FICHIERS_THEME), f"{len(noeuds)} fichiers lus sur {len(FICHIERS_THEME)}"
    for n in sorted(noeuds, key=lambda x: FICHIERS_THEME.index(x["filename"])):
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres, compte = avant, 0
        for vieux, neuf in THEME_REMPLACEMENTS:
            compte += apres.count(vieux)
            apres = apres.replace(vieux, neuf)
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        if compte:
            print(f"  {compte:>2} dans theme/{n['filename']}")
            total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    # ---- produits : carton, offerts, paliers, fiche du jouet --------------
    produits = gql(LIRE_PRODUITS)["data"]["products"]["nodes"]
    (SAUVEGARDE / "produits.json").write_text(
        json.dumps(produits, ensure_ascii=False, indent=1), encoding="utf-8")

    maj = []
    for p in produits:
        for m in p["metafields"]["nodes"]:
            cle, valeur, avant = f"{m['namespace']}.{m['key']}", m["value"], m["value"]
            n = 0

            if cle == "fiche.bandes":
                for vieux, neuf in CARTON:
                    n += valeur.count(vieux)
                    valeur = valeur.replace(vieux, neuf)
                if p["handle"] == JOUET:
                    for vieux, neuf in JOUET_BANDES:
                        c = valeur.count(vieux)
                        if not c:
                            print(f"  ATTENTION {JOUET} : fragment introuvable -> {vieux[:60]}")
                        n += c
                        valeur = valeur.replace(vieux, neuf)

            elif cle == "fiche.offerts":
                liste = json.loads(valeur)
                if "jouet" in liste:
                    liste = [x for x in liste if x != "jouet"]
                    valeur = json.dumps(liste, ensure_ascii=False)
                    n += 1

            elif cle == "fiche.paliers":
                data = json.loads(valeur)
                for palier in data:
                    if "jouet" in (palier.get("offerts") or []):
                        palier["offerts"] = [x for x in palier["offerts"] if x != "jouet"]
                        n += 1
                if n:
                    valeur = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

            if not n:
                continue
            if m["type"] in ("json", "list.single_line_text_field"):
                json.loads(valeur)  # un JSON casse rend la fiche muette sans erreur Shopify
            print(f"  {n:>2} dans {p['handle'][:34]}/{cle}  [{p['status']}]")
            total += n
            if valeur != avant:
                maj.append({"ownerId": p["id"], "namespace": m["namespace"], "key": m["key"],
                            "type": m["type"], "value": valeur})

    print(f"\ntotal : {total} occurrences, {len(a_pousser)} fichier(s) de theme, "
          f"{len(maj)} metachamp(s)")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return

    if a_pousser:
        r = gql(ECRIRE_THEME, {"id": THEME, "f": a_pousser})
        print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")

    # metafieldsSet plafonne a 25 par appel
    for i in range(0, len(maj), 25):
        lot = maj[i:i + 25]
        r = gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
                     metafields{ key } userErrors{ field message } } }""", {"m": lot})
        erreurs = r["data"]["metafieldsSet"]["userErrors"]
        print(f"metafieldsSet {i}-{i+len(lot)} :", erreurs or f"{len(lot)} ecrits")


main()
