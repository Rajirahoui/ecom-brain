#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note, le nombre de notes et les avis retenus sur les fiches.

Le theme ne calcule rien : il rend ce que ces trois metachamps portent. Un
produit sans note n'a AUCUN des trois, et le theme n'affiche alors ni etoile ni
section. C'est le comportement voulu, pas un cas d'erreur, et c'est ce qui evite
une ligne d'etoiles vide sur les six produits que nous composons nous memes.

Six avis au maximum par fiche, et ce script ne les CHOISIT pas : il lit
`avis/selection-<date>.json`, etabli avis par avis en jugeant le sens de chaque
phrase. Un tri automatique ne sait pas faire ce travail, il l'a montre : il
laissait passer « Cependant, les surfaces en bois sont tres lisses, ce que tous
les chats n'apprecient pas », qui est un cinq etoiles.

Le texte pose vient toujours du RELEVE, jamais de la selection, qui ne sert qu'a
designer des index. Une citation recopiee perd ses espaces insecables sans que
rien ne le signale.

Usage : python3 avis_metachamps.py            essai a blanc
        python3 avis_metachamps.py --ecrire   ecrit
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
MAX_AVIS = 6

def definition_utile(url):
    """Largeur reellement servie une fois la photo posee dans le cadre 3/4 de la
    carte. Le nom du fichier televerse la porte : ch-avis-<handle>-<cle>-<w>.jpg.
    """
    m = re.search(r"-(\d+)\.jpg", url)
    return int(m.group(1)) if m else 0


def apparier(retenues, avis):
    """Une photo par carte. Deux regles, dans cet ordre.

    1. La photo de SON auteur, quand l'une des siennes a passe la revue a
       l'oeil. Un avis qui dit « le chat sur la photo pese 8 kg » devient alors
       vrai ; coiffe de la photo d'un inconnu, il ferait mentir la page. C'est
       ce qui sauve la carte du hamac mural, dont l'acheteuse ecrit que sa
       chatte « est devenue notre modele » : les trois photos retenues de cette
       fiche sont justement les siennes.
    2. Les cartes restantes prennent la plus nette encore libre.

    Les deux passes sont separees, et dans cet ordre : une passe unique
    donnerait la photo d'un auteur a la carte qui le precede.

    `retenues` ne porte que ce que la revue a l'oeil a garde. Une photo ecartee
    parce qu'une personne y apparait ne revient donc jamais par son auteur.
    """
    libres = sorted(retenues.values(), key=definition_utile, reverse=True)
    sortie = []
    for a in avis:
        sienne = ""
        for u in a.get("photos", []):
            cle = hashlib.sha1(u.encode()).hexdigest()[:10] + ".jpg"
            if cle in retenues and retenues[cle] in libres:
                sienne = retenues[cle]
                libres.remove(sienne)
                break
        sortie.append(sienne)
    return [s or (libres.pop(0) if libres else "") for s in sortie]


M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""
LIRE = "{ products(first:250){nodes{ id handle status }} }"
RELU = """{ products(first:250){nodes{ handle status
  note: metafield(namespace:"fiche", key:"note"){ value }
  avis_n: metafield(namespace:"fiche", key:"avis_n"){ value }
  avis: metafield(namespace:"fiche", key:"avis"){ value } }}}"""


