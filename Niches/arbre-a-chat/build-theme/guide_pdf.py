#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepare le guide « Les 7 premiers jours » pour l'envoi avec la commande.

L'export Canva du 13/09 (racine du vault) ne peut pas partir tel quel :

- 12,7 Mo, dont 11,4 Mo de neuf PNG : trop lourd pour un telechargement en 4G ;
- page 12, quatre liens « Pour aller plus loin » soulignes mais sans cible ;
- page 11, deux libelles colles (« Ce qu'il prefereLe prochain petit ajustement »)
  et l'encadre « Vous avez plusieurs chats ? » decale de 10 pt hors des marges,
  son texte sans le retrait des autres encadres (reference : page 3).

Le script ne touche jamais a l'original. Il ecrit une copie dans `assets/`, puis
la relit et refuse de rendre la main si une des corrections n'y est pas.

Les memes corrections restent a reporter dans Canva : un nouvel export les perd.

Usage : python3 guide_pdf.py
"""
import re
import sys
from pathlib import Path

import fitz

ICI = Path(__file__).resolve().parent
SOURCE = ICI.parents[2] / "Les 7 Premiers Jours.pdf"
SORTIE = ICI.parent / "assets" / "guide-7-premiers-jours.pdf"

ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIAL_GRAS = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

ENCRE = (0x2B / 255, 0x1F / 255, 0x14 / 255)
FOND_PAGE = (0.9922, 0.9843, 0.9686)
FOND_ENCADRE = (0.9294, 0.8941, 0.8275)

# Marges du gabarit et retrait du texte dans un encadre, releves page 3.
MARGE_G, MARGE_D, RETRAIT = 49.5, 546.3, 66.0

# Page 12 : libelle affiche -> page de la source, chacune relevee en 200 le 03/10.
LIENS = {
    "Cats Protection · Comprendre le griffage":
        "https://www.cats.org.uk/help-and-advice/cat-behaviour/scratching",
    "FelineVMA · Encourager sans punir":
        "https://catvets.com/resource/training-techniques-for-addressing-undesirable-behaviors/",
    "International Cat Care · Adapter la maison":
        "https://icatcare.org/articles/making-your-home-cat-friendly",
    "Cats Protection · Reconnaître la douleur":
        "https://www.cats.org.uk/help-and-advice/health/signs-of-pain",
}

LIBELLES = ("Ce qu’il préfère", "Le prochain petit ajustement")
ENCADRE_TITRE = "Vous avez plusieurs chats ?"
ENCADRE_CORPS = (
    "Prévoyez plusieurs coins de repos et griffoirs séparés. Un seul arbre ne",
    "doit pas être leur unique option.",
)
QUALITE_JPEG = 85
POIDS_MAX = 4 * 1024 * 1024


def span(page, debut):
    """Le premier span dont le texte commence par `debut`."""
    for bloc in page.get_text("dict")["blocks"]:
        for ligne in bloc.get("lines", []):
            for s in ligne["spans"]:
                if s["text"].startswith(debut):
                    return s
    sys.exit(f"Introuvable page {page.number + 1} : {debut!r}")


def encadre(page):
    """Le rectangle beige de l'encadre, tel que Canva l'a pose."""
    for d in page.get_drawings():
        f, r = d.get("fill"), d["rect"]
        if f and all(abs(a - b) < 0.002 for a, b in zip(f, FOND_ENCADRE)) and r.height > 30:
            return r
    sys.exit("Encadre beige introuvable page 11")


def corriger_page_11(page):
    libelles = span(page, LIBELLES[0])
    titre = span(page, ENCADRE_TITRE)
    corps = [span(page, c[:20]) for c in ENCADRE_CORPS]
    boite = encadre(page)

    # Le texte seul part : ni les filets ni le fond ne sont touches.
    for s in (libelles, titre, *corps):
        page.add_redact_annot(fitz.Rect(s["bbox"]), fill=False, cross_out=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                          graphics=fitz.PDF_REDACT_LINE_ART_NONE)

    def ecrire(x, y, texte, gras, taille):
        page.insert_text((x, y), texte, fontsize=taille, color=ENCRE,
                         fontname="ArialGras" if gras else "ArialCorps",
                         fontfile=ARIAL_GRAS if gras else ARIAL)

    # Deux libelles, deux colonnes au-dessus du meme filet.
    y = libelles["origin"][1]
    ecrire(MARGE_G, y, LIBELLES[0], True, libelles["size"])
    ecrire((MARGE_G + MARGE_D) / 2, y, LIBELLES[1], True, libelles["size"])

    # L'encadre revient dans les marges, son texte au retrait de la page 3.
    page.draw_rect(boite + (-2, -2, 2, 2), color=None, fill=FOND_PAGE)
    neuve = fitz.Rect(MARGE_G, boite.y0, MARGE_D, boite.y1)
    page.draw_rect(neuve, color=None, fill=FOND_ENCADRE, radius=6 / neuve.height)
    interligne = corps[1]["origin"][1] - corps[0]["origin"][1]
    y_titre = neuve.y0 + 22.9
    ecrire(RETRAIT, y_titre, ENCADRE_TITRE, True, titre["size"])
    for i, ligne in enumerate(ENCADRE_CORPS):
        ecrire(RETRAIT, y_titre + 22.6 + i * interligne, ligne, False, corps[0]["size"])


def poser_liens(page):
    for libelle, cible in LIENS.items():
        zones = page.search_for(libelle)
        if not zones:
            sys.exit(f"Libelle introuvable page 12 : {libelle}")
        zone = zones[0]
        for z in zones[1:]:
            zone |= z
        page.insert_link({"kind": fitz.LINK_URI, "from": zone, "uri": cible})


def alleger_images(doc):
    """PNG -> JPEG a definition egale : les illustrations n'ont pas de transparence."""
    vus = set()
    for page in doc:
        for image in page.get_images(full=True):
            xref, masque = image[0], image[1]
            if xref in vus:
                continue
            vus.add(xref)
            if masque:
                sys.exit(f"Image {xref} avec masque : la passer en JPEG perdrait la transparence")
            pix = fitz.Pixmap(doc, xref)
            if pix.colorspace is None or pix.colorspace.n != 3 or pix.alpha:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            page.replace_image(xref, stream=pix.tobytes("jpeg", jpg_quality=QUALITE_JPEG))


def vrais_espaces(doc, polices_canva):
    """MuPDF rattache la glyphe d'espace d'Arial a U+00A0 : sans ca, chercher
    « plusieurs chats » dans le PDF ne trouve rien et le copier-coller sort des
    insecables. Ne touche que les polices posees par ce script."""
    for xref in {f[0] for f in doc[10].get_fonts(full=True)} - polices_canva:
        genre, valeur = doc.xref_get_key(xref, "ToUnicode")
        if genre != "xref":
            continue
        table = int(valeur.split()[0])
        flux = doc.xref_stream(table)
        doc.update_stream(table, re.sub(rb"(<[0-9a-f]{4}>) <00a0>", rb"\1 <0020>", flux))


def mots(page):
    return sorted(page.get_text("words", sort=True), key=lambda w: (round(w[1]), w[0]))


def controler(avant, apres):
    """Relit la copie. Rend la liste des ecarts, vide si tout y est."""
    ecarts = []
    if apres.page_count != avant.page_count:
        ecarts.append(f"pages : {apres.page_count} au lieu de {avant.page_count}")
    for n in range(avant.page_count):
        if n == 10:
            continue
        a = [w[4] for w in mots(avant[n])]
        b = [w[4] for w in mots(apres[n])]
        if a != b:
            ecarts.append(f"page {n + 1} : le texte a change")
    texte11 = apres[10].get_text()
    if any("préfèreLe" in w[4] for w in mots(apres[10])):
        ecarts.append("page 11 : libelles encore colles")
    for attendu in (*LIBELLES, ENCADRE_TITRE, *ENCADRE_CORPS):
        if attendu not in texte11:
            ecarts.append(f"page 11 : texte perdu, {attendu!r}")
    avant11 = sorted(w[4] for w in mots(avant[10]) if "préfèreLe" not in w[4])
    apres11 = sorted(w[4] for w in mots(apres[10]) if w[4] not in ("préfère", "Le"))
    if avant11 != apres11:
        ecarts.append("page 11 : des mots ont change en dehors des libelles")
    cibles = {l["uri"] for l in apres[11].get_links() if l.get("uri")}
    for cible in LIENS.values():
        if cible not in cibles:
            ecarts.append(f"page 12 : lien absent, {cible}")
    if "https://chateliers.com/pages/contact" not in cibles:
        ecarts.append("page 12 : lien de contact perdu")
    return ecarts


def main():
    if not SOURCE.exists():
        sys.exit(f"Absent : {SOURCE}")
    doc = fitz.open(SOURCE)
    polices_canva = {f[0] for f in doc[10].get_fonts(full=True)}
    corriger_page_11(doc[10])
    poser_liens(doc[11])
    alleger_images(doc)
    doc.subset_fonts()
    vrais_espaces(doc, polices_canva)
    doc.set_metadata({"title": "Les 7 premiers jours", "author": "Chateliers",
                      "subject": "Aider votre chat à adopter son arbre à chat"})
    SORTIE.parent.mkdir(exist_ok=True)
    doc.save(SORTIE, garbage=4, deflate=True)
    doc.close()

    ecarts = controler(fitz.open(SOURCE), fitz.open(SORTIE))
    poids = SORTIE.stat().st_size
    if poids > POIDS_MAX:
        ecarts.append(f"poids : {poids / 1e6:.1f} Mo, plafond {POIDS_MAX / 1e6:.0f} Mo")
    if ecarts:
        SORTIE.unlink()
        sys.exit("COPIE REFUSEE\n  " + "\n  ".join(ecarts))
    print(f"{SORTIE.name} : {poids / 1e6:.2f} Mo "
          f"(original {SOURCE.stat().st_size / 1e6:.2f} Mo), {len(LIENS) + 1} liens page 12")


if __name__ == "__main__":
    main()
