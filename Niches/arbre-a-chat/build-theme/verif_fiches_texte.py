#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle ce que la description de fiche doit porter, et rien de plus.

Revue du 2026-11-04, deux constats qui ont refait ce harnais :

  C1. Un bloc ajoute annoncait « la sangle murale » dans le colis de 8 fiches.
      Le mot n'est dans aucun metachamp et dans aucune description d'origine :
      il n'appartient qu'au Massif. Description fausse, donc veto HALAL.
      -> `claims_non_sources` refuse tout mot de colis qui n'est pas source.

  C2. Les 37 fiches generiques portent DEJA une FAQ : la section
      `ch-fiche-socle.liquid` rend une bande `faq` lue dans le metachamp
      `fiche.bandes`, et celle du 184 cm repond « Qu'est-ce qui arrive dans le
      carton ? Toutes les pieces a plat, la visserie et la notice. » Exiger une
      FAQ et un bloc colis dans la description posait donc une seconde FAQ et
      une seconde liste de colis sur la meme page, avec une contradiction.
      -> la description ne porte plus que ce qui manque vraiment a la page :
         un lien vers sa collection et un lien vers une fiche soeur.

La regle des deux liens vient de `Mots_Cles_SEO_GEO` § 6 : un lien vers la
collection la plus profonde qui contient le produit, un lien vers une autre
fiche. La section generique n'en rend aucun des deux (0 occurrence de
`/products/` dans ses 46 777 caracteres).

Usage : python3 verif_fiches_texte.py          (controle)
        python3 verif_fiches_texte.py --detail  (une ligne par fiche)
        python3 verif_fiches_texte.py --test    (auto-controle, sans reseau)
"""
import json
import os
import re
import sys
import urllib.request

SUR_MESURE = {"le-massif"}          # sa section porte ses liens et sa FAQ en dur
FICHES_ATTENDUES = 38               # un lot qui rétrécit en silence est un harnais qui ment
GRAS_MAXI = 6
MOTIFS_INTERDITS = [r"—", r"ce que nous ne savons pas"]
# Mots qui annoncent un objet dans le colis : chacun doit etre source sur SA fiche.
CLAIMS = ["sangle", "clé de serrage", "cle de serrage", "notice", "visserie",
          "chevilles", "outils", "ventouses", "crochets"]


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


MARQUEUR = "<!-- blocs 2026-11-04 -->"

REQUETE = """{ products(first:100, query:"status:active") { nodes {
  handle templateSuffix descriptionHtml
  collections(first:8){nodes{handle}}
  dim:metafield(namespace:"specs",key:"dimensions"){value}
  mat:metafield(namespace:"specs",key:"matieres"){value}
  mon:metafield(namespace:"specs",key:"montage"){value}
  off:metafield(namespace:"fiche",key:"offerts"){value}
  ban:metafield(namespace:"fiche",key:"bandes"){value} } } }"""


def fiches_en_ligne():
    return {x["handle"]: x for x in gql(REQUETE)["products"]["nodes"]}


def texte(h):
    return re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", h or "")).strip()


def ajoute(x):
    """La partie ajoutee par cette passe, ou "" s'il n'y en a pas."""
    d = x["descriptionHtml"] or ""
    return d.split(MARQUEUR)[1] if MARQUEUR in d else ""


def source(x):
    """Tout ce qui fait foi sur cette fiche : description d'origine et metachamps."""
    d = (x["descriptionHtml"] or "").split(MARQUEUR)[0]
    bouts = [d] + [((x.get(k) or {}).get("value") or "") if x.get(k) else ""
                   for k in ("dim", "mat", "mon", "off", "ban")]
    return texte(" ".join(bouts)).lower()


def claims_non_sources(x):
    """Les mots de colis presents dans l'ajout et absents des sources de la fiche."""
    a = texte(ajoute(x)).lower()
    s = source(x)
    return [m for m in CLAIMS if m in a and m not in s]


def liens_fiches(h):
    return sorted(set(re.findall(r'href="(/products/[^"#?]+)"', h or "")))


def liens_collections(h):
    return sorted(set(re.findall(r'href="(/collections/[^"#?]+)"', h or "")))


def gras(h):
    return len(re.findall(r"(?i)<(?:strong|b)>", h or ""))


def a_une_bande_faq(x):
    v = (x.get("ban") or {}).get("value") if x.get("ban") else None
    return bool(v) and '"faq"' in v


