#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la hierarchie Hn sur les sections ch-*, sans deplacer un pixel.

Mecanique, et elle tient a une contrainte du theme : le basculement
desktop/mobile est un `display:none` en media query, donc LES DEUX BRANCHES
SONT DANS LE DOM. Poser un h1 dans chacune en mettrait deux par page.

  - branche `ch-desk` : la balise passe de div a h1/h2/h3, le style inline est
    conserve, `margin:0` est ajoute. Rendu identique.
  - branche `ch-mob`  : le div reste un div et recoit role="heading"
    aria-level=N, avec le meme niveau que son jumeau desktop, apparie par le
    texte du titre. Lecteurs d'ecran servis, un seul h1 dans le DOM.

Usage :
    python3 build_headings.py --dry-run     # n'ecrit rien, montre le plan
    python3 build_headings.py               # patche les fichiers en place
"""
import argparse, re, sys
from pathlib import Path

from headings_map import (PORTE_H1, TAILLE_MIN, TAILLE_MIN_MOB, RATIO_H3,
                          HERO_ACCUEIL, H1_METAFIELD, H1_METAFIELD_SECTIONS)

SECTIONS = Path(__file__).parent / "sections"
OUVRANT = re.compile(r"<div\b[^>]*?font-family:\s*'Young Serif'[^>]*?>", re.S)
TAILLE = re.compile(r"font-size:\s*(\d+(?:\.\d+)?)px")


def fin_du_div(texte, debut):
    """Position de fin du </div> qui ferme le div ouvert a `debut`."""
    i, profondeur = debut, 0
    for m in re.finditer(r"<div\b|</div>", texte[debut:]):
        profondeur += 1 if m.group(0) == "<div" else -1
        if profondeur == 0:
            return debut + m.end()
    return None


def texte_nu(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|{%.*?%}|{{.*?}}", " ", html)).strip().lower()


def titres(branche, seuil=TAILLE_MIN):
    """Titres de la branche, dans l'ordre du document."""
    out = []
    for m in OUVRANT.finditer(branche):
        t = TAILLE.search(m.group(0))
        if not t or float(t.group(1)) < seuil:
            continue
        fin = fin_du_div(branche, m.start())
        if fin is None:
            continue
        out.append({"debut": m.start(), "fin": fin, "ouvrant": m.group(0),
                    "px": float(t.group(1)),
                    "texte": texte_nu(branche[m.end():fin - 6])[:80]})
    return out


def niveaux(items, porte_h1):
    """h1 au plus grand si la section en porte un, puis h2, h3 au ratio."""
    if not items:
        return
    reste = items[1:] if porte_h1 else items
    if porte_h1:
        items[0]["niveau"] = 1
    plafond = max((i["px"] for i in reste), default=0)
    for i in reste:
        i["niveau"] = 3 if plafond and i["px"] < plafond * RATIO_H3 else 2


def convertir(branche, items, mobile, ref=None):
    """Reecrit la branche de la fin vers le debut, pour garder les offsets."""
    n = 0
    for it in sorted(items, key=lambda x: x["debut"], reverse=True):
        niveau = it.get("niveau")
        if mobile:
            niveau = (ref or {}).get(it["texte"], niveau)
        if not niveau:
            continue
        if mobile:
            nouveau = it["ouvrant"][:-1] + f' role="heading" aria-level="{niveau}">'
            branche = branche[:it["debut"]] + nouveau + branche[it["debut"] + len(it["ouvrant"]):]
        else:
            style = re.search(r'style="([^"]*)"', it["ouvrant"])
            attrs = it["ouvrant"][4:-1]
            if style and "margin" not in style.group(1):
                attrs = attrs.replace(style.group(0), f'style="{style.group(1).rstrip()} margin: 0;"')
            corps = branche[it["debut"] + len(it["ouvrant"]):it["fin"] - 6]
            branche = (branche[:it["debut"]] + f"<h{niveau}{attrs}>" + corps
                       + f"</h{niveau}>" + branche[it["fin"]:])
        n += 1
    return branche, n


