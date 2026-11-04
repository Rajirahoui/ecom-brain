#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle le gabarit des descriptions de fiche, lues en ligne.

Mesure du 2026-11-04 : la section generique `ch-fiche-produit.liquid` ne rend
ni FAQ, ni bloc colis, ni aucun lien vers une fiche soeur (0 occurrence de
`/products/` dans la section). Seule `le-massif` echappe au constat : sa
section `ch-fiche.liquid` porte ses H2 et sa FAQ en dur. Les 37 autres fiches
doivent donc porter ces blocs dans leur propre description.

Quatre regles par fiche :
  - un bloc FAQ : un h2 « Questions frequentes » et au moins 4 h3 sous lui ;
  - au moins un lien interne vers une autre fiche (`/products/`) ;
  - un bloc contenu (« Ce que vous recevez » ou « Ce que c'est ») ;
  - 250 a 480 mots, et 2 a 6 gras.

Usage : python3 verif_fiches_texte.py          (controle)
        python3 verif_fiches_texte.py --detail  (une ligne par fiche)
        python3 verif_fiches_texte.py --test    (auto-controle, sans reseau)
"""
import json
import os
import re
import sys
import urllib.request

SUR_MESURE = {"le-massif"}          # sa section porte deja FAQ et H2 en dur
MOTS_MINI, MOTS_MAXI = 250, 480
GRAS_MINI, GRAS_MAXI = 2, 6
INTERDITS = [r"\bpeut (?:aider|favoriser|convenir)\b", r"\bg[eé]n[eé]ralement adapt",
             r"ce que nous ne savons pas", r"—"]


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


def descriptions_en_ligne():
    p = gql('{products(first:100,query:"status:active"){nodes{handle templateSuffix descriptionHtml}}}')
    return {x["handle"]: x for x in p["products"]["nodes"]}


def texte(h):
    return re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", h or "")).strip()


def mots(h):
    return len(texte(h).split())


def faq(h):
    """(h2 trouve, nombre de h3 qui suivent ce h2)."""
    m = re.search(r"(?is)<h2[^>]*>\s*questions? fr[eé]quentes?.*?</h2>(.*)$", h or "")
    if not m:
        return False, 0
    return True, len(re.findall(r"(?is)<h3[^>]*>", m.group(1)))


def liens_fiches(h):
    return re.findall(r'href="(/products/[^"#?]+)"', h or "")


def bloc_contenu(h):
    return bool(re.search(r"(?i)ce que vous recevez|ce que c'est|dans le colis", h or ""))


def gras(h):
    return len(re.findall(r"(?i)<(?:strong|b)>", h or ""))


def motifs_interdits(h):
    return [p for p in INTERDITS if re.search(p, texte(h), re.I)]


def controle(fiches):
    fails = []
    for handle, x in sorted(fiches.items()):
        if handle in SUR_MESURE:
            continue
        h = x["descriptionHtml"] or ""
        ok, n3 = faq(h)
        if not ok:
            fails.append((handle, "aucun h2 « Questions frequentes »"))
        elif n3 < 4:
            fails.append((handle, f"{n3} question(s) dans la FAQ, 4 attendues"))
        if not liens_fiches(h):
            fails.append((handle, "aucun lien vers une fiche soeur"))
        if not bloc_contenu(h):
            fails.append((handle, "aucun bloc contenu du colis"))
        m = mots(h)
        if not MOTS_MINI <= m <= MOTS_MAXI:
            fails.append((handle, f"{m} mots, attendu {MOTS_MINI} a {MOTS_MAXI}"))
        g = gras(h)
        if not GRAS_MINI <= g <= GRAS_MAXI:
            fails.append((handle, f"{g} gras, attendu {GRAS_MINI} a {GRAS_MAXI}"))
        for p in motifs_interdits(h):
            fails.append((handle, f"motif interdit : {p}"))
    return fails


def auto_controle():
    bonne = ("<p>Une accroche de trois lignes qui nomme les pieces visibles du produit, "
             + "avec son <strong>chiffre decisif</strong> et sa matiere reelle. " + "mot " * 240
             + "<strong>Un second gras</strong>.</p><h2>Ce que vous recevez</h2><ul><li>Un cadre</li></ul>"
             + '<p>Voir aussi le <a href="/products/autre-fiche">poteau de rechange en sisal</a>.</p>'
             + "<h2>Questions frequentes</h2><h3>q1</h3><p>r</p><h3>q2</h3><p>r</p>"
               "<h3>q3</h3><p>r</p><h3>q4</h3><p>r</p>")
    f = {"x": {"handle": "x", "descriptionHtml": bonne, "templateSuffix": "ch-produit"}}
    assert controle(f) == [], controle(f)
    sans_faq = bonne.replace("<h2>Questions frequentes</h2>", "<h2>Autre chose</h2>")
    assert any("Questions" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=sans_faq)}))
    trois_q = bonne.replace("<h3>q4</h3><p>r</p>", "")
    assert any("3 question" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=trois_q)}))
    sans_lien = bonne.replace('<a href="/products/autre-fiche">', "<span>")
    assert any("soeur" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=sans_lien)}))
    sans_colis = bonne.replace("<h2>Ce que vous recevez</h2>", "<h2>Bla</h2>")
    assert any("colis" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=sans_colis)}))
    court = bonne.replace("mot " * 240, "mot ")
    assert any("mots" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=court)}))
    tiret = bonne.replace("sa matiere reelle", "sa matiere — reelle")
    assert any("interdit" in p for _, p in controle({"x": dict(f["x"], descriptionHtml=tiret)}))
    assert controle({"le-massif": dict(f["x"], handle="le-massif", descriptionHtml="<p>rien</p>")}) == []
    print("auto-controle : 8/8")


def main():
    if "--test" in sys.argv:
        auto_controle()
        return 0
    fiches = descriptions_en_ligne()
    if "--detail" in sys.argv:
        for handle, x in sorted(fiches.items()):
            h = x["descriptionHtml"] or ""
            ok, n3 = faq(h)
            print(f"{handle[:46]:46} {mots(h):4d} mots faq={'oui' if ok else 'non'}/{n3} "
                  f"liens={len(liens_fiches(h))} colis={'oui' if bloc_contenu(h) else 'non'} gras={gras(h)}")
        return 0
    fails = controle(fiches)
    for h, p in fails:
        print(f"ECHEC {h} : {p}")
    n = len({h for h, _ in fails})
    print(f"{len(fiches)} fiches, {len(SUR_MESURE)} sur mesure exclue(s), "
          + ("PASS" if not fails else f"{n} fiches en echec, {len(fails)} manquements"))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
