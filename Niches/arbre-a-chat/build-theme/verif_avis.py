#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle de la couche avis, sur les pages reellement servies.

Neuf controles, et chacun repond a une facon precise de mentir sans le vouloir :

  1. une fiche qui PORTE une note l'affiche, et le chiffre servi est celui du
     metachamp. Sinon le theme invente ou arrondit.
  2. une fiche SANS note n'affiche aucune etoile. Une ligne d'etoiles vide
     vaudrait aveu ; six produits du catalogue sont dans ce cas.
  3. aucune page ne sert `aggregateRating`, `ratingValue` ni `reviewCount`.
     Google exige que les avis balises soient collectes par le site lui meme :
     y declarer des notes de fournisseur mettrait en jeu les 27 offres
     approuvees le 17/09.
  4. chaque texte d'avis servi se retrouve MOT POUR MOT dans le releve. C'est
     ce qui interdit une reecriture en cours de route, la faute la plus facile
     a commettre et la plus difficile a voir.
  5. chaque compteur servi porte le mot « fournisseur ». Sans lui, la page
     attribue a Chateliers les clients d'un autre vendeur.
  6. le compteur du heros egale le metachamp de boutique.
  7. les cartes servies sont AUSSI NOMBREUSES que les avis du metachamp. Une
     carte de moins passerait inapercue : le rail defile, on ne compte pas.
  8. chaque carte qui doit porter une photo porte le cadre 3/4. Sans lui, la
     photo reprend sa hauteur propre et les cartes se desalignent, ce qui etait
     precisement le defaut corrige le 20/09.
  9. le rail existe. Sans lui le bloc est rendu par un autre gabarit que celui
     qu'on croit pousser.

Sourcer ~/.shopify-ecombrain.env avant.
Usage : python3 verif_avis.py --theme <id>
        python3 verif_avis.py --live
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
AVIS = Path(__file__).parent / "avis"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
BALISES = ("aggregateRating", "ratingValue", "reviewCount")
ECHECS = []


def exiger(cond, msg):
    print(("  ok    " if cond else "  ECHEC ") + msg)
    if not cond:
        ECHECS.append(msg)
    return cond


def ouvreur():
    import http.cookiejar
    jar = http.cookiejar.CookieJar()
    o = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    o.addheaders = [("User-Agent", UA), ("Accept-Language", "fr-FR,fr;q=0.9")]
    return o


def charger(o, url, essais=5):
    """Le storefront rend 429 des qu'on enchaine : on attend et on reessaie
    plutot que de lire une page de limitation comme une page vide."""
    attente = 8
    for n in range(essais):
        try:
            return o.open(url, timeout=40).read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code != 429 or n == essais - 1:
                raise
            print(f"    429, attente de {attente} s", flush=True)
            time.sleep(attente)
            attente *= 2


def theme_main():
    n = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")["data"]["themes"]["nodes"][0]
    return n["id"].rsplit("/", 1)[-1], n["name"]


def main(argv):
    if "--theme" in argv:
        theme_id = argv[argv.index("--theme") + 1]
        racine = f"{BASE}/?preview_theme_id={theme_id}"
    elif "--live" in argv:
        theme_id, nom = theme_main()
        racine = f"{BASE}/"
        print(f"theme EN LIGNE : {nom} ({theme_id})")
    else:
        print(__doc__)
        return 2

    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve.")
    releve = json.loads(fichiers[-1].read_text())
    print(f"releve : {fichiers[-1].name}")

    d = gql("""{ products(first:250){nodes{ handle status onlineStoreUrl
        note: metafield(namespace:"fiche", key:"note"){ value }
        avis: metafield(namespace:"fiche", key:"avis"){ value } }}}""")
    fiches = [n for n in d["data"]["products"]["nodes"]
              if n["status"] == "ACTIVE" and n["onlineStoreUrl"]]
    avec = [n for n in fiches if n["note"]]
    sans = [n for n in fiches if not n["note"]]
    print(f"{len(fiches)} fiches publiques : {len(avec)} avec note, {len(sans)} sans\n")

    o = ouvreur()
    charger(o, racine)

    for n in avec:
        time.sleep(1.5)
        print(n["handle"])
        html = charger(o, f"{BASE}/products/{n['handle']}")
        note = n["note"]["value"].replace(".", ",")
        exiger(f"{note}/5" in html, f"controle 1, note {note}/5 servie")
        exiger(not any(b in html for b in BALISES),
               "controle 3, aucun aggregateRating dans le JSON-LD")
        exiger("avis fournisseur" in html or "chez notre fournisseur" in html,
               "controle 5, le compteur dit « fournisseur »")
        charge = json.loads(n["avis"]["value"])
        textes = [a["texte"] for a in charge["avis"]]
        source = {a["texte"] for a in releve["produits"].get(n["handle"], {}).get("avis", [])}
        hors = [t[:48] for t in textes if t not in source]
        exiger(not hors, f"controle 4, chaque avis servi vient du releve (hors : {hors})")
        rendus = sum(1 for t in textes if t[:40] in html)
        exiger(rendus == len(textes),
               f"controle 4, les {len(textes)} avis sont rendus mot pour mot (vu {rendus})")
        # La fiche du Massif duplique sa page en une branche desktop et une
        # branche mobile, masquees l'une ou l'autre en CSS : les deux rails
        # coexistent dans le DOM, et le compte des cartes doit en tenir compte.
        rails = html.count('class="ch-avis-rail"')
        exiger(rails >= 1, "controle 9, le rail d'avis est rendu")
        cartes = html.count('class="ch-avis-carte"')
        exiger(cartes == len(textes) * max(rails, 1),
               f"controle 7, {len(textes) * max(rails, 1)} carte(s) attendue(s), {cartes} servie(s)")
        avec_photo = sum(1 for a in charge["avis"] if a.get("photo"))
        cadres = html.count("aspect-ratio: 3 / 4")
        exiger(cadres == avec_photo * max(rails, 1),
               f"controle 8, {avec_photo * max(rails, 1)} cadre(s) 3/4 attendu(s), {cadres} servi(s)")

    for n in sans:
        time.sleep(1.5)
        print(n["handle"])
        html = charger(o, f"{BASE}/products/{n['handle']}")
        exiger("avis fournisseur" not in html,
               "controle 2, aucune etoile sur une fiche sans note")
        exiger('id="avis"' not in html, "controle 2, aucune section avis")

    time.sleep(1.5)
    print("\naccueil")
    html = charger(o, f"{BASE}/")
    ag = gql("""{ shop { metafield(namespace:"fiche", key:"avis_agregat"){ value } } }""")
    charge = json.loads(ag["data"]["shop"]["metafield"]["value"])
    # Le compteur du heros porte un separateur de milliers, et l'espace qui le
    # fait n'est pas la meme d'un rendu a l'autre : espace ordinaire, fine
    # insecable, ou &nbsp;. Une comparaison qui n'en retire qu'une seule fait
    # echouer le controle sur une page parfaitement juste, ce qui est aussi
    # grave qu'un controle qui passe sur une page fausse. On normalise tout.
    nu = re.sub(r"[\s\u00a0\u202f]|&nbsp;|&#8239;", "", html)
    exiger(str(charge["n"]) in nu,
           f"controle 6, le heros sert {charge['n']} avis")
    exiger(not any(b in html for b in BALISES),
           "controle 3, aucun aggregateRating sur l'accueil")

    print(f"\n{len(ECHECS)} echec(s)")
    for e in ECHECS:
        print("  - " + e)
    return 1 if ECHECS else 0


sys.exit(main(sys.argv))
