"""Produit du jour du store tabouret de bar : après l'article du robot blog, un brouillon passe en ligne.

Ordre de Raji (2026-11-24) : chaque jour, juste après l'article, mettre en ligne UN brouillon dont le carrousel
est fait, après contrôle du SEO de sa fiche, dans sa collection (une seule), avec le maillage de cette collection
à jour. Aucun brouillon prêt : ne rien faire. Ordre choisi par Raji (option A) : la collection qui a le moins de
produits actifs d'abord, puis l'ordre du registre des carrousels.

Design : docs/superpowers/specs/2026-11-24-produit-du-jour-design.md
Recette : Niches/tabouret-de-bar/blog/Recette robot blog.md, étape 12.

Commandes (depuis la racine du vault, PYTHONIOENCODING=utf-8, SHOPIFY_ENV_FILE=~/.shopify-tabouret.env) :
  python -I _Scripts/tb_produit_du_jour.py etat                  -> produit du jour déjà fait ? collections à remailler
  python -I _Scripts/tb_produit_du_jour.py choisir               -> brouillons éligibles dans l'ordre, erreurs du 1er
  python -I _Scripts/tb_produit_du_jour.py controler <slug>      -> erreurs de contrôle SEO d'une fiche
  python -I _Scripts/tb_produit_du_jour.py publier <slug>        -> tags, actif, maillage, vérification, registre
  python -I _Scripts/tb_produit_du_jour.py mailler <collection>  -> rechaîne les liens de la collection (vitrine)
Codes de sortie : 0 ok, 1 erreur de contrôle ou refus, 3 maillage à refaire (vitrine bloquée).
"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parent / "Niches" / "tabouret-de-bar"
REGISTRE = NICHE / "blog" / "produits-du-jour.json"
PRODUCTION = NICHE / "assets" / "carrousels" / "_production-v2.md"
IMAGES_MIN = 12


# --- fonctions pures -----------------------------------------------------------

def ordre_registre(md: str) -> list[str]:
    """Slugs des lignes B<n> et N<n> du registre des carrousels v2, dans l'ordre du fichier."""
    return re.findall(r"^\|\s*[BN]\d+\s*\|\s*`([^`]+)`", md, re.M)


def eligibles(produits: list[dict], fiches: list[dict], menu: set[str], ordre: list[str]) -> list[dict]:
    """Brouillons prêts à publier, collection la plus vide d'abord, puis ordre du registre, puis slug."""
    from tb_collections_seo import porte_mot_cle
    statut = {p["handle"]: p for p in produits}
    actifs = Counter(f["tags"][0] for f in fiches if statut.get(f["handle"], {}).get("status") == "ACTIVE")
    rang = {s: i for i, s in enumerate(ordre)}
    out = []
    for f in fiches:
        p = statut.get(f["handle"])
        mere = f["tags"][0]
        if not p or p["status"] != "DRAFT" or p["mediaCount"]["count"] < IMAGES_MIN:
            continue
        if not str(f.get("carrousel", "")).endswith("-v2") or mere not in menu or not porte_mot_cle(f["titre"], mere):
            continue
        out.append({"slug": f["slug"], "handle": f["handle"], "titre": f["titre"], "collection": mere,
                    "actifs": actifs[mere]})
    return sorted(out, key=lambda e: (e["actifs"], rang.get(e["slug"], len(rang)), e["slug"]))


def deja_fait(registre: list[dict], jour: str) -> bool:
    """Une ligne à la date du jour, avec ou sans produit, vaut le passage du jour."""
    return any(r.get("date") == jour for r in registre)


def a_remailler(registre: list[dict]) -> list[str]:
    out = []
    for r in registre:
        if r.get("maillage") == "a_refaire" and r.get("collection") not in out:
            out.append(r["collection"])
    return out


def _grille(html: str) -> str:
    """Contenu de <div class="tb-coll-grille"> jusqu'à sa </div> fermante (les cartes contiennent des div)."""
    m = re.search(r'<div[^>]*class="tb-coll-grille"[^>]*>', html)
    if not m:
        return ""
    prof = 1
    for t in re.finditer(r"<div\b|</div>", html[m.end():]):
        prof += 1 if t.group(0) == "<div" else -1
        if prof == 0:
            return html[m.end():m.end() + t.start()]
    return html[m.end():]


def ordre_html(html: str) -> list[str]:
    """Handles des cartes produit de la grille, dans l'ordre affiché, sans doublon."""
    out = []
    for h in re.findall(r'class="pc" href="(?:/collections/[^/"]+)?/products/([a-z0-9-]+)', _grille(html)):
        if h not in out:
            out.append(h)
    return out


def pages_html(html: str) -> int:
    nav = re.search(r'class="tb-pagination".*?</nav>', html, re.S)
    return max([int(n) for n in re.findall(r"page=(\d+)", nav.group(0))] or [1]) if nav else 1
