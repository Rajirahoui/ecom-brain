# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad")
from builder_common import *
from builder_common import _div_bounds

NL = ('{% form "customer", class: "ch-nl" %}<input type="hidden" name="contact[tags]" value="newsletter">'
      '<input type="email" name="contact[email]" required placeholder="votre@email.fr" '
      'style="flex-grow: 1; border: 1px solid #E2D7C3; border-radius: 10px; padding: 14px 16px; font-size: 14px; color: #2B1F14; text-align: left; background: #FFFFFF; min-width: 0;">'
      '<button type="submit" style="background: #2B1F14; color: #F5EFE6; border: 0; cursor: pointer; border-radius: 10px; padding: 14px 22px; font-size: 14px; font-weight: 600;">S\'inscrire</button>{% endform %}')

def rm_around(t, token, anchor):
    i = t.find(token)
    assert i >= 0, f"absent : {token}"
    s, e = _div_bounds(t, i, anchor)
    return t[:s] + t[e:]

def center_hero(t):
    t = t.replace('padding: 150px 32px 0 32px; display: flex; flex-direction: column; gap: 22px; max-width: 1280px;">',
                  'padding: 150px 32px 0 32px; display: flex; flex-direction: column; gap: 22px; max-width: 1280px; align-items: center; text-align: center;">')
    return t

def common_home(t, page):
    t = swap_imgs(t); t = purge_common(t)
    # rating hero
    while "876 avis" in t:
        try:
            t = rm_around(t, "876 avis", '<div style="display: flex; align-items: center; gap: 1')
        except AssertionError:
            t = rm_around(t, "876 avis", '<div style="display: flex; align-items: center; gap:')
    # chips vidéo
    for tok in ["Sans son · 18 s en boucle", "Il saute, le poteau ne bouge pas · 9 s", "Sans son · 18 s", "9 s · sans son", "· 9 s"]:
        while tok in t:
            t = rm_around(t, tok, '<div style="position: absolute')
    # trust chip délai
    t = t.replace("Expédié de France, 2 à 9 jours*", "Expédié de France*")
    # footnote barré
    t = re.sub(r'<div style="[^"]*">Prix de référence barré[^<]*</div>', '', t)
    # accompagnement / différence
    t = t.replace("Le guide des 7 premiers jours inclus, et un service client qui répond sous 24 h ouvrées*.",
                  "Un service client joignable par e-mail, qui répond. Et une page Livraison qui dit comment votre commande est préparée.")
    t = t.replace("Expédié de France en 2 à 9 jours*, satisfait ou remboursé 30 jours, prix TTC sans frais cachés.",
                  "Expédié de France*, satisfait ou remboursé 30 jours, prix TTC sans frais cachés.")
    # newsletter
    t = re.sub(r'<div style="flex-grow: 1; border: 1px solid #E2D7C3;[^"]*">votre@email\.fr</div>\s*<div style="background: #2B1F14;[^"]*">S\'inscrire</div>', NL, t)
    t = t.replace('>Découvrir la démarche</div>', '>Découvrir la démarche</a>')
    t = re.sub(r'<div style="([^"]*)">Découvrir la démarche</a>', r'<a href="/pages/notre-histoire" style="\1 display: inline-block;">Découvrir la démarche</a>', t)
    # liens réels
    t = t.replace('>Je découvre Le Massif</div>', '>Je découvre Le Massif</a>')
    t = t.replace('<div style="background: #FDFBF7; color: #2B1F14; padding: 17px 30px; border-radius: 4px; font-size: 15.5px; font-weight: 700;">Je découvre Le Massif</a>',
                  '<a href="/products/le-massif" style="background: #FDFBF7; color: #2B1F14; padding: 17px 30px; border-radius: 4px; font-size: 15.5px; font-weight: 700; display: inline-block;">Je découvre Le Massif</a>')
    t = t.replace('>Lire le guide</div>', '>Lire le guide</a>')
    t = t.replace('<div style="background: #2B1F14; color: #F5EFE6; padding: 14px 24px; border-radius: 8px; font-size: 14px; font-weight: 700;">Lire le guide</a>',
                  '<a href="/pages/guide-maine-coon" style="background: #2B1F14; color: #F5EFE6; padding: 14px 24px; border-radius: 8px; font-size: 14px; font-weight: 700; display: inline-block;">Lire le guide</a>')
    return t

