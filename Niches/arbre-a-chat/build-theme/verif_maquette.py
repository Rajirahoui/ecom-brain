#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare la branche mobile de chaque fiche a SA maquette, produit par produit.

Le contrat n'est pas ecrit ici : il est extrait des artboards
`maquette-*/MobileFiche.dc.html`, qui restent la source. Un chiffre qui bouge
dans une maquette bouge donc dans le check, jamais l'inverse.

Usage :
    python3 verif_mobile.py --lint    contrat contre sections/*.liquid
    python3 verif_mobile.py --live    contrat contre les pages en ligne
    python3 verif_mobile.py           les deux

Sortie 0 si tout passe, 1 sinon.
"""
import re
import sys
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
BOUTIQUE = "https://chateliers.com"

# Le Massif porte sa propre section, son titre de maquette ne colle pas au
# titre du produit : la seule paire qui se nomme a la main.
SECTION_PAR_HANDLE = {"le-massif": "ch-fiche.liquid"}
SECTION_DEFAUT = "ch-fiche-produit.liquid"
MAQUETTE_FORCEE = {"maquette-v6": "le-massif"}


def _mobile(html):
    """Rend la branche mobile d'une fiche, rendue ou en Liquid."""
    i = html.find('class="ch-mob"')
    if i < 0:
        return ""
    fin = html.find('data-ch-fin="fiche"', i)
    return html[i:fin if fin > 0 else len(html)]


def contrat(maquette):
    """Lit la geometrie que la maquette impose a la branche mobile."""
    s = (RACINE / maquette / "MobileFiche.dc.html").read_text(encoding="utf-8")
    titre = re.search(r"serif; font-size: ([\d.]+)px; line-height: ([\d.]+); "
                      r"color: #2B1F14;?\"[^>]*>[^<]+</div>", s)
    prix = re.search(r"align-items: baseline; gap: (\d+)px; flex-wrap: wrap;\">\s*"
                     r"<span style=\"[^\"]*font-size: ([\d.]+)px[^\"]*\">[\d\s]+,\d\d", s)
    compteur = re.search(r"font-size: ([\d.]+)px; font-weight: 600; "
                         r"padding: (\d+px \d+px); border-radius: (\d+)px", s)
    return {
        "titre_px": titre.group(1), "titre_lh": titre.group(2),
        "prix_px": prix.group(2), "prix_gap": prix.group(1),
        "compteur": compteur.groups(),
        "stock": "En stock, livraison offerte" in s,
        "vignettes": len(re.findall(r"width: 56px; height: 56px", s)),
    }


def echecs(mob, c, ou):
    """Rend la liste des ecarts entre une branche mobile et son contrat."""
    ko = []
    t = re.search(r"data-ch-bloc=\"titre\" style=\"[^\"]*font-size: ([\d.]+)px; "
                  r"line-height: ([\d.]+)", mob) or \
        re.search(r"serif; font-size: ([\d.]+)px; line-height: ([\d.]+); color: #2B1F14;?\"[^>]*"
                  r"role=\"heading\"", mob)
    if not t:
        ko.append("titre mobile introuvable")
    else:
        if t.group(1) != c["titre_px"]:
            ko.append(f"titre {t.group(1)}px, maquette {c['titre_px']}px")
        if t.group(2) != c["titre_lh"]:
            ko.append(f"interligne titre {t.group(2)}, maquette {c['titre_lh']}")

    p = re.search(r"align-items: baseline; gap: (\d+)px; flex-wrap: wrap;\">\s*"
                  r"<span style=\"[^\"]*font-size: ([\d.]+)px", mob)
    if not p:
        ko.append("bloc prix mobile introuvable")
    else:
        if p.group(2) != c["prix_px"]:
            ko.append(f"prix {p.group(2)}px, maquette {c['prix_px']}px")
        if p.group(1) != c["prix_gap"]:
            ko.append(f"gouttiere du prix {p.group(1)}px, maquette {c['prix_gap']}px")

    # La ligne peut etre coupee par un {% if %} : on cherche le vert et le mot,
    # pas la phrase entiere, sinon le Liquid la fait echouer a tort.
    vert = re.search(r"color: #2B7A3F; font-weight: 600;\">(?:[^<]|\{%[^%]*%\})*"
                     r"En stock", mob)
    if c["stock"] and not vert:
        ko.append("la ligne verte En stock manque sous le prix")

    v = len(re.findall(r"width: 56px; height: 56px", mob))
    if v > c["vignettes"]:
        ko.append(f"{v} vignette(s) rendue(s), la maquette n'en porte aucune")

    cpt = re.search(r"font-size: ([\d.]+)px; font-weight: 600; padding: (\d+px \d+px); "
                    r"border-radius: (\d+)px", mob)
    if cpt and tuple(cpt.groups()) != c["compteur"]:
        ko.append(f"compteur {cpt.groups()}, maquette {c['compteur']}")

    if "aspect-ratio: 1 / 1" not in mob:
        ko.append("la galerie mobile n'est plus carree")
    return [f"{ou} : {x}" for x in ko]


def paires():
    """Rend (maquette, handle) pour chaque fiche, titre de maquette a l'appui."""
    sys.path.insert(0, str(RACINE))
    from shopify import gql
    d = gql("{ products(first:50){ nodes{ handle title onlineStoreUrl } } }")
    noeuds = d["data"]["products"]["nodes"]
    par_titre = {n["title"]: n["handle"] for n in noeuds}
    # ACTIVE ne veut pas dire en ligne : seule onlineStoreUrl le dit.
    globals()["EN_LIGNE"] = {n["handle"] for n in noeuds if n["onlineStoreUrl"]}
    out = []
    for m in sorted(RACINE.glob("maquette-*")):
        f = m / "MobileFiche.dc.html"
        if not f.exists() or m.name == "maquette-src":
            continue
        if m.name in MAQUETTE_FORCEE:
            out.append((m.name, MAQUETTE_FORCEE[m.name]))
            continue
        t = re.search(r"serif; font-size: 27px; line-height: 1\.12; color: #2B1F14;?\"[^>]*>"
                      r"([^<]+)<", f.read_text(encoding="utf-8"))
        h = par_titre.get(t.group(1).strip()) if t else None
        out.append((m.name, h))
    return out


EN_LIGNE = set()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--tout"
    duo = paires()
    ko = 0
    for maquette, handle in duo:
        if handle is None:
            print(f"  ECHEC {maquette} : aucun produit ne porte ce titre")
            ko += 1
            continue
        c = contrat(maquette)
        ecarts = []
        if mode in ("--lint", "--tout"):
            fichier = SECTION_PAR_HANDLE.get(handle, SECTION_DEFAUT)
            src = (RACINE / "sections" / fichier).read_text(encoding="utf-8")
            ecarts += echecs(_mobile(src), c, f"section {fichier}")
        hors = mode in ("--live", "--tout") and handle not in EN_LIGNE
        if mode in ("--live", "--tout") and not hors:
            url = f"{BOUTIQUE}/products/{handle}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            if len(page) < 60000:
                ecarts.append(f"live : page tronquee ({len(page)} octets), Shopify freine")
            else:
                ecarts += echecs(_mobile(page), c, "live")
            time.sleep(0.6)
        if ecarts:
            ko += 1
            print(f"  ECHEC {handle} ({maquette})")
            for e in ecarts:
                print(f"         {e}")
        elif hors:
            print(f"  ok    {handle} ({maquette}) : section conforme, produit hors canal boutique")
        else:
            print(f"  ok    {handle} ({maquette})")
    print(f"\n{len(duo) - ko}/{len(duo)} fiches conformes a leur maquette")
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
