# -*- coding: utf-8 -*-
"""Fiche desktop v2 : source artifact 70276f14, purge gate/GMC, opérabilité (details, ancres, liens)."""
import re, sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *
from builder_common import _div_bounds, BUMP_DESK, BUMP_MOB

DIMS = "Hauteur : réglable de 144 à 180 cm* · Niche : 53 × 30 cm, à reconfirmer* · Colis : 1 carton de 88,5 × 47 × 29 cm, 22,2 kg*."
NOTE = "* Donnée relevée sur la fiche technique du fournisseur, réf. AMT0279BG. En cours de constat sur une commande réelle : un chiffre non vérifié ne sera jamais présenté comme mesuré."
DET_CSS = 'summary::-webkit-details-marker{display:none} .ch-det summary{list-style:none;cursor:pointer}'

FAQ_ANSWERS = {
 "Pour un Maine Coon, il convient ?": 'Nous ne revendiquons pas de « spécial Maine Coon » : tant qu\'un chiffre n\'est pas mesuré, il n\'est pas revendiqué. <a href="/pages/guide-maine-coon" style="color:#B4532A;">Le guide des grands gabarits</a> explique quels chiffres regarder.',
 "La bouclette, avec les griffes ?": "Les poteaux à griffer sont gainés de sisal : c'est lui qui prend les griffes. La bouclette habille les couchages et se brosse.",
 "Comment il arrive, et en combien de temps ?": 'En un carton, pièces numérotées, clé de montage fournie*. Les délais applicables sont ceux publiés sur la <a href="/pages/livraison" style="color:#B4532A;">page Livraison</a> et sur cette fiche.',
 "Et s'il ne convient pas ?": 'Quatorze jours de rétractation légale, étendus à trente jours satisfait ou remboursé*. La procédure est détaillée sur la page <a href="/pages/retours" style="color:#B4532A;">Retours et rétractation</a>.',
}
ACC_CONTENT = {
 "Matières &amp; entretien": "Poteaux gainés de sisal naturel* · couchages en bouclette, brossage doux · structure bois, essence à constater*. Données : fiche technique fournisseur, réf. AMT0279BG.",
 "Livraison &amp; préparation à la commande": 'Préparé à la commande, puis expédié depuis la France*. Le délai détaillé, préparation puis acheminement, est publié sur la <a href="/pages/livraison" style="color:#B4532A;">page Livraison</a> dès qu\'il est constaté sur une commande réelle.',
 "Retours : 30 jours satisfait ou remboursé*": 'Quatorze jours de rétractation légale, étendus à trente jours satisfait ou remboursé*. Procédure et adresse sur la page <a href="/pages/retours" style="color:#B4532A;">Retours et rétractation</a>.',
}
PLUS_CONTENT = {
 "Détails et dimensions": DIMS,
 "La stabilité": "La vis se prend dans le bois du poteau*, la base pleine se pose à plat, et la sangle fournie se tend au-delà de 144 cm de hauteur*.",
 "Les matières": "Sisal naturel sur les poteaux*, bouclette sur les couchages, structure bois dont l'essence est en cours de constat*.",
}

def detailify(t, question, answer, style_row, open_=False):
    """Transforme une rangée question fermée en <details>."""
    row = f'<span style="{style_row}">{question}</span>'
    i = t.find(row)
    assert i >= 0, f"row absente: {question[:40]}"
    s, e = _div_bounds(t, i, '<div style="border-bottom')
    seg = t[s:e]
    inner = seg[seg.find('>')+1:seg.rfind('</div>')]
    outer_style = seg[seg.find('style="')+7:seg.find('">')]
    det = (f'<details class="ch-det"{" open" if open_ else ""} style="{outer_style}">'
           f'<summary><div style="display: flex; justify-content: space-between; align-items: center;">{inner}</div></summary>'
           f'<div style="font-size: 15px; line-height: 1.65; color: #5C4B3A; padding-top: 10px;">{answer}</div></details>')
    return t[:s] + det + t[e:]

order, bl = blocks("Main")
keep = ["Fil d'ariane", "Bloc achat : galerie + buybox", "À chaque étage son usage",
        "Le Massif, de plus près", "Sous le sisal", "La dimension vraie", "FAQ", "Email"]