def derniere_selection():
    """La selection la plus recente, et LE releve qu'elle cite.

    La selection designe ses avis par leur INDEX dans un releve precis. Prendre
    le dernier releve venu decalerait donc tous les textes en silence le jour
    ou quelqu'un relance une collecte : la fiche afficherait d'autres avis que
    ceux qui ont ete lus et valides, sans la moindre erreur.
    """
    fichiers = sorted(AVIS.glob("selection-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucune selection dans avis/.")
    date = fichiers[-1].stem.split("selection-")[1]
    releve = AVIS / f"releve-{date}.json"
    if not releve.exists():
        raise SystemExit(f"ARRET : {fichiers[-1].name} cite {releve.name}, absent.")
    return (json.loads(fichiers[-1].read_text()), fichiers[-1].name,
            json.loads(releve.read_text()), releve.name)


def main():
    ecrire = "--ecrire" in sys.argv
    selection, nom_selection, releve, nom_releve = derniere_selection()
    urls = json.loads((AVIS / "photos" / "urls.json").read_text())
    produits = {n["handle"]: n for n in gql(LIRE)["data"]["products"]["nodes"]}
    print(f"selection : {nom_selection}  sur  {nom_releve}")

    # Plusieurs fiches peuvent partager une annonce : les quatre poteaux de
    # rechange, dont les fibres sont des variantes. Leur pool d'avis est donc le
    # meme, et leur selection aussi. On decale l'ORDRE des cartes d'une fiche a
    # l'autre pour que les quatre pages ne soient pas quatre copies. Les avis
    # eux-memes ne changent pas : il n'en existe pas d'autres.
    par_ref = {}
    for h, x in releve["produits"].items():
        par_ref.setdefault(x["ref"], []).append(h)

    lot, absents = [], []
    for handle, p in releve["produits"].items():
        n = produits.get(handle)
        if not n:
            absents.append(handle)
            continue
        # Les avis affiches viennent de la SELECTION, choisie phrase par phrase
        # le 20/09 : un avis qui porte une reserve y a ete remplace par un autre
        # avis du meme fournisseur, jamais tronque. Aucun tri ne sait faire ce
        # choix, il demande de juger le sens de chaque phrase.
        cartes = selection.get(handle, [])[:MAX_AVIS]
        freres = par_ref[p["ref"]]
        if len(freres) > 1 and len(cartes) > 1:
            d = freres.index(handle) % len(cartes)
            cartes = cartes[d:] + cartes[:d]
        pool = p["avis"]
        # Le texte vient du RELEVE, jamais de la selection : le releve fait foi,
        # et une recopie perd les espaces insecables sans que rien ne le dise.
        photos = apparier(urls.get(handle, {}), [pool[c["index"]] for c in cartes])
        choisis = []
        for c, photo in zip(cartes, photos):
            a = pool[c["index"]]
            if a["texte"] != c["texte"]:
                raise SystemExit(f"ARRET : {handle} index {c['index']}, la selection "
                                 f"et le releve ne portent pas le meme texte.")
            choisis.append({
                "texte": a["texte"],
                "pays": a["pays"],
                "date": a["date"],
                "etoiles": a["etoiles"],
                "traduit": a["traduit"],
                "photo": photo,
            })
        # `photos` garde TOUTES les urls retenues a la revue, pas seulement
        # celles posees sur les cartes affichees : une photo relevee et
        # televersee ne doit pas se perdre parce que le rendu du jour a moins
        # de cartes que la fiche n'a de photos.
        toutes_photos = list(urls.get(handle, {}).values())
        charge = {"releve_le": releve["releve_le"], "ecrits": p["ecrits"],
                  "ventilation": p["ventilation"], "avis": choisis,
                  "photos": toutes_photos}
        print(f"  {handle} : {p['note']} sur {p['notes']} notes, "
              f"{len(choisis)} avis, {sum(1 for c in choisis if c['photo'])} photo(s)")
        lot += [
            {"ownerId": n["id"], "namespace": "fiche", "key": "note",
             "type": "number_decimal", "value": str(p["note"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis_n",
             "type": "number_integer", "value": str(p["notes"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis",
             "type": "json", "value": json.dumps(charge, ensure_ascii=False)},
        ]

    if absents:
        print(f"\nhandles du releve absents du catalogue : {absents}")
    print(f"\n{len(lot)} metachamp(s) a ecrire sur {len(lot) // 3} fiche(s)")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    for i in range(0, len(lot), 25):
        r = gql(M_SET, {"m": lot[i:i + 25]})
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
    print("Ecrit.")

    manques = []
    for n in gql(RELU)["data"]["products"]["nodes"]:
        if n["status"] != "ACTIVE":
            continue
        attendu = n["handle"] in releve["produits"]
        porte = bool(n["note"] and n["avis_n"] and n["avis"])
        if attendu != porte:
            manques.append(f"{n['handle']} attendu={attendu} porte={porte}")
        if porte:
            charge = json.loads(n["avis"]["value"])
            if sum(charge["ventilation"].values()) != int(n["avis_n"]["value"]):
                manques.append(f"{n['handle']} ventilation != avis_n")
    print("Relecture :", "conforme" if not manques else f"ECHEC {manques}")
    return 1 if manques else 0


if __name__ == "__main__":
    sys.exit(main())
