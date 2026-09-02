#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genere les deux artboards d'une maquette de fiche produit, desktop et mobile.

La geometrie est figee, calee sur le rendu du site en ligne :
galerie mobile carree pleine largeur, colonne gauche desktop en grande image
plus grille de deux colonnes, pas de rail de vignettes, prix 21 et 19 px.
Seul le contenu varie d'un produit a l'autre.

Usage :
    python3 build_maquette.py <cle>        genere maquette-<cle>/
    python3 build_maquette.py --toutes
"""
import json
import sys
from pathlib import Path

RACINE = Path(__file__).parent

# ---------------------------------------------------------------- fragments

HELMET = """<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Figtree:wght@400;500;600;700&display=swap">
  <style>
    body { margin: 0; font-family: 'Figtree', 'Avenir Next', 'Segoe UI', sans-serif; color: #5C4B3A; background: #FDFBF7; }
    a { color: #B4532A; text-decoration: none; }
    a:hover { color: #8F3F1F; }
    .k { font-size: 11px; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: #B4532A; }
    .off { background: #E8F3EA; color: #2B7A3F; font-weight: 700; letter-spacing: 0.08em; white-space: nowrap; }
    .h2 { font-family: 'Young Serif', Georgia, serif; font-size: 26px; line-height: 1.16; color: #2B1F14; margin: 0; font-weight: 400; }
  </style>
</helmet>
"""

PIED = """</x-dc>
</body>
</html>
"""

COCHE = ('<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="2.4" '
         'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0; margin-top: 3px;">'
         '<path d="M4 12.5l5 5L20 6.5"></path></svg>')

CUBE = ('<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
        '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"></path><path d="M4 7.5l8 4.5 8-4.5"></path>'
        '<path d="M12 12v9"></path></svg>')

BOUCLIER = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" '
            'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0; margin-top: 1px;">'
            '<path d="M12 3l7.5 3v5.5c0 4.4-3 8.2-7.5 9.5-4.5-1.3-7.5-5.1-7.5-9.5V6z"></path>'
            '<path d="M9 12l2.2 2.2L15.5 10"></path></svg>')

CAMION = ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="1.9" '
          'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0; margin-top: 1px;">'
          '<path d="M3 7h11v9H3z"></path><path d="M14 10h4l3 3v3h-7z"></path>'
          '<circle cx="7" cy="17.5" r="1.8"></circle><circle cx="17" cy="17.5" r="1.8"></circle></svg>')

INFO = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" '
        'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0; margin-top: 2px;">'
        '<circle cx="12" cy="12" r="9"></circle><path d="M12 8v5"></path><path d="M12 16h.01"></path></svg>')

CHEVRON = ('<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#8A7860" stroke-width="2.2" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"></path></svg>')

PAIEMENTS = ["visa", "master", "apple_pay", "google_pay", "paypal", "shopify_pay"]
NOMS_PAIEMENT = {"visa": "Visa", "master": "Mastercard", "apple_pay": "Apple Pay",
                 "google_pay": "Google Pay", "paypal": "PayPal", "shopify_pay": "Shop Pay"}

RASSURANCES = [
    ('<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" '
     'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
     '<path d="M4 12a8 8 0 1 1 2.5 5.8"></path><path d="M4 6v6h6"></path></svg>',
     "Satisfait ou remboursé 30 jours*"),
    ('<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" '
     'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
     '<rect x="4" y="10" width="16" height="10" rx="2"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path></svg>',
     "Paiement sécurisé, intégral, en une fois"),
    ('<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.9" '
     'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;">'
     '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"></path><path d="M4 7.5l8 4.5 8-4.5"></path></svg>',
     "Préparé à la commande, et on vous le dit"),
]

ACCORDEONS = ["Dimensions", "Matières &amp; entretien",
              "Livraison &amp; préparation à la commande", "Retours, rétractation et contact"]

TEXTE_LIVRAISON = ("Le délai détaillé s'affiche sur la "
                   '<a href="/pages/livraison">page Livraison</a>'
                   " et dans votre mail de commande dès qu'il est constaté sur une commande réelle.")

SABLE, CREME = "#EDE4D3", "#FDFBF7"


def img(src, alt, style):
    return f'<img data-ch-zoom src="{src}" alt="{alt}" style="{style}">'


def bullets(items, mobile):
    taille = "16px" if mobile else "15px"
    inter = "11px" if mobile else "10px"
    ligne = "1.45" if mobile else "1.5"
    coche = COCHE.format(t=19 if mobile else 17)
    out = []
    for gras, suite in items:
        corps = f'<strong style="color: #2B1F14;">{gras}</strong>{suite}'
        out.append(f'<div style="display: flex; align-items: flex-start; gap: {inter}; '
                   f'font-size: {taille}; line-height: {ligne};">{coche}<span>{corps}</span></div>')
    ecart = "13px" if mobile else "12px"
    return f'<div style="display: flex; flex-direction: column; gap: {ecart};">' + "".join(out) + "</div>"


def carton(items, mobile):
    cube = CUBE.format(t=19 if mobile else 20)
    pad = "13px 0" if mobile else "14px 0"
    lignes = []
    for i, (titre, sous, badge) in enumerate(items):
        bas = "; border-bottom: 1px solid #E2D7C3" if i == len(items) - 1 else ""
        lignes.append(
            f'<div style="display: flex; align-items: center; gap: {"12px" if mobile else "14px"}; '
            f'padding: {pad}; border-top: 1px solid #E2D7C3{bas};">{cube}'
            f'<div style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;">'
            f'<span style="font-size: 15px; font-weight: 600; color: #2B1F14;">{titre}</span>'
            f'<span style="font-size: 13px; color: #8A7860;">{sous}</span></div>'
            f'<span class="off" style="font-size: {"10.5px" if mobile else "11px"}; '
            f'padding: {"5px 10px" if mobile else "6px 12px"}; border-radius: 20px;">{badge}</span></div>')
    return (f'<div style="display: flex; flex-direction: column;">'
            f'<div class="k" style="padding-bottom: {"12px" if mobile else "14px"};">Dans le carton</div>'
            + "".join(lignes) + "</div>")


def encart(icone, titre, texte, fond, bord, mobile):
    pad = "16px" if mobile else "16px 18px"
    style = f'background: {fond}; border-radius: 12px; padding: {pad};'
    if bord:
        style = f'border: 1.5px solid {bord}; ' + style
    return (f'<div style="{style} display: flex; gap: {"13px" if mobile else "14px"}; align-items: flex-start;">'
            f'{icone}<div style="display: flex; flex-direction: column; gap: 5px;">'
            f'<div style="font-size: {"15px" if mobile else "15.5px"}; font-weight: 700; color: #2B1F14;">{titre}</div>'
            f'<div style="font-size: 14.5px; line-height: {"1.5" if mobile else "1.55"};">{texte}</div></div></div>')


def bump(b, mobile):
    return (f'<label style="border: 1px dashed #C9B99F; border-radius: 12px; '
            f'padding: {"14px" if mobile else "12px 16px"}; display: flex; align-items: center; gap: 12px; '
            f'background: #F5EFE6;">'
            f'<span style="width: 18px; height: 18px; border: 1.5px solid #B4532A; border-radius: 4px; '
            f'flex-shrink: 0; display: block; background: #FDFBF7;"></span>'
            f'<div style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;">'
            f'<span style="font-size: 15px; font-weight: 600; color: #2B1F14;">{b[0]}</span>'
            f'<span style="font-size: 13px; color: #8A7860;">{b[1]}</span></div>'
            f'<span style="font-size: 15px; font-weight: 700; color: #2B1F14;">{b[2]}</span></label>')


def paiements(mobile):
    h = 22 if mobile else 24
    ims = "".join(f'<img src="pay-{p}.svg" alt="{NOMS_PAIEMENT[p]}" '
                  f'style="height: {h}px; width: auto; display: block; border-radius: 4px;">' for p in PAIEMENTS)
    return ('<div style="display: flex; justify-content: center; align-items: center; gap: 8px; '
            'flex-wrap: wrap;">' + ims + "</div>")


def rassurances(mobile):
    if mobile:
        cartes = "".join(
            f'<div style="border: 1px solid #E2D7C3; border-radius: 12px; padding: 14px 16px; '
            f'display: flex; align-items: center; gap: 12px;">{svg.format(t=20)}'
            f'<span style="font-size: 14.5px; color: #2B1F14;">{txt}</span></div>'
            for svg, txt in RASSURANCES)
        return '<div style="display: flex; flex-direction: column; gap: 10px;">' + cartes + "</div>"
    cartes = "".join(
        f'<div style="border: 1px solid #E2D7C3; border-radius: 12px; padding: 18px 12px; display: flex; '
        f'flex-direction: column; align-items: center; gap: 10px; text-align: center;">{svg.format(t=21)}'
        f'<span style="font-size: 13.5px; line-height: 1.4; color: #2B1F14;">{txt}</span></div>'
        for svg, txt in RASSURANCES)
    return ('<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px;">'
            + cartes + "</div>")


def accordeons(mobile):
    libelles = list(ACCORDEONS)
    if mobile:
        libelles[2] = "Livraison &amp; préparation"
    lignes = "".join(
        f'<div style="display: flex; align-items: center; justify-content: space-between; padding: 17px 0; '
        f'border-bottom: 1px solid #E2D7C3; font-size: 15.5px; font-weight: 600; color: #2B1F14;">'
        f'<span>{l}</span>{CHEVRON}</div>' for l in libelles)
    return '<div style="display: flex; flex-direction: column; border-top: 1px solid #E2D7C3;">' + lignes + "</div>"


def table_specs(lignes, mobile):
    out = []
    for cle, val in lignes:
        if mobile:
            out.append(f'<div style="display: flex; justify-content: space-between; gap: 12px; padding: 13px 0; '
                       f'border-bottom: 1px solid #E2D7C3; font-size: 15px;">'
                       f'<span style="color: #8A7860; flex-shrink: 0;">{cle}</span>'
                       f'<span style="color: #2B1F14; font-weight: 600; text-align: right;">{val}</span></div>')
        else:
            out.append(f'<div style="display: flex; justify-content: space-between; padding: 13px 0; '
                       f'border-bottom: 1px solid #E2D7C3; font-size: 15px;">'
                       f'<span style="color: #8A7860;">{cle}</span>'
                       f'<span style="color: #2B1F14; font-weight: 600;">{val}</span></div>')
    return '<div style="display: flex; flex-direction: column; border-top: 1px solid #E2D7C3;">' + "".join(out) + "</div>"


# ---------------------------------------------------------------- les bandes

def bande(b, fond, mobile):
    pad = "72px 16px" if mobile else "112px 120px"
    kick = f'<div class="k">{b["kicker"]}</div>'
    titre = f'<h2 class="h2">{b["titre"]}</h2>'
    ouvre = f'<div style="background: {fond}; padding: {pad};">'

    if b["type"] == "colonnes":
        chapo = f'<p style="margin: 0; font-size: 16px; line-height: 1.6;">{b["chapo"]}</p>'
        if mobile:
            cols = "".join(
                f'<div style="display: flex; flex-direction: column; gap: 6px;">'
                f'<div style="font-family: \'Young Serif\', Georgia, serif; font-size: 19px; color: #B4532A;">{t}</div>'
                f'<div style="font-size: 15.5px; line-height: 1.55;">{d}</div></div>' for t, d in b["colonnes"])
            corps = ('<div style="display: flex; flex-direction: column; gap: 18px;">' + cols + "</div>"
                     + img(b["image"], b["alt"], "width: 100%; height: 300px; object-fit: cover; "
                                                 "border-radius: 14px; display: block;"))
            return (ouvre + '<div style="display: flex; flex-direction: column; gap: 24px;">'
                    + kick + titre + chapo + corps + "</div></div>")
        cols = "".join(
            f'<div style="display: flex; flex-direction: column; gap: 10px;">'
            f'<div style="font-family: \'Young Serif\', Georgia, serif; font-size: 20px; color: #B4532A;">{t}</div>'
            f'<div style="font-size: 15px; line-height: 1.55;">{d}</div></div>' for t, d in b["colonnes"])
        return (ouvre + '<div style="max-width: 1200px; margin: 0 auto; display: flex; flex-direction: column; gap: 40px;">'
                + '<div style="display: flex; flex-direction: column; gap: 12px; max-width: 720px;">'
                + kick + titre + chapo + "</div>"
                + f'<div style="display: grid; grid-template-columns: repeat({len(b["colonnes"])}, minmax(0, 1fr)); gap: 20px;">'
                + cols + "</div>"
                + img(b["image"], b["alt"], "width: 100%; height: 440px; object-fit: cover; "
                                            "border-radius: 16px; display: block;")
                + "</div></div>")

    if b["type"] == "texte_image":
        chapo = f'<p style="margin: 0; font-size: 16px; line-height: 1.6;">{b["chapo"]}</p>'
        if mobile:
            return (ouvre + '<div style="display: flex; flex-direction: column; gap: 20px;">'
                    + kick + titre + chapo
                    + img(b["image"], b["alt"], "width: 100%; aspect-ratio: 1 / 1; object-fit: cover; "
                                                "border-radius: 14px; display: block;")
                    + table_specs(b["specs"], True) + "</div></div>")
        return (ouvre + '<div style="max-width: 1200px; margin: 0 auto; display: grid; '
                'grid-template-columns: minmax(0, 1fr) 520px; gap: 72px; align-items: center;">'
                + '<div style="display: flex; flex-direction: column; gap: 18px;">'
                + kick + titre + chapo + table_specs(b["specs"], False) + "</div>"
                + img(b["image"], b["alt"], "width: 520px; height: 520px; object-fit: cover; "
                                            "border-radius: 16px; display: block;")
                + "</div></div>")

    if b["type"] == "image_texte":
        paras = "".join(f'<p style="margin: 0; font-size: 16px; line-height: 1.6;">{p}</p>' for p in b["paras"])
        note = encart(INFO, "", b["note"], CREME if fond == SABLE else SABLE, None, mobile) if b.get("note") else ""
        if note:
            note = (f'<div style="display: flex; gap: {"13px" if mobile else "14px"}; align-items: flex-start; '
                    f'background: {CREME if fond == SABLE else SABLE}; border-radius: 12px; '
                    f'padding: {"16px" if mobile else "16px 18px"};">{INFO}'
                    f'<div style="font-size: 14.5px; line-height: 1.55;">{b["note"]}</div></div>')
        if mobile:
            return (ouvre + '<div style="display: flex; flex-direction: column; gap: 20px;">'
                    + kick + titre
                    + img(b["image"], b["alt"], "width: 100%; aspect-ratio: 1 / 1; object-fit: cover; "
                                                "border-radius: 14px; display: block;")
                    + paras + note + "</div></div>")
        return (ouvre + '<div style="max-width: 1200px; margin: 0 auto; display: grid; '
                'grid-template-columns: 520px minmax(0, 1fr); gap: 72px; align-items: center;">'
                + img(b["image"], b["alt"], "width: 520px; height: 520px; object-fit: cover; "
                                            "border-radius: 16px; display: block;")
                + '<div style="display: flex; flex-direction: column; gap: 18px;">'
                + kick + titre + paras + note + "</div></div></div>")

    if b["type"] == "faq":
        pad_c = "18px" if mobile else "22px 24px"
        cartes = "".join(
            f'<div style="background: #F5EFE6; border-radius: 14px; padding: {pad_c}; '
            f'display: flex; flex-direction: column; gap: 8px;">'
            f'<div style="font-size: {"16px" if mobile else "16.5px"}; font-weight: 700; color: #2B1F14;">{q}</div>'
            f'<div style="font-size: 15.5px; line-height: 1.6;">{r}</div></div>' for q, r in b["questions"])
        bloc = f'<div style="display: flex; flex-direction: column; gap: {"12px" if mobile else "14px"};">{cartes}</div>'
        if mobile:
            return (ouvre + '<div style="display: flex; flex-direction: column; gap: 20px;">'
                    + kick + titre + bloc + "</div></div>")
        return (ouvre + '<div style="max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; gap: 32px;">'
                + '<div style="display: flex; flex-direction: column; gap: 12px;">' + kick + titre + "</div>"
                + bloc + "</div></div>")

    raise ValueError(b["type"])


# ---------------------------------------------------------------- artboards

def desktop(s):
    galerie = img(s["packshot"][0], s["packshot"][1],
                  "width: 660px; height: 660px; object-fit: cover; border-radius: 14px; "
                  "display: block; cursor: zoom-in;")
    grille = "".join(img(src, alt, "width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 12px; "
                                   "display: block; cursor: zoom-in;") for src, alt in s["grille"])
    src_prix = (f'<div style="font-size: 12px; line-height: 1.4; color: #A89678;">{s["source_prix"]}</div>'
                if s.get("source_prix") else "")
    bandes = "".join(bande(b, SABLE if i % 2 == 0 else CREME, False) for i, b in enumerate(s["bandes"]))
    return (HELMET + f"""
<div style="width: 1440px; background: #FDFBF7;">

  <div style="height: 64px; background: #2B1F14; display: flex; align-items: center; justify-content: space-between; padding: 0 120px; box-sizing: border-box;">
    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 22px; letter-spacing: 0.12em; color: #FDFBF7;">CHATELIERS</div>
    <div style="display: flex; gap: 32px; font-size: 14px; color: #E6DBC9;"><span>Arbres à chat</span><span>Arbres muraux</span><span>Griffoirs</span><span>Conseils</span></div>
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FDFBF7" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l-1.2 12.5a1.5 1.5 0 0 1-1.5 1.4H8.7a1.5 1.5 0 0 1-1.5-1.4z"></path><path d="M9 7V5.5a3 3 0 0 1 6 0V7"></path></svg>
  </div>

  <div style="padding: 32px 120px 112px 120px;">
    <div style="max-width: 1200px; margin: 0 auto; display: flex; flex-direction: column; gap: 24px;">
      <div style="font-size: 13px; color: #8A7860; display: flex; gap: 8px;"><span>Accueil</span><span>/</span><span>{s["fil"]}</span><span>/</span><span style="color: #5C4B3A;">{s["titre"]}</span></div>

      <div style="display: grid; grid-template-columns: 660px minmax(0, 1fr); gap: 72px; align-items: start;">

        <div style="display: flex; flex-direction: column; gap: 14px;">
          {galerie}
          <div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; align-items: start;">{grille}</div>
        </div>

        <div style="display: flex; flex-direction: column; gap: 24px;">
          <h1 style="font-family: 'Young Serif', Georgia, serif; font-size: 27px; line-height: 1.12; color: #2B1F14; margin: 0; font-weight: 400;">{s["titre"]}</h1>

          <div style="display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap;">
            <span style="font-family: 'Young Serif', Georgia, serif; font-size: 21px; color: #2B1F14;">{s["prix"]}</span>
            <span style="font-size: 13px; color: #8A7860;">TTC</span>
            <span style="font-size: 13px; color: #2B7A3F; font-weight: 600;">· En stock, livraison offerte en France</span>
          </div>

          {bullets(s["bullets"], False)}
          {src_prix}
          {carton(s["carton"], False)}
          {encart(BOUCLIER, s["garantie"][0], s["garantie"][1], "#FFF6EE", "#B4532A", False)}
          {bump(s["bump"], False)}

          <button type="button" style="width: 100%; border: 0; cursor: pointer; background: #B4532A; color: #FDFBF7; text-align: center; padding: 18px 24px; border-radius: 12px; font-size: 16px; font-weight: 600; font-family: inherit;">Ajouter au panier · {s["prix"]}</button>

          {paiements(False)}
          {encart(CAMION, "Préparé à la commande, et on vous le dit", TEXTE_LIVRAISON, SABLE, None, False)}
          {rassurances(False)}
          {accordeons(False)}

        </div>
      </div>
    </div>
  </div>

  {bandes}

  <div style="background: #2B1F14; padding: 56px 120px; display: flex; align-items: center; justify-content: space-between;">
    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 20px; letter-spacing: 0.12em; color: #FDFBF7;">CHATELIERS</div>
    <div style="font-size: 13.5px; color: #C9B99F;">contact@chateliers.com</div>
  </div>

</div>
""" + PIED)


def mobile(s):
    carrousel = "".join(img(src, alt, "width: 100%; aspect-ratio: 1 / 1; flex: 0 0 100%; object-fit: cover; "
                                      "display: block; scroll-snap-align: start; cursor: zoom-in;")
                        for src, alt in [s["packshot"], s["grille"][0]])
    src_prix = (f'<div style="font-size: 12px; line-height: 1.4; color: #A89678;">{s["source_prix"]}</div>'
                if s.get("source_prix") else "")
    bandes = "".join(bande(b, SABLE if i % 2 == 0 else CREME, True) for i, b in enumerate(s["bandes"]))
    return (HELMET + f"""
<div style="width: 390px; background: #FDFBF7;">

  <div style="height: 40px; background: #2B1F14; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700; letter-spacing: 0.1em; color: #FDFBF7;">LIVRAISON OFFERTE</div>

  <div style="height: 56px; background: #F5EFE6; display: flex; align-items: center; justify-content: space-between; padding: 0 16px; box-sizing: border-box;">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round"><path d="M4 7h16"></path><path d="M4 12h16"></path><path d="M4 17h16"></path></svg>
    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 20px; letter-spacing: 0.1em; color: #2B1F14;">CHATELIERS</div>
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l-1.2 12.5a1.5 1.5 0 0 1-1.5 1.4H8.7a1.5 1.5 0 0 1-1.5-1.4z"></path><path d="M9 7V5.5a3 3 0 0 1 6 0V7"></path></svg>
  </div>

  <div style="padding: 14px 16px 10px 16px; font-size: 13px; color: #8A7860; display: flex; align-items: baseline; gap: 6px; white-space: nowrap; overflow: hidden;"><span style="flex-shrink: 0;">Accueil</span><span style="flex-shrink: 0;">/</span><span style="flex-shrink: 0;">{s["fil"]}</span><span style="flex-shrink: 0;">/</span><span style="color: #2B1F14; font-weight: 600; overflow: hidden; text-overflow: ellipsis; min-width: 0;">{s["titre"]}</span></div>

  <div style="position: relative;">
    <div style="display: flex; overflow: hidden; scroll-snap-type: x mandatory;">{carrousel}</div>
    <div style="position: absolute; right: 12px; bottom: 12px; background: rgba(43,31,20,0.78); color: #FDFBF7; font-size: 11.5px; font-weight: 600; padding: 5px 11px; border-radius: 20px;">1 / {s["n_visuels"]}</div>
  </div>

  <div style="padding: 22px 16px 40px 16px; display: flex; flex-direction: column; gap: 20px;">

    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 27px; line-height: 1.12; color: #2B1F14;">{s["titre"]}</div>

    <div style="display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap;">
      <span style="font-family: 'Young Serif', Georgia, serif; font-size: 19px; color: #2B1F14;">{s["prix"]}</span>
      <span style="font-size: 14px; color: #8A7860;">TTC</span>
      <span style="font-size: 12.5px; color: #2B7A3F; font-weight: 600;">· En stock, livraison offerte</span>
    </div>

    {bullets(s["bullets_mob"], True)}
    {src_prix}
    {carton(s["carton"], True)}
    {encart(BOUCLIER, s["garantie"][0], s["garantie"][1], "#FFF6EE", "#B4532A", True)}
    {bump(s["bump"], True)}

    <button type="button" style="width: 100%; border: 0; background: #B4532A; color: #FDFBF7; text-align: center; padding: 19px 20px; border-radius: 12px; font-size: 17px; font-weight: 700; font-family: inherit;">Ajouter au panier · {s["prix"]}</button>

    {paiements(True)}
    {encart(CAMION, "Préparé à la commande, et on vous le dit", TEXTE_LIVRAISON, SABLE, None, True)}
    {rassurances(True)}
    {accordeons(True)}

  </div>

  {bandes}

  <div style="background: #2B1F14; padding: 40px 16px; display: flex; flex-direction: column; gap: 10px; align-items: center;">
    <div style="font-family: 'Young Serif', Georgia, serif; font-size: 19px; letter-spacing: 0.12em; color: #FDFBF7;">CHATELIERS</div>
    <div style="font-size: 13.5px; color: #C9B99F;">contact@chateliers.com</div>
  </div>

  <div style="position: sticky; bottom: 0; background: #FDFBF7; border-top: 1px solid #E2D7C3; padding: 10px 14px; display: flex; align-items: center; gap: 12px;">
    <img src="{s["packshot"][0]}" alt="{s["titre"]}" style="width: 46px; height: 46px; object-fit: cover; border-radius: 8px; display: block; flex-shrink: 0;">
    <div style="display: flex; flex-direction: column; gap: 1px; flex-shrink: 0;">
      <span style="font-size: 12.5px; font-weight: 600; color: #5C4B3A;">{s["court"]}</span>
      <span style="font-size: 17px; font-weight: 700; color: #2B1F14;">{s["prix"]}</span>
    </div>
    <div style="background: #B4532A; color: #FDFBF7; padding: 15px 12px; border-radius: 10px; font-size: 15px; font-weight: 700; text-align: center; flex-grow: 1;">Ajouter au panier</div>
  </div>

</div>
""" + PIED)


def rendre(cle, s):
    d = RACINE / f"maquette-{cle}"
    d.mkdir(exist_ok=True)
    (d / "Main.dc.html").write_text(desktop(s), encoding="utf-8")
    (d / "MobileFiche.dc.html").write_text(mobile(s), encoding="utf-8")
    (d / "canvas.json").write_text(json.dumps(s["canvas"], ensure_ascii=False, indent=1), encoding="utf-8")
    return d


if __name__ == "__main__":
    from specs_maquettes import SPECS
    from nettoyer_copy import nettoyer_spec
    SPECS = {k: nettoyer_spec(dict(v)) for k, v in SPECS.items()}
    cles = list(SPECS) if "--toutes" in sys.argv else [a for a in sys.argv[1:] if not a.startswith("--")]
    for c in cles:
        d = rendre(c, SPECS[c])
        print(f"{d.name} : Main.dc.html, MobileFiche.dc.html, canvas.json")
