#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare les deux branches de chaque fiche a SA maquette, produit par produit.

Le contrat n'est pas ecrit ici : il est extrait des artboards
`maquette-*/Main.dc.html` et `maquette-*/MobileFiche.dc.html`, qui restent la
source. Un chiffre qui bouge dans une maquette bouge donc dans le check.

Deux regles ne viennent pas des maquettes mais des decisions de Raji du
2026-09-02, et sont donc ecrites ici, datees :
  - le fil d'Ariane reste en desktop et disparait en mobile,
  - le bloc « Continuer la visite » est remplace par l'accordeon `ch-gamme`,
    qui doit porter au moins deux liens internes.

Usage :
    python3 verif_maquette.py --lint    contrat contre sections/*.liquid
    python3 verif_maquette.py --live    contrat contre les pages en ligne
    python3 verif_maquette.py           les deux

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
EN_LIGNE = set()


def branches(html):
    """Rend (desktop, mobile) d'une fiche, rendue ou en Liquid."""
    i = html.find('class="ch-mob"')
    if i < 0:
        return "", ""
    j = html.find('class="ch-desk"')
    fin = html.find('data-ch-fin="fiche"', i)
    mob = html[i:fin if fin > 0 else len(html)]
    return html[j:i] if j >= 0 else html[:i], mob


def contrat(maquette):
    """Lit la geometrie que les deux artboards imposent aux deux branches."""
    mob = (RACINE / maquette / "MobileFiche.dc.html").read_text(encoding="utf-8")
    desk = (RACINE / maquette / "Main.dc.html").read_text(encoding="utf-8")

    t_mob = re.search(r"serif; font-size: ([\d.]+)px; line-height: ([\d.]+); "
                      r"color: #2B1F14;?\"[^>]*>[^<]+</div>", mob)
    p_mob = re.search(r"align-items: baseline; gap: (\d+)px; flex-wrap: wrap;\">\s*"
                      r"<span style=\"[^\"]*font-size: ([\d.]+)px[^\"]*\">[\d\s]+,\d\d", mob)
    compteur = re.search(r"font-size: ([\d.]+)px; font-weight: 600; "
                         r"padding: (\d+px \d+px); border-radius: (\d+)px", mob)
    t_desk = re.search(r"<h1 style=\"[^\"]*font-size: ([\d.]+)px; line-height: ([\d.]+)", desk)
    p_desk = re.search(r"</h1>\s*<div style=\"[^\"]*gap: (\d+)px[^\"]*\">\s*"
                       r"<span style=\"[^\"]*font-size: ([\d.]+)px", desk)
    return {
        "mob": {"titre_px": t_mob.group(1), "titre_lh": t_mob.group(2),
                "prix_px": p_mob.group(2), "prix_gap": p_mob.group(1),
                "compteur": compteur.groups(), "stock": "En stock, livraison offerte" in mob,
                "vignettes": len(re.findall(r"width: 56px; height: 56px", mob)),
                "carre": True},
        "desk": {"titre_px": t_desk.group(1), "titre_lh": t_desk.group(2),
                 "prix_px": p_desk.group(2), "prix_gap": p_desk.group(1),
                 "compteur": None, "stock": "En stock, livraison offerte" in desk,
                 "vignettes": 0, "carre": False},
    }


def echecs(branche, c, ou, mobile):
    """Rend la liste des ecarts entre une branche et son contrat."""
    ko = []
    if mobile:
        # Le Massif pose son titre mobile avant role="heading", pas apres un
        # data-ch-bloc : les deux ecritures sont acceptees.
        t = re.search(r"data-ch-bloc=\"titre\" style=\"[^\"]*font-size: ([\d.]+)px; "
                      r"line-height: ([\d.]+)", branche) or \
            re.search(r"serif; font-size: ([\d.]+)px; line-height: ([\d.]+); "
                      r"color: #2B1F14;?\"[^>]*role=\"heading\"", branche)
    else:
        t = re.search(r"<h1[^>]*font-size: ([\d.]+)px; line-height: ([\d.]+)", branche)
    if not t:
        ko.append("titre introuvable")
    else:
        if t.group(1) != c["titre_px"]:
            ko.append(f"titre {t.group(1)}px, maquette {c['titre_px']}px")
        if t.group(2) != c["titre_lh"]:
            ko.append(f"interligne titre {t.group(2)}, maquette {c['titre_lh']}")

    p = re.search(r"align-items: baseline; gap: (\d+)px; flex-wrap: wrap;\">\s*"
                  r"<span style=\"[^\"]*font-size: ([\d.]+)px", branche)
    if not p:
        ko.append("bloc prix introuvable")
    else:
        if p.group(2) != c["prix_px"]:
            ko.append(f"prix {p.group(2)}px, maquette {c['prix_px']}px")
        if p.group(1) != c["prix_gap"]:
            ko.append(f"gouttiere du prix {p.group(1)}px, maquette {c['prix_gap']}px")

    # La ligne verte peut etre coupee par un {% if %} : on cherche le vert et le
    # mot, pas la phrase entiere, sinon le Liquid la fait echouer a tort.
    vert = re.search(r"color: #2B7A3F; font-weight: 600;\">(?:[^<]|\{%[^%]*%\})*En stock", branche)
    if c["stock"] and not vert:
        ko.append("la ligne verte En stock manque sous le prix")

    v = len(re.findall(r"width: 56px; height: 56px", branche))
    if v > c["vignettes"]:
        ko.append(f"{v} vignette(s) rendue(s), la maquette n'en porte aucune")

    if c["compteur"]:
        cpt = re.search(r"font-size: ([\d.]+)px; font-weight: 600; padding: (\d+px \d+px); "
                        r"border-radius: (\d+)px", branche)
        if cpt and tuple(cpt.groups()) != c["compteur"]:
            ko.append(f"compteur {cpt.groups()}, maquette {c['compteur']}")

    if c["carre"] and "aspect-ratio: 1 / 1" not in branche:
        ko.append("la galerie mobile n'est plus carree")

    # Decisions de Raji du 2026-09-02, hors maquette.
    fil = branche.count(">Accueil</a>")
    if mobile and fil:
        ko.append(f"{fil} fil(s) d'Ariane en mobile, il doit disparaitre")
    if not mobile and fil == 0:
        ko.append("le fil d'Ariane a disparu du desktop, il doit y rester")

    gamme = "ch-gamme" in branche or "Le reste de la gamme" in branche
    if not gamme:
        ko.append("l'accordeon de maillage « Le reste de la gamme » manque")
    return [f"{ou} : {x}" for x in ko]


def liens_internes(page):
    """Compte les liens internes du corps de fiche, hors entete et pied."""
    deb = page.find('id="shopify-section-template--')
    fin = page.rfind('id="shopify-section-sections--')
    corps = page[deb:fin] if deb >= 0 < fin else page
    return {u for u in re.findall(r'href="(/[^"#?]*)"', corps) if u != "/"}


def paires():
    """Rend (maquette, handle) pour chaque fiche, titre de maquette a l'appui."""
    sys.path.insert(0, str(RACINE))
    from shopify import gql
    d = gql("{ products(first:50){ nodes{ handle title onlineStoreUrl } } }")
    noeuds = d["data"]["products"]["nodes"]
    par_titre = {n["title"]: n["handle"] for n in noeuds}
    # ACTIVE ne veut pas dire en ligne : seule onlineStoreUrl le dit.
    EN_LIGNE.update(n["handle"] for n in noeuds if n["onlineStoreUrl"])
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
        out.append((m.name, par_titre.get(t.group(1).strip()) if t else None))
    return out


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
            desk, mob = branches((RACINE / "sections" / fichier).read_text(encoding="utf-8"))
            ecarts += echecs(desk, c["desk"], f"section {fichier} desk", False)
            ecarts += echecs(mob, c["mob"], f"section {fichier} mob", True)
        hors = mode in ("--live", "--tout") and handle not in EN_LIGNE
        if mode in ("--live", "--tout") and not hors:
            req = urllib.request.Request(f"{BOUTIQUE}/products/{handle}",
                                         headers={"User-Agent": "Mozilla/5.0"})
            page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            if len(page) < 60000:
                ecarts.append(f"live : page tronquee ({len(page)} octets), Shopify freine")
            else:
                desk, mob = branches(page)
                ecarts += echecs(desk, c["desk"], "live desk", False)
                ecarts += echecs(mob, c["mob"], "live mob", True)
                liens = liens_internes(page)
                if len(liens) < 2:
                    ecarts.append(f"live : {len(liens)} lien(s) interne(s), minimum 2 (cerveau 01)")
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
