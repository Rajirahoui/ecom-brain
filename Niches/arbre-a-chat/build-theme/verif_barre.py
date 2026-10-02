#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais du prix barre sur la fiche.

Un barre ment s'il apparait sur un produit non eligible (le registre de
barre.py en decide), s'il annonce un montant faux, s'il survit a l'echeance, ou
si les donnees structurees suivent le prix remise au lieu du prix produit que
le flux Google porte : ce dernier cas ferait suspendre le produit en Shopping.

Eligible = interrupteur allume, offre en cours non echue, offre.barre_fin du
produit egale a la fin de l'offre, prix de la variante servie au moins egal au
seuil.

Usage : python3 verif_barre.py le-massif
        python3 verif_barre.py le-massif --theme 200899985791
"""
import datetime as dt
import json
import re
import sys

sys.path.insert(0, ".")

BARRE = re.compile(
    r'<s class="ch-prix-barre"([^>]*)>([^<]*)</s>\s*<span class="ch-prix-actuel"[^>]*>([^<]*)</span>'
)


def _attr(attrs, nom):
    m = re.search(rf'{nom}="([^"]*)"', attrs)
    return m.group(1) if m else None


def barres(html):
    return [{
        "barre": b.strip(), "actuel": a.strip(), "fin": _attr(attrs, "data-ch-fin"),
        "seuil": int(_attr(attrs, "data-ch-seuil") or 0),
        "montant": int(_attr(attrs, "data-ch-montant") or 0),
    } for attrs, b, a in BARRE.findall(html)]


def prix_jsonld(html):
    out = []
    for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        out += re.findall(r'"price"\s*:\s*"?([0-9.]+)', bloc)
    return out


def euros(cents):
    return f"{cents / 100:.2f}".replace(".", ",") + " €"


def controles_barre(html, attendu, prix_cents, montant_cents, fin):
    rendus = barres(html)
    ld = prix_jsonld(html)
    yield "les donnees structurees gardent le prix produit", bool(ld) and all(
        abs(float(p) * 100 - prix_cents) < 1 for p in ld[:1]
    )
    if not attendu:
        yield "produit non eligible, aucun barre", not rendus
        return
    yield "un barre est rendu", len(rendus) >= 1
    yield "le barre est le prix produit", all(r["barre"] == euros(prix_cents) for r in rendus)
    yield "le prix a cote du barre vaut le prix moins le montant", all(
        r["actuel"] == euros(prix_cents - montant_cents) for r in rendus
    )
    yield "la date du barre est celle de l'offre", all(
        (r["fin"] or "")[:16] == (fin or "")[:16] for r in rendus
    )


def attendu_pour(handle, prix_cents):
    """Ce que le registre et l'offre en cours imposent pour ce produit."""
    from barre import interrupteur
    from shopify import gql
    from verif_offres import offre_en_base

    meta = offre_en_base()
    if not meta or not interrupteur():
        return False, 0, None
    val = json.loads(meta["value"])
    if val.get("montant") is None or val.get("seuil") is None:
        return False, 0, None
    fin = dt.datetime.fromisoformat(val["fin"])
    if fin <= dt.datetime.now(fin.tzinfo):
        return False, 0, None
    m = gql('query($h:String!){productByHandle(handle:$h){metafield(namespace:"offre",key:"barre_fin"){value}}}',
            {"h": handle})["data"]["productByHandle"]["metafield"]
    marque = bool(m) and m["value"] == val["fin"]
    return marque and prix_cents >= int(val["seuil"]) * 100, int(val["montant"]) * 100, val["fin"]


def main(argv):
    from verif_gmc_prix import BASE, charger, ouvreur, theme_rendu

    if not argv:
        print(__doc__)
        return 2
    handle = argv[0]
    ouvre = ouvreur()
    if "--theme" in argv:
        cible = argv[argv.index("--theme") + 1]
        charger(ouvre, f"{BASE}/?preview_theme_id={cible}")
    else:
        from shopify import gql

        cible = gql("{themes(first:1,roles:[MAIN]){nodes{id}}}")["data"]["themes"]["nodes"][0]["id"].rsplit("/", 1)[-1]
    html = charger(ouvre, f"{BASE}/products/{handle}")
    if len(html) < 20000:
        print(f"ARRET : {len(html)} octets, page de verification ou throttle, rien a conclure")
        return 1
    if theme_rendu(html) != cible:
        print(f"ARRET : la page rend le theme {theme_rendu(html)}, pas {cible}")
        return 1
    p = json.loads(charger(ouvre, f"{BASE}/products/{handle}.js"))
    dispo = [v for v in p["variants"] if v["available"]] or p["variants"]
    prix = int(dispo[0]["price"])
    attendu, montant, fin = attendu_pour(handle, prix)
    print(f"{handle} : theme {cible}, prix {euros(prix)}, barre attendu : {'oui' if attendu else 'non'}")
    ko = 0
    for nom, ok in controles_barre(html, attendu, prix, montant, fin):
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