def patcher_hero(desk):
    """Le h1 de l'accueil enveloppe la ligne hero ET sa sous-ligne.

    La ligne 66px seule ne contient pas le mot-cle : c'est la sous-ligne qui le
    porte. Les deux entrent donc dans le meme h1. Le parent est un flex a gap
    22px, le h1 le reprend : rendu identique au pixel.
    """
    avant, apres = HERO_ACCUEIL["sous_ligne_avant"], HERO_ACCUEIL["sous_ligne_apres"]
    if avant not in desk:
        return desk, False
    desk = desk.replace(avant, apres, 1)
    # La ligne hero est le div Young Serif a 66px : on le cible par son style,
    # jamais par un rfind, qui attraperait le surtitre juste au-dessus.
    m = re.search(r"<div\b[^>]*?font-family:\s*'Young Serif'[^>]*?font-size:\s*66px[^>]*?>", desk)
    if not m:
        return desk, False
    debut = m.start()
    fin_ligne = fin_du_div(desk, debut)
    fin_sous = fin_du_div(desk, desk.find("<div", fin_ligne))
    if fin_ligne is None or fin_sous is None:
        return desk, False
    bloc = desk[debut:fin_sous]
    return desk[:debut] + f'<h1 style="{HERO_ACCUEIL["style_h1"]}">{bloc}</h1>' + desk[fin_sous:], True


def equilibre(texte):
    return len(re.findall(r"<div\b", texte)) == len(re.findall(r"</div>", texte))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    total, echecs = 0, []
    for f in sorted(SECTIONS.glob("ch-*.liquid")):
        src = f.read_text(encoding="utf-8")
        if "<h1" in src or 'aria-level' in src:
            print(f"  {f.name:34} deja patchee, ignoree")
            continue
        coupe = src.find('<div class="ch-mob">')
        mono = coupe < 0        # section a rendu unique, pas de bascule desk/mob
        desk, mob = (src, "") if mono else (src[:coupe], src[coupe:])
        porte = PORTE_H1.get(f.name, False)

        d_items = titres(desk)
        niveaux(d_items, porte)
        ref = {i["texte"]: i["niveau"] for i in d_items if i.get("niveau")}

        hero_ok = False
        if f.name == HERO_ACCUEIL["fichier"] and porte:
            for i in d_items:
                if i.get("niveau") == 1:
                    i["niveau"] = None      # laissee en div, enveloppee par patcher_hero
            ref = {i["texte"]: i["niveau"] for i in d_items if i.get("niveau")}

        desk, nd = convertir(desk, d_items, mobile=False)

        if f.name == HERO_ACCUEIL["fichier"] and porte:
            desk, hero_ok = patcher_hero(desk)

        if mono:
            nm = 0
        else:
            m_items = titres(mob, seuil=TAILLE_MIN_MOB)
            mob, nm = convertir(mob, m_items, mobile=True, ref=ref)
        if f.name == HERO_ACCUEIL["fichier"] and porte:
            mob = mob.replace(HERO_ACCUEIL["sous_ligne_avant"], HERO_ACCUEIL["sous_ligne_apres"], 1)

        out = desk + mob
        if f.name in H1_METAFIELD_SECTIONS and H1_METAFIELD not in out:
            out = re.sub(r"(<div class=\"ch-root\">)", H1_METAFIELD + r"\n\1", out, count=1)
            # Uniquement dans le titre de page : le fil d'ariane garde le titre
            # court, sinon il afficherait la phrase complete du h1.
            out = re.sub(r'(<h1\b[^>]*>)\{\{ collection\.title \| escape \}\}',
                         r"\g<1>{{ ch_h1 | escape }}", out)
            out = re.sub(r'(<div\b[^>]*aria-level="1"[^>]*>)\{\{ collection\.title \| escape \}\}',
                         r"\g<1>{{ ch_h1 | escape }}", out)

        n_h1 = len(re.findall(r"<h1\b", out))
        attendu = 1 if porte else 0
        if n_h1 != attendu:
            echecs.append(f"{f.name} : {n_h1} h1, attendu {attendu}")
        if not equilibre(out):
            echecs.append(f"{f.name} : divs desequilibres apres patch")

        total += nd + nm
        extra = " + hero enveloppe" if hero_ok else ""
        print(f"  {f.name:34} desk {nd:>2}  mob {nm:>2}  h1 {n_h1}{extra}")
        if not a.dry_run and not echecs:
            f.write_text(out, encoding="utf-8")

    print(f"\n{total} conversions")
    if echecs:
        print("\nECHECS, rien n'a ete ecrit :")
        for e in echecs:
            print("  " + e)
        return 1
    print("mode simulation, rien ecrit" if a.dry_run else "fichiers ecrits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
