#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Releve les notes et les avis de nos produits chez le fournisseur.

Ecrit UN fichier date par passage, jamais en place : un releve est une mesure,
elle ne se corrige pas, elle se refait. Le vault portait 876 avis pour le 184 et
82 pour le Massif, releves le 28/08 ; le 17/09 les vrais chiffres etaient 798 et
76. Un chiffre recopie derive, un chiffre releve non.

Deux garde-fous dans le comptage :
  - seuls les produits ACTIVE comptent. Un brouillon n'est pas en vente, il n'a
    donc rien a peser dans une note de boutique.
  - un produit sans note n'entre pas dans le releve, et le theme n'affichera
    donc aucune etoile sur sa fiche.

Profondeur : une page du fournisseur porte vingt avis. Tant que le bloc n'en
affichait que trois, une page suffisait. Le 20/09 il passe a six cartes sans la
moindre reserve dans le texte, et deux fiches ne suivaient plus : le nid ferme
n'offrait que deux avis exploitables sur vingt, le hamac mural un seul sur sept.
`--pages` va chercher les suivantes. Les statistiques, elles, ne viennent que de
la premiere page, seule qui les porte.

Usage : python3 avis_collecte.py            releve et ecrit (une page)
        python3 avis_collecte.py --pages 6  six pages par fiche
        python3 avis_collecte.py --montrer  affiche sans ecrire