def controle(fiches, compte=False):
    fails = []
    if compte and len(fiches) != FICHES_ATTENDUES:
        fails.append(("(lot)", f"{len(fiches)} fiches actives, {FICHES_ATTENDUES} attendues : "
                               "une app a pu repasser un produit en DRAFT"))
    for handle, x in sorted(fiches.items()):
        if handle in SUR_MESURE:
            continue
        d = x["descriptionHtml"] or ""
        lp = liens_fiches(d)
        lc = liens_collections(d)
        if len(lp) != 1:
            fails.append((handle, f"{len(lp)} lien(s) vers une fiche soeur, 1 attendu"))
        elif lp[0].endswith("/" + handle):
            fails.append((handle, "le lien soeur pointe sur la fiche elle-meme"))
        if len(lc) != 1:
            fails.append((handle, f"{len(lc)} lien(s) vers une collection, 1 attendu"))
        else:
            propres = {c["handle"] for c in x["collections"]["nodes"]}
            vise = lc[0].rsplit("/", 1)[-1]
            if vise not in propres:
                fails.append((handle, f"lien vers /collections/{vise}, qui ne contient pas ce produit"))
        for m in claims_non_sources(x):
            fails.append((handle, f"annonce « {m} » absente des sources de cette fiche"))
        if a_une_bande_faq(x) and re.search(r"(?is)<h2[^>]*>\s*questions? fr[eé]quentes?", d):
            fails.append((handle, "FAQ en double : bande faq du theme + FAQ dans la description"))
        g = gras(d)
        if g > GRAS_MAXI:
            fails.append((handle, f"{g} gras, plafond {GRAS_MAXI}"))
        for p in MOTIFS_INTERDITS:
            if re.search(p, texte(d), re.I):
                fails.append((handle, f"motif interdit : {p}"))
    return fails


def auto_controle():
    def fiche(**kw):
        base = {"handle": "x", "templateSuffix": "ch-produit",
                "collections": {"nodes": [{"handle": "arbres-a-chat"}]},
                "dim": {"value": "Hauteur : 184 cm. Visserie fournie."},
                "mat": None, "mon": None, "off": None, "ban": {"value": '[{"type":"faq"}]'},
                "descriptionHtml": '<p>Un arbre.</p>' + MARQUEUR
                + '<p>Dans la collection <a href="/collections/arbres-a-chat">arbres à chat</a>, '
                  'voyez aussi le <a href="/products/autre">petit arbre compact</a>.</p>'}
        base.update(kw)
        return base
    assert controle({"x": fiche()}) == [], controle({"x": fiche()})

    # C1 : une annonce de colis absente des sources de la fiche
    sangle = fiche(descriptionHtml=fiche()["descriptionHtml"] + "<ul><li>La visserie et la sangle murale</li></ul>")
    assert any("sangle" in p for _, p in controle({"x": sangle})), controle({"x": sangle})
    # la meme annonce passe si elle est sourcee
    sourcee = dict(sangle, off={"value": "guide, visserie, sangle murale"})
    assert controle({"x": sourcee}) == [], controle({"x": sourcee})
    # C2 : FAQ dans la description alors que le theme rend une bande faq
    double = fiche(descriptionHtml=fiche()["descriptionHtml"] + "<h2>Questions fréquentes</h2><h3>q</h3>")
    assert any("double" in p for _, p in controle({"x": double}))
    # la meme FAQ passe sur une fiche sans bande
    sans_bande = dict(double, ban=None)
    assert controle({"x": sans_bande}) == [], controle({"x": sans_bande})
    # liens
    sans_soeur = fiche(descriptionHtml=fiche()["descriptionHtml"].replace('/products/autre', '#'))
    assert any("fiche soeur" in p for _, p in controle({"x": sans_soeur}))
    auto = fiche(handle="autre")
    assert any("elle-meme" in p for _, p in controle({"autre": auto}))
    hors = fiche(descriptionHtml=fiche()["descriptionHtml"].replace("/collections/arbres-a-chat", "/collections/griffoirs"))
    assert any("ne contient pas" in p for _, p in controle({"x": hors}))
    tiret = fiche(descriptionHtml=fiche()["descriptionHtml"] + "<p>un — tiret</p>")
    assert any("interdit" in p for _, p in controle({"x": tiret}))
    assert controle({"le-massif": fiche(handle="le-massif", descriptionHtml="<p>rien</p>")}) == []
    # I11 : le lot qui retrecit
    assert any("attendues" in p for _, p in controle({"x": fiche()}, compte=True))
    print("auto-controle : 11/11")


def main():
    if "--test" in sys.argv:
        auto_controle()
        return 0
    fiches = fiches_en_ligne()
    if "--detail" in sys.argv:
        for handle, x in sorted(fiches.items()):
            d = x["descriptionHtml"] or ""
            print(f"{handle[:44]:44} mots={len(texte(d).split()):4d} "
                  f"fiche={len(liens_fiches(d))} coll={len(liens_collections(d))} "
                  f"gras={gras(d)} bande_faq={'oui' if a_une_bande_faq(x) else 'non'} "
                  f"claims={claims_non_sources(x) or '-'}")
        return 0
    fails = controle(fiches, compte=True)
    for h, p in fails:
        print(f"ECHEC {h} : {p}")
    n = len({h for h, _ in fails})
    print(f"{len(fiches)} fiches, {len(SUR_MESURE)} sur mesure exclue(s), "
          + ("PASS" if not fails else f"{n} fiches en echec, {len(fails)} manquements"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