parts = [bl[n] for n in keep]
# wrapper papier autour fil d'ariane + bloc achat (l'ouvrant vivait dans le bloc Header)
parts[0] = '<div style="background: #FDFBF7;">\n' + parts[0]
t = "\n".join(parts)
t = swap_imgs(t); t = purge_common(t)

# ── buybox ──
t = re.sub(r'<div style="display: flex; gap: 2px;">(?:<svg[^>]*>.*?</svg>)+</div>\s*<span[^>]*>4,9/5</span>\s*<a href="#avis"[^>]*>876 avis</a>', '', t, flags=re.S)
# le guide existe désormais comme page : la rangée reste et pointe dessus
i_g = t.find('Guide « Les 7 premiers jours »')
assert i_g >= 0
s_g, e_g = _div_bounds(t, i_g, '<div style="display: flex; align-items: center;')
t = t[:s_g] + '<a href="/pages/guide-7-premiers-jours" style="color: inherit;">' + t[s_g:e_g] + '</a>' + t[e_g:]
t = remove_row(t, "Gabarit d'empreinte à imprimer")
t = t.replace('>Fixation murale</span>', '>Sangle de fixation murale</span>')
t = t.replace('>Optionnelle, aucun trou obligatoire</span>', '>Fournie ; nécessaire au-delà de 144 cm de hauteur*</span>')
t = t.replace(': la vis tient dans le bois</span>', ': la vis tient dans le bois*</span>')
t = t.replace("Il se remplace, l'arbre reste</span>", "Il se remplace, l'arbre reste*</span>")
# bump herbe à chat : conservé, mais piloté par le produit réel (prix Liquid, jamais 9,90 € en dur)
t = re.sub(r'<div style="border: 1px dashed #C9B99F;.*?9,90 €</span>\s*</div>', lambda m: BUMP_DESK, t, flags=re.S)
t = t.replace('Expédié depuis la France : livraison en 2 à 9 jours ouvrés', 'Expédié depuis la France*, préparé à la commande')
t = t.replace("Donnée relevée sur la fiche fournisseur le 26/08. Le même délai s'affiche ici, dans l'onglet livraison et dans votre mail de commande.",
              "Le délai détaillé, préparation puis acheminement, s'affiche sur la page Livraison et dans votre mail de commande dès qu'il est constaté sur une commande réelle.")
t = re.sub(r'<div style="font-size: 11\.5px; color: #A89678;">\* Somme des prix catalogue[^<]*</div>', '', t)

# formules
from builder_common import tag_row
t = tag_row(t, "L'arbre seul</div>", f'data-ch-var="{VAR["le-massif"]}" data-ch-prix="279,00 €"')
t = tag_row(t, ">Bundle Salon</div>", f'data-ch-var="{VAR["bundle-salon"]}" data-ch-prix="299,00 €" data-ch-reco')
t = tag_row(t, ">Bundle Durabilité</div>", f'data-ch-var="{VAR["bundle-durabilite"]}" data-ch-prix="309,00 €"')
t = t.replace('<div style="background: #B4532A; color: #FDFBF7; text-align: center; padding: 17px 24px; border-radius: 12px; font-size: 16px; font-weight: 600; letter-spacing: 0.02em;">Ajouter au panier · 299,00 €</div>',
  f'<form method="post" action="/cart/add" class="ch-add-form" style="margin:0;"><input type="hidden" name="id" value="{VAR["le-massif"]}" class="ch-var-input"><button type="submit" style="width:100%; border:0; cursor:pointer; background: #B4532A; color: #FDFBF7; text-align: center; padding: 17px 24px; border-radius: 12px; font-size: 16px; font-weight: 600; letter-spacing: 0.02em; font-family: inherit;">Ajouter au panier · <span class="ch-cta-prix">279,00 €</span></button></form>')

# accordéons buybox → details
t = t.replace('Hauteur totale : 165 cm* · Base : 60 × 45 cm* · Plateformes : 40 × 30 cm* · Ø poteaux : 12 cm* · Poids de l\'arbre : 18 kg* · Colis : 1 carton, dimensions [à constater].', DIMS)
for q, a in ACC_CONTENT.items():
    t = detailify(t, q, a, "font-size: 15px; font-weight: 700;")

