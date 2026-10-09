#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais du moteur d'offres.

Deux modes, parce que les deux mensonges possibles ne vivent pas au meme
endroit.

  --api   compare la date annoncee (metachamp offre.courante) a la date de
          fin de la remise Shopify reelle. C'est le controle qui empeche le
          minuteur de mentir, et il ne demande aucune page servie.

  <url>   controle une page reellement servie : minuteur, etiquettes, et
          surtout le TEXTE du bandeau. Un bandeau qui garde le texte de l'offre
          apres l'echeance ment tout autant qu'un decompte qui tourne encore,
          et il le fait en silence puisque le decompte, lui, a disparu.

Depuis le calendrier d'offres (calendrier.py), l'offre a afficher est la
fenetre qui court, et offre.courante seulement quand aucune ne court : les deux
modes lisent la meme source que le theme.

Usage : python3 verif_offres.py --api
        python3 verif_offres.py https://chateliers.com/products/le-massif
        python3 verif_offres.py https://chateliers.com/ --theme 201028895103   un apercu
"""
import datetime as dt
import http.cookiejar
import json
import re
import sys
import urllib.request

sys.path.insert(0, ".")


def offre_en_base():
    from shopify import gql

    m = gql('{shop{metafield(namespace:"offre",key:"courante"){value type}}}')
    return (m["data"]["shop"] or {}).get("metafield")


def remises_en_base():
    from shopify import gql

    r = gql("{discountNodes(first:50){nodes{discount{"
            "... on DiscountAutomaticBxgy{title status endsAt}"
            "... on DiscountAutomaticBasic{title status endsAt}}}}}")
    return [n["discount"] for n in r["data"]["discountNodes"]["nodes"] if n["discount"]]


def controles_api():
    meta = offre_en_base()
    remises = remises_en_base()
    if meta is None:
        yield "aucune offre annoncee, donc rien a contredire", True
        yield "aucune remise ne porte d'echeance orpheline", all(
            d.get("endsAt") is None for d in remises
        )
        return
    try:
        val = json.loads(meta["value"]) if meta["type"] in ("json", "json_string") else None
    except (ValueError, TypeError):
        val = None
    if not val or not val.get("fin"):
        yield "le metachamp porte une date de fin", False
        return
    fin_annoncee = val["fin"]
    yield "la date annoncee porte un decalage horaire", bool(
        re.search(r"[+-]\d{2}:\d{2}$", fin_annoncee)
    )
    # Shopify normalise les dates en UTC : la remise rend 21:59:00Z la ou le
    # metachamp porte 23:59:00+02:00. Comparer les chaines ferait echouer un
    # controle sur deux ecritures du MEME instant.
    fin = dt.datetime.fromisoformat(fin_annoncee)
    instants = []
    for d in remises:
        e = d.get("endsAt")
        if e:
            instants.append(dt.datetime.fromisoformat(e.replace("Z", "+00:00")))
    yield "au moins une remise porte cette echeance", any(
        abs((i - fin).total_seconds()) < 60 for i in instants
    )
    maintenant = dt.datetime.now(fin.tzinfo)
    yield "l'echeance annoncee n'est pas deja passee", fin > maintenant


def textes_bandeau(html):
    """Le texte de chaque message du bandeau, balises imbriquees comprises.

    Depuis la passe mobile du 01/10, le texte de l'offre vit dans deux spans
    (long et court). Lire seulement le texte colle a la balise rendait du vide,
    et la branche echeance passee etait verte sur du vide.
    """
    textes = []
    for m in re.split(r'class="ch-bandeau-msg[^"]*"', html)[1:]:
        m = re.split(r"</div>|<script", m, maxsplit=1)[0]
        m = m.split(">", 1)[1] if ">" in m else m
        textes.append(" ".join(re.sub(r"<[^>]+>", " ", m).split()))
    return textes


def controles_page(html, meta):
    # Seules les dates : ch-fiche-produit ferme sa fiche par data-ch-fin="fiche".
    minuteurs = re.findall(r'data-ch-fin="(\d{4}-\d{2}-\d{2}T[^"]+)"', html)
    bandeaux = textes_bandeau(html)
    if meta is None:
        yield "metachamp absent, aucun minuteur rendu", len(minuteurs) == 0
        yield "metachamp absent, le bandeau garde ses deux messages fixes", len(bandeaux) == 2
        return
    val = json.loads(meta["value"])
    fin = dt.datetime.fromisoformat(val["fin"])
    passee = fin <= dt.datetime.now(fin.tzinfo)
    if passee:
        yield "echeance passee, aucun minuteur rendu", len(minuteurs) == 0
        yield "echeance passee, le texte de l'offre a disparu du bandeau", not any(
            val.get("bandeau", "\0")[:24] in b for b in bandeaux
        )
        yield "echeance passee, aucune pastille d'offre", val.get("badge", "\0") not in html
    else:
        yield "un minuteur au moins est rendu", len(minuteurs) >= 1
        yield "toutes les dates rendues sont la meme", len(set(minuteurs)) <= 1
        yield "la date rendue est celle du metachamp", all(
            m[:16] == val["fin"][:16] for m in minuteurs
        )
        yield "le texte de l'offre est dans le bandeau", any(
            val.get("bandeau", "\0")[:24] in b for b in bandeaux
        )


def offre_a_afficher(cal, courante, maintenant):
    """Ce que le theme doit afficher : la fenetre du calendrier qui court,
    sinon l'offre posee a la main, sinon rien. Meme ordre que ch-offre-index."""
    from calendrier import fenetre_en_cours

    return fenetre_en_cours((cal or {}).get("fenetres"), maintenant) or courante or None


def exiger_theme(html, attendu):
    """Refuse une page servie par un autre theme que celui demande.

    preview_theme_id en URL ne suffit pas : sans cookie Shopify sert le theme
    en ligne, et le harnais serait vert ou rouge sur la mauvaise cible.
    """
    if attendu is None:
        return
    m = re.search(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)', html)
    servi = m.group(1) if m else None
    if servi != str(attendu):
        raise SystemExit(f"theme servi {servi}, attendu {attendu} : ne rien conclure de cette page")


def page(url, theme=None):
    bocal = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    bocal.addheaders = [("User-Agent", "Mozilla/5.0")]
    if theme:
        url += ("&" if "?" in url else "?") + f"preview_theme_id={theme}"
    with bocal.open(url, timeout=60) as r:
        if r.status != 200:
            raise SystemExit(f"HTTP {r.status} sur {url}, lire le code avant de conclure")
        html = r.read().decode("utf-8", "replace")
    if len(html) < 20000:
        raise SystemExit(
            f"{len(html)} octets seulement : page de verification ou throttle, pas un rendu. "
            "Ne rien conclure de ce contenu."
        )
    exiger_theme(html, theme)
    return html


if __name__ == "__main__":
    if not sys.argv[1:]:
        raise SystemExit(__doc__)
    from calendrier import controles as controles_calendrier, lire, remises_offre

    maintenant = dt.datetime.now().astimezone()
    cal = lire()
    if sys.argv[1] == "--api":
        if cal:
            resultats = list(controles_calendrier(cal, remises_offre(), maintenant))
        else:
            resultats = list(controles_api())
    else:
        theme = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else None
        meta = offre_en_base()
        attendue = offre_a_afficher(cal, json.loads(meta["value"]) if meta else None, maintenant)
        resultats = list(controles_page(
            page(sys.argv[1], theme), {"value": json.dumps(attendue)} if attendue else None))
    ko = 0
    for nom, ok in resultats:
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    raise SystemExit(1 if ko else 0)