"""
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_source import avis_utiles, statistiques  # noqa: E402
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
SORTIE = RACINE / "avis"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
API = ("https://feedback.aliexpress.com/pc/searchEvaluation.do"
       "?productId={ref}&lang=fr_FR&country=FR&page={page}&pageSize=20"
       "&filter=all&sort=complex_default")

# handle Shopify -> reference fournisseur.
# Les quinze premieres viennent de « DSERS, feuille de mapping ». Le jouet n'y
# figure pas : sa reference vient de « Sourcing, tableau produits », et son
# mapping DSERS reste a saisir. Les quatre poteaux de rechange n'ont aucune
# reference relevee a ce jour : ils n'afficheront donc aucune etoile.
REFS = {
    "le-massif": "1005008832320186",
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": "1005009660693142",
    "arbre-a-chat-170-cm-multi-niveaux": "1005008998367322",
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": "1005010173549875",
    "arbre-a-chat-compact-2-configurations": "1005006864981420",
    "arbre-a-chat-multi-niveaux-double-niche": "1005008824677113",
    "arbre-a-chat-nid-ferme-entree-de-gamme": "1005010285586174",
    "griffoir-vertical-42-cm-base-stable": "1005012856522726",
    "griffoir-mural-sisal-forme-feuille": "1005013045782601",
    "griffoir-mural-sisal-forme-souris": "1005010535976447",
    "planche-murale-sisal-lot-de-2": "1005012941049122",
    "parcours-mural-3-elements": "1005013004868734",
    "parcours-mural-5-elements": "1005012961240617",
    "hamac-mural": "1005011761871992",
    "herbe-a-chat-sechee": "1005007306677428",
    "jouet-a-macher-a-lherbe-a-chat": "1005007539889448",
    # Les quatre poteaux de rechange partagent une seule annonce, dont les
    # fibres sont des variantes. Reference donnee par Raji le 18/09 ; ses avis
    # parlent bien d'un poteau de remplacement (« la vis etait incluse »,
    # « remplacement parfait pour mon griffoir »). Elle manquait a la feuille
    # DSERS, qui s'arrete a quinze lignes.
    "poteau-sisal-de-rechange": "1005006319086043",
    "poteau-sisal-de-rechange-vert": "1005006319086043",
    "poteau-sisal-de-rechange-brun": "1005006319086043",
    "poteau-jute-de-rechange": "1005006319086043",
}


def interroger(ref, page=1):
    req = urllib.request.Request(API.format(ref=ref, page=page), headers={
        "User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())


def fusionner(pages):
    """Concatene les avis de plusieurs pages en ecartant les doublons.

    La cle est le texte normalise, la meme que `avis_utiles` emploie a
    l'interieur d'une page : le fournisseur repete parfois un avis d'une page
    sur la suivante, et publie tel quel il occuperait deux des six cartes.
    L'ordre des pages est conserve : le fournisseur classe par pertinence, on
    ne rebat pas ses cartes.
    """
    out, vus = [], set()
    for page in pages:
        for a in page:
            cle = " ".join(a["texte"].split()).lower()
            if cle in vus:
                continue
            vus.add(cle)
            out.append(a)
    return out


def statuts():
    r = gql("{ products(first:250){nodes{ handle status }} }")
    return {n["handle"]: n["status"] for n in r["data"]["products"]["nodes"]}


def main():
    montrer = "--montrer" in sys.argv
    pages_max = int(sys.argv[sys.argv.index("--pages") + 1]) if "--pages" in sys.argv else 1
    etat = statuts()
    produits, total_n, total_pondere = {}, 0, 0.0
    refs_comptees = set()
    hors_vente, sans_note, inconnus = [], [], []

    for handle, ref in REFS.items():
        if handle not in etat:
            inconnus.append(handle)
            continue
        if etat[handle] != "ACTIVE":
            hors_vente.append(f"{handle} ({etat[handle]})")
            continue
        time.sleep(0.8)
        try:
            rep = interroger(ref)
            st = statistiques(rep)
        except Exception as e:  # noqa: BLE001
            print(f"  {handle} : ARRET, {e!r}")
            return 1
        if st["notes"] == 0:
            sans_note.append(handle)
            continue
        # La premiere page porte les statistiques ; les suivantes n'apportent
        # que des avis. Une page vide arrete la fiche : le fournisseur a rendu
        # tout ce qu'il avait.
        lots = [avis_utiles(rep)]
        for p in range(2, pages_max + 1):
            time.sleep(0.8)
            try:
                lot = avis_utiles(interroger(ref, p))
            except Exception as e:  # noqa: BLE001
                print(f"  {handle} page {p} : {e!r}, on s'arrete la pour cette fiche")
                break
            if not lot:
                break
            lots.append(lot)
        produits[handle] = {"ref": ref, **st, "avis": fusionner(lots)}
        # L'agregat compte les ANNONCES, pas les fiches. Les quatre poteaux de
        # rechange partagent une seule annonce : compter ses 62 notes quatre
        # fois gonflerait le chiffre du heros de 186 avis qui n'existent pas.
        if ref not in refs_comptees:
            refs_comptees.add(ref)
            total_n += st["notes"]
            total_pondere += st["note"] * st["notes"]
        print(f"  {handle} : {st['note']} sur {st['notes']} notes, "
              f"{len(produits[handle]['avis'])} avis retenus")

    if inconnus:
        print(f"\nhandles absents du catalogue : {inconnus}")
    if hors_vente:
        print(f"hors vente, ne comptent pas : {hors_vente}")
    if sans_note:
        print(f"aucune note chez le fournisseur : {sans_note}")

    if not total_n:
        print("ARRET : aucune note relevee")
        return 1
    releve = {
        "releve_le": date.today().isoformat(),
        "produits": produits,
        "agregat": {
            "note": round(total_pondere / total_n, 1),
            "notes": total_n,
            "produits_notes": len(produits),
            "annonces_comptees": len(refs_comptees),
        },
    }
    print(f"\nagregat : {releve['agregat']['note']} sur {total_n} notes, "
          f"{len(refs_comptees)} annonce(s) distincte(s) pour {len(produits)} fiche(s)")
    if montrer:
        return 0
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"releve-{releve['releve_le']}.json"
    chemin.write_text(json.dumps(releve, ensure_ascii=False, indent=1))
    print(f"ecrit : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
