#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le contrat des images de sections, hors carrousel.

Usage : python3 verif_images.py
Sortie : une ligne par check, code 1 si au moins un echoue.

Les checks sont hors ligne, sauf celui du decouplage : il ne parle a la
boutique que si images_urls.json existe, c'est-a-dire seulement quand une
vague a commence a televerser. Avant, aucune bande ne peut porter de src.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
SOCLE = (RACINE / "sections" / "ch-fiche-socle.liquid").read_text(encoding="utf-8")
URLS = RACINE / "images_urls.json"

BOUTIQUE = "https://chateliers.com"
# Les trois types de bande que ch-fiche-socle.liquid rend avec une fente
# d'image. faq et signature n'en portent aucune.
TYPES_DE_SOCLE = ("colonnes", "texte_image", "image_texte")

Q_BANDES = """
{ products(first:50) { nodes { handle
    metafield(namespace:"fiche", key:"bandes") { value } } } }"""

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("le socle lit b.src avant l'indice de galerie")
def _lit_src():
    assert "b.src != blank" in SOCLE, "aucune lecture de b.src dans le socle"


@check("la branche de repli sur l'indice de galerie est entiere")
def _repli():
    """Le repli protege les 20 fiches en ligne tant qu'elles ne sont pas migrees.

    La version d'avant cherchait la sous-chaine `imgs[b.image]`, deja
    presente avant le patch : ce check portait le nom d'une garantie et ne
    pouvait pas echouer. Il verifie desormais que la branche `else` existe
    et qu'elle assigne bien les quatre variables du rendu.
    """
    assert "{% assign im = imgs[b.image] %}" in SOCLE, \
        "le socle ne lit plus le media de galerie, une fiche non migree perdrait ses images"
    i = SOCLE.index("{%- if b.src != blank -%}")
    bloc = SOCLE[i:SOCLE.index("{%- endif -%}", i)]
    assert "{%- else -%}" in bloc, "la lecture de b.src n'a pas de branche de repli"
    repli = bloc.split("{%- else -%}", 1)[1]
    for attendu in ("assign im_large = im | image_url: width: 2400",
                    "assign im_carre = im | image_url: width: 1200",
                    "assign im_alt = im.alt",
                    "assign im_dedie = false"):
        assert attendu in repli, f"le repli n'assigne plus : {attendu}"


@check("les largeurs demandees sont celles des fentes")
def _largeurs():
    w = sorted(set(re.findall(r"image_url: width: (\d+)", SOCLE)))
    assert w == ["1200", "2400"], f"largeurs trouvees : {w}, attendu 1200 et 2400"


@check("width et height poses sur les images dediees")
def _dimensions():
    assert 'width="1600" height="587"' in SOCLE, "bandeau sans width/height"
    assert 'width="1200" height="1200"' in SOCLE, "carre sans width/height"


@check("porter_bandes ecrit src et alt")
def _porte_src():
    src = (RACINE / "porter_bandes.py").read_text(encoding="utf-8")
    assert "images_urls.json" in src, "porter_bandes ne lit pas la table des URL"
    assert '"src"' in src, "porter_bandes n'ecrit pas la cle src"
    assert '"alt"' in src, "porter_bandes n'ecrit pas la cle alt"


def bandes_de_socle(bandes):
    """Les bandes qui portent une fente d'image dans ch-fiche-socle.liquid."""
    return [b for b in bandes if b.get("type") in TYPES_DE_SOCLE]


def est_migree(bandes):
    """Vrai si toutes les bandes a image de cette fiche portent un src dedie."""
    socle = bandes_de_socle(bandes)
    return bool(socle) and all(b.get("src") for b in socle)


def images_rendues(html):
    """URLs servies dans les fentes de section, dans l'ordre du document."""
    return re.findall(r'<img src="([^"]+)"[^>]*class="ch-so-(?:large|carre)"', html)


def images_hors_src(bandes, html):
    """Images de section rendues qui ne viennent d'aucun src de bande.

    Gate 10.3 de la spec : sur une fiche migree, plus aucune image de
    section ne doit venir d'une slide de carrousel. Le socle ne connait que
    deux sources : le src dedie du metachamp, ou `imgs[b.image]`, c'est-a-
    dire product.media. Une URL rendue dans une fente qui n'est aucun des
    src portes par le metachamp vient donc du repli, et la fiche n'a pas
    cesse de piocher dans sa galerie. La comparaison porte sur le chemin,
    le parametre ?v= de Shopify n'est pas stable.
    """
    attendus = {urlsplit(b["src"]).path for b in bandes_de_socle(bandes) if b.get("src")}
    return [u for u in images_rendues(html) if urlsplit(u).path not in attendus]


def page(handle):
    """Le HTML de la fiche en ligne."""
    req = urllib.request.Request(f"{BOUTIQUE}/products/{handle}",
                                 headers={"User-Agent": "verif-images"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


@check("aucune fiche migree ne sert encore une slide de carrousel")
def _decouplage():
    """Le seul gate qui dit qu'une fiche a reellement cesse de servir une
    slide de galerie, et c'est tout l'objet du chantier (spec 10.3).

    Sans images_urls.json, aucune image n'est televersee : porter_bandes ne
    pose `src` que depuis ce journal, donc aucune fiche ne peut etre migree
    et il n'y a rien a demander a la boutique. Des la premiere vague, le
    check lit les metachamps en ligne et la page rendue de chaque fiche
    migree.
    """
    if not URLS.exists():
        return
    r = gql(Q_BANDES)
    noeuds = ((r.get("data") or {}).get("products") or {}).get("nodes")
    assert noeuds is not None, f"lecture des metachamps impossible : {r}"
    fautes = []
    for n in noeuds:
        mf = n.get("metafield")
        if not mf:
            continue
        bandes = json.loads(mf["value"])
        if not est_migree(bandes):
            # Une vague arretee en cours de route laisse des fiches a moitie
            # pourvues : elles vivent encore du repli, c'est leur etat normal.
            continue
        fautes += [(n["handle"], u) for u in images_hors_src(bandes, page(n["handle"]))]
    assert not fautes, (f"{len(fautes)} image(s) de section encore servies depuis "
                        f"product.media sur une fiche migree : {fautes[:3]}")


def main():
    ko = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok   {nom}")
        except AssertionError as e:
            ko += 1
            print(f"  ECHEC {nom} : {e}")
        except Exception as e:
            # Un check qui ne peut pas se prononcer (reseau coupe, jeton
            # expire) est un check rate, pas une trace de pile.
            ko += 1
            print(f"  ECHEC {nom} : {type(e).__name__} : {e}")
    print(f"\n{len(CHECKS) - ko}/{len(CHECKS)}")
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