# fil d'ariane
t = t.replace('Accueil&nbsp;&nbsp;/&nbsp;&nbsp;Arbres à chat',
              '<a href="/" style="color: inherit;">Accueil</a>&nbsp;&nbsp;/&nbsp;&nbsp;<a href="/collections/arbres-a-chat" style="color: inherit;">Arbres à chat</a>')

# ── sections : ancres + cotes ──
t = t.replace(bl["À chaque étage son usage"][:60], bl["À chaque étage son usage"][:60].replace('<div style="', '<div id="ch-etages" style="', 1), 1)
t = t.replace(bl["Sous le sisal"][:60], bl["Sous le sisal"][:60].replace('<div style="', '<div id="ch-sisal" style="', 1), 1)
t = t.replace(bl["La dimension vraie"][:60], bl["La dimension vraie"][:60].replace('<div style="', '<div id="ch-dimension" style="', 1), 1)
for a, b in [('>165 CM*</div>', '>144 à 180 CM*</div>'), ('>Ø 12 CM*</div>', '>Ø à constater</div>'),
             ('>60 CM*</div>', '>base à constater</div>'), ('>45 CM* de profondeur</div>', '>profondeur à constater</div>'),
             ('Cotes à constater sur le produit re-sourcé', 'Cotes en cours de constat, fiche fournisseur réf. AMT0279BG'),
             ('>bois véritable, essence [à constater]*</span>', '>bois, essence à constater*</span>'),
             ('Ici la vis tient dans le bois*, la base est lestée et large, les poteaux font Ø 12 cm*. Avec ses 165 cm* il donne', "Ici la vis tient dans le bois*, la base est large et posée à plat. Réglable jusqu'à 180 cm*, il donne"),
             ("La base de 60 × 45 cm* posée à plat reçoit l'atterrissage, pas le mur.", "La base pleine posée à plat reçoit l'atterrissage, pas le mur*."),
             ('* En cours de constat sur fiche fournisseur. Un chiffre non vérifié ne sera jamais publié.', NOTE)]:
    t = t.replace(a, b)
t = t.replace('<span style="font-size: 15px; font-weight: 700;">165 cm*</span>', '<span style="font-size: 15px; font-weight: 700;">réglable, 144 à 180 cm*</span>')
t = re.sub(r'<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span[^>]*>Charge par plateau</span><span[^>]*>20 kg\*</span></div>',
           '<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 15px; color: #5C4B3A;">Charge par plateau</span><span style="font-size: 15px; font-weight: 700;">non publiée : pas encore mesurée</span></div>', t)
t = re.sub(r'<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span[^>]*>Diamètre des poteaux</span><span[^>]*>Ø 12 cm\*</span></div>', '', t)
t = re.sub(r'<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span[^>]*>Base</span><span[^>]*>60 × 45 cm\*</span></div>',
           '<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 15px; color: #5C4B3A;">Niche</span><span style="font-size: 15px; font-weight: 700;">53 × 30 cm, à reconfirmer*</span></div>', t)
t = re.sub(r'<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span[^>]*>Poids de l\'arbre</span><span[^>]*>18 kg\*</span></div>',
           '<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 15px; color: #5C4B3A;">Colis</span><span style="font-size: 15px; font-weight: 700;">88,5 × 47 × 29 cm, 22,2 kg*</span></div>', t)
t = re.sub(r'<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span[^>]*>Délai de livraison</span><span[^>]*>2 à 9 j ouvrés, expédié de France\*</span></div>',
           '<div style="display: flex; justify-content: space-between; padding: 15px 8px; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 15px; color: #5C4B3A;">Expédition</span><span style="font-size: 15px; font-weight: 700;">depuis la France* ; délais détaillés page Livraison</span></div>', t)
i = t.find('Posez-le au sol avant de commander')
if i >= 0:
    s, e = _div_bounds(t, i, '<div style="border: 1.5px dashed')
    t = t[:s] + t[e:]