# ═══ DESKTOP ═══
order, bl = blocks("Accueil")
hero = bl["Hero plein écran, header transparent par-dessus"]
# retirer le header transparent embarqué
i = hero.find("<!-- Header transparent -->")
j = hero.find("<!-- Contenu hero, aligné gauche -->")
hero = hero[:i] + hero[j:]
keep = [hero] + [bl[n] for n in ["Bande USP", "Collections", "Le catalogue, achetable depuis l'accueil",
                                "Différenciation", "Ce qui fait la différence", "Guide teaser", "Email"]]
t = "\n".join(keep)
t = common_home(t, "accueil-desktop")
t = t.replace("Arbre en bois*, 165 cm, cinq niveaux, niche et perchoir", "Arbre en bois*, réglable 144 à 180 cm, niche et perchoirs")

# liens collections + catalogue
import re as _re
def linkify_card(t, title, url):
    # enveloppe la carte collection : ancre plein cadre + position:relative sur le conteneur
    import sys as _s; _s.path.insert(0, SP)
    from builder_common import _div_bounds as _db
    label = f'<span style="font-size: 17px; font-weight: 700;">{title}</span>'
    i = t.find(label)
    if i < 0: return t
    s_, e_ = _db(t, i, '<div style="position: relative')
    seg = t[s_:e_]
    seg = seg[:seg.rfind('</div>')] + f'<a href="{url}" style="position:absolute; inset:0; z-index:2;" aria-label="{title}"></a></div>'
    return t[:s_] + seg + t[e_:]
t = linkify_card(t, "Arbres à chat", "/collections/arbres-a-chat")
t = linkify_card(t, "Griffoirs", "/collections/griffoirs")
t = linkify_card(t, "Arbres muraux", "/collections/arbres-muraux")
t = t.replace('<a href="#" style="font-size: 14.5px; font-weight: 600; white-space: nowrap;">Voir tout le catalogue →</a>',
              '<a href="/collections/arbres-a-chat" style="font-size: 14.5px; font-weight: 600; white-space: nowrap;">Voir tout le catalogue →</a>')

def card_overlay(t, label_html, url):
    from builder_common import _div_bounds as _db
    i = t.find(label_html)
    if i < 0: return t
    s_, e_ = _db(t, i, '<div style="background: #FDFBF7; border-radius:')
    seg = t[s_:e_]
    seg = seg.replace('<div style="', '<div style="position: relative; ', 1)
    seg = seg[:seg.rfind('</div>')] + f'<a href="{url}" style="position:absolute; inset:0; z-index:2;" aria-label="Le Massif"></a></div>'
    return t[:s_] + seg + t[e_:]
open(f"{SP}/theme_out/desk_accueil.html", "w", encoding="utf-8").write(t)
try:
    scan(t, "accueil-desktop")
    print("desktop accueil OK :", len(t))
except SystemExit as e:
    print(e)
    for tok in str(e).split(": ")[1].strip("[]'").split("', '"):
        i = t.find(tok)
        c = 0
        while i >= 0 and c < 3:
            print(f"\n― {tok} @{i}:", repr(t[max(0,i-200):i+120])[-320:]); i = t.find(tok, i+1); c += 1


# ═══ MOBILE ═══
order_m, bm = blocks("MobileAccueil")
hero_m = bm["Hero plein écran, texte posé en bas sur le dégradé"]
keep_m = [hero_m] + [bm[n] for n in ["Rassurances sous le hero", "Bande USP, deux par ligne", "Collections",
    "Catalogue achetable, deux colonnes", "Pourquoi le bois", "Ce qui fait la différence", "Guide teaser", "Email"]]
t = "\n".join(keep_m)
t = common_home(t, "accueil-mobile")
t = t.replace("Arbre en bois*, 165 cm, cinq niveaux, niche et perchoir", "Arbre en bois*, réglable 144 à 180 cm, niche et perchoirs")
t = t.replace("Bois*, 165 cm, cinq niveaux", "Bois*, réglable 144 à 180 cm")
t = linkify_card(t, "Arbres à chat", "/collections/arbres-a-chat")
t = linkify_card(t, "Griffoirs", "/collections/griffoirs")
t = linkify_card(t, "Arbres muraux", "/collections/arbres-muraux")
t = t.replace('href="#"', 'href="/collections/arbres-a-chat"')
try:
    scan(t, "accueil-mobile")
    open(f"{SP}/theme_out/mob_accueil.html", "w", encoding="utf-8").write(t)
    print("mobile accueil OK :", len(t))
except SystemExit as e:
    print(e)
    for tok in str(e).split(": ")[1].strip("[]'").split("', '"):
        i = t.find(tok); c = 0
        while i >= 0 and c < 3:
            print(f"\n― {tok} @{i}:", repr(t[max(0,i-200):i+120])[-320:]); i = t.find(tok, i+1); c += 1
