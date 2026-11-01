"""Produit le PDF du guide « Les 7 premiers jours » et refuse de rendre la main s'il cloche.

Chaîne : gate de copy -> images recompressées en JPEG -> HTML -> impression par CDP -> contrôle.
Trois refus bloquants, chacun pour une raison vécue ailleurs :
  - le gate de copy, parce qu'une phrase interdite dans un PDF déjà parti ne se corrige plus ;
  - 12 pages, parce qu'un gabarit qui déborde ajoute une page sans rien dire ;
  - 4 Mo, parce que l'export Canva du guide Chateliers pesait 12,7 Mo et ne passait pas en 4G.

Usage : python3 ebook/produire.py
"""
import io
import json
import sys
import tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
BUILD = ICI.parent
NICHE = BUILD.parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(NICHE.parents[1] / "_Scripts"))

import cdp_headless  # noqa: E402
import contenu  # noqa: E402
import gate_ebook  # noqa: E402
import images  # noqa: E402
import rendu  # noqa: E402

SORTIE = BUILD / "assets" / "guide-7-premiers-jours.pdf"
TRAVAIL = BUILD / "assets" / "_ebook"
PAGES_ATTENDUES = 12
POIDS_MAX = 4 * 1024 * 1024
QUALITE = 85
LARGEUR_MAX = 1400  # au dela, c'est du poids que l'impression A4 ne rend pas


def table_images():
    """cle de scène -> fichier attendu. images.SCENES est la seule source du nommage."""
    return {s["cle"]: images.SORTIE / s["fichier"] for s in images.SCENES}


def alleger(source, cible):
    """Recompresse en JPEG. Ne redimensionne que vers le bas : sips remonte les petites."""
    from PIL import Image

    with Image.open(source) as im:
        im = im.convert("RGB")
        if im.width > LARGEUR_MAX:
            im = im.resize((LARGEUR_MAX, round(im.height * LARGEUR_MAX / im.width)), Image.LANCZOS)
        tampon = io.BytesIO()
        im.save(tampon, "JPEG", quality=QUALITE, optimize=True, progressive=True)
    cible.write_bytes(tampon.getvalue())
    return cible


def mesurer_debordements(page_html):
    """Numéros de page dont le contenu dépasse la hauteur A4, et de combien.

    La limite est le HAUT DU PIED, pas la hauteur de page : le pied est en
    `position: absolute`, donc un bloc peut le recouvrir sans déborder la page et
    sans que `overflow: hidden` ne coupe quoi que ce soit. Mesuré contre la page
    seule, ce cas rendait zéro.
    """
    chrome = cdp_headless.Chrome(port=9336, profile=tempfile.mkdtemp(prefix="cdp-mesure-"))
    try:
        chrome.goto(Path(page_html).as_uri(), wait=2.5)
        chrome.js("document.fonts.ready")
        mesures = chrome.js(
            "JSON.stringify([...document.querySelectorAll('.page')].map((s, i) => {"
            "  const f = s.querySelector('footer');"
            "  const limite = f ? f.getBoundingClientRect().top"
            "                   : s.getBoundingClientRect().bottom;"
            "  let bas = 0;"
            "  for (const el of s.children) {"
            "    if (el === f) continue;"
            "    bas = Math.max(bas, el.getBoundingClientRect().bottom);"
            "  }"
            "  return [i + 1, Math.round(bas - limite)];"
            "}))")
    finally:
        chrome.close()
    return [(n, trop) for n, trop in json.loads(mesures) if trop > 1]


def controler(pdf):
    """Rend la liste des refus sur le PDF produit. Vide = il peut partir."""
    import fitz

    pdf = Path(pdf)
    if not pdf.exists():
        return [f"PDF absent : {pdf}"]
    refus = []
    poids = pdf.stat().st_size
    if poids > POIDS_MAX:
        refus.append(f"{poids / 1024 / 1024:.1f} Mo, au dessus des {POIDS_MAX // 1024 // 1024} Mo")
    with fitz.open(pdf) as doc:
        if doc.page_count != PAGES_ATTENDUES:
            refus.append(f"{doc.page_count} pages au lieu de {PAGES_ATTENDUES} pages")
        # Le gate amont lit les donnees ; le rendu a sa propre copy (intertitres, mention
        # legale de la page 12) que personne n'avait jamais relue. Seul le PDF dit ce qui part.
        for n, page in enumerate(doc, 1):
            texte = page.get_text()
            plat = gate_ebook.normaliser(texte)
            if "\u2014" in texte:
                refus.append(f"page {n} : tiret cadratin dans le PDF")
            for mot in gate_ebook.MOTS_BANNIS:
                if gate_ebook.normaliser(mot) in plat:
                    refus.append(f"page {n} : mot banni « {mot} » dans le PDF")
            for mot in gate_ebook.PIVOT_INTERDIT:
                if gate_ebook.normaliser(mot) in plat:
                    refus.append(f"page {n} : pivot du 20/10, « {mot} » dans le PDF")
    return refus


def main(hors_ligne=False):
    mauvais = gate_ebook.controler(contenu.PAGES, hors_ligne=hors_ligne)
    if mauvais:
        raise SystemExit("gate de copy : " + " | ".join(mauvais))

    TRAVAIL.mkdir(parents=True, exist_ok=True)
    legeres, absentes = {}, []
    for cle, source in table_images().items():
        if not source.exists():
            absentes.append(cle)
            continue
        legeres[cle] = alleger(source, TRAVAIL / f"{cle}.jpg")
    if absentes:
        raise SystemExit(
            "images absentes : " + ", ".join(absentes) + ". Le PDF ferait quand meme 12 pages "
            "et moins de 4 Mo, avec un pave gris a leur place. Relancer "
            "`python3 ebook/images.py " + " ".join(absentes) + "` avant de reconstruire.")

    page = TRAVAIL / "guide.html"
    page.write_text(rendu.html(contenu.PAGES, legeres), encoding="utf-8")

    trop = mesurer_debordements(page)
    if trop:
        raise SystemExit("pages qui débordent sous le pied : "
                         + ", ".join(f"page {n} de {px} px" for n, px in trop))

    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    cdp_headless.imprimer_pdf(page.as_uri(), SORTIE)

    refus = controler(SORTIE)
    if refus:
        raise SystemExit("PDF refuse : " + " | ".join(refus))
    print(f"{SORTIE}  {SORTIE.stat().st_size / 1024 / 1024:.2f} Mo  {PAGES_ATTENDUES} pages")
    return SORTIE


if __name__ == "__main__":
    main(hors_ligne="--hors-ligne" in sys.argv)