t = t.replace('<a href="#" style="font-size: 15px; font-weight: 600; color: #B4532A;">Quelle hauteur pour quel chat ? Lire le guide Maine Coon →</a>',
              '<a href="/pages/guide-maine-coon" style="font-size: 15px; font-weight: 600; color: #B4532A;">Quelle hauteur pour quel chat ? Lire le guide Maine Coon →</a>')

# « de plus près » : 3 rangées → details
for q, a in PLUS_CONTENT.items():
    row = f'<span style="font-size: 17px; font-weight: 700; color: #2B1F14;">{q}</span>'
    i = t.find(row)
    assert i >= 0, q
    s, e = _div_bounds(t, i, '<div style="display: flex; align-items: center; justify-content: space-between;')
    seg = t[s:e]
    inner = seg[seg.find('>')+1:seg.rfind('</div>')]
    outer_style = seg[seg.find('style="')+7:seg.find('">')]
    det = (f'<details class="ch-det" style="{outer_style} display: block;">'
           f'<summary><div style="display: flex; align-items: center; justify-content: space-between; gap: 20px;">{inner}</div></summary>'
           f'<div style="font-size: 14.5px; line-height: 1.65; color: #5C4B3A; padding: 4px 0 14px 0;">{a}</div></details>')
    t = t[:s] + det + t[e:]

# ── FAQ → details ──
t = t.replace("Oui. 165 cm* au total : sous un plafond de 2,50 m, il reste 85 cm au-dessus du perchoir. Le chat s'assoit, s'étire, redescend.",
              "Oui. La hauteur se règle de 144 à 180 cm* : à 144 cm l'arbre tient seul, à 180 cm la sangle fournie se tend jusqu'au plafond. C'est vous qui choisissez la hauteur qui va à votre pièce.")
# la QA « avis » saute
i = t.find("D'où viennent les avis ?")
if i >= 0:
    s, e = _div_bounds(t, i, '<div style="border-bottom')
    t = t[:s] + t[e:]
for q, a in FAQ_ANSWERS.items():
    t = detailify(t, q, a, "font-size: 16px; font-weight: 700;")
# 1re QA (réponse visible) : encapsuler aussi
i = t.find("Il tient sous un plafond standard ?")
s, e = _div_bounds(t, i, '<div style="border-bottom')
seg = t[s:e]
q_inner = seg[seg.find('<div style="display: flex; justify-content: space-between; align-items: center;">'):]
q_inner = q_inner[:q_inner.find('</div>')+6]
ans = re.search(r'<div style="font-size: 15px; line-height: 1\.65; color: #5C4B3A;">(.*?)</div>', seg, re.S).group(1)
det = ('<details class="ch-det" open style="border-bottom: 1px solid #E2D7C3; padding: 20px 8px; display: block;">'
       f'<summary>{q_inner}</summary>'
       f'<div style="font-size: 15px; line-height: 1.65; color: #5C4B3A; padding-top: 10px;">{ans}</div></details>')
t = t[:s] + det + t[e:]

# newsletter
t = re.sub(r'<div style="flex-grow: 1; border: 1px solid #E2D7C3;[^"]*">votre@email\.fr</div>\s*<div style="background: #2B1F14;[^"]*">S\'inscrire</div>',
    '{% form "customer", class: "ch-nl" %}<input type="hidden" name="contact[tags]" value="newsletter"><input type="email" name="contact[email]" required placeholder="votre@email.fr" style="flex-grow: 1; border: 1px solid #E2D7C3; border-radius: 10px; padding: 14px 16px; font-size: 14px; color: #2B1F14; text-align: left; background: #FFFFFF; min-width: 0;"><button type="submit" style="background: #2B1F14; color: #F5EFE6; border: 0; cursor: pointer; border-radius: 10px; padding: 14px 22px; font-size: 14px; font-weight: 600;">S\'inscrire</button>{% endform %}', t)

t += f'<style>{DET_CSS}</style>'
from builder_common import balance_divs
t = balance_divs(t, "fiche-desktop")
scan(t, "fiche-desktop")
open(f"{SP}/theme_out/desk_fiche.html", "w", encoding="utf-8").write(t)
print("desktop fiche v2 OK :", len(t))
