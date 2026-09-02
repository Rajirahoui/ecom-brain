#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie que sections/ch-fiche.liquid porte l'etat cible de la maquette v6.

Usage : python3 verif_fiche.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).parent / "sections" / "ch-fiche.liquid"
S = SRC.read_text(encoding="utf-8")
COUPE = S.index('<div class="ch-mob"')
DESK, MOB = S[:COUPE], S[COUPE:]

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("h1 a 27 px")
def _h1():
    t = re.findall(r"<h1 style=\"[^\"]*font-size: ([\d.]+)px", DESK)
    assert t == ["27"], f"tailles h1 trouvees : {t}"


@check("titre mobile a 27 px")
def _h1_mob():
    t = re.findall(r"font-size: ([\d.]+)px[^\"]*\" role=\"heading\" aria-level=\"1\"", MOB)
    assert t == ["27"], f"tailles titre mobile : {t}"


@check("accroche Du bois retiree des deux branches")
def _accroche():
    assert "Du bois, pas du carton" not in S, "l'accroche est encore la"


@check("prix a 21 px desktop et 19 px mobile")
def _prix():
    pat = r"font-size: ([\d.]+)px; color: #2B1F14;\">\{\{ product\.selected"
    d = re.findall(pat, DESK)
    m = re.findall(pat, MOB)
    assert d == ["21"], f"prix desktop : {d}"
    assert m == ["19"], f"prix mobile : {m}"


@check("mention En stock sur la ligne du prix, deux branches")
def _stock():
    assert DESK.count("En stock") == 1, "En stock absent ou double en desktop"
    assert MOB.count("En stock") == 1, "En stock absent ou double en mobile"


TITRES = [
    "à chaque étage son usage",
    "bois, sisal et finitions",
    "Où Chateliers gagne",
    "Questions fréquentes sur cet arbre à chat",
]


@check("longevite et dimensions supprimees des deux branches")
def _supprimees():
    for mort in ("id=\"ch-sisal\"", "id=\"ch-dimension\"", "SOUS LE SISAL",
                 "La longévité", "Les dimensions vraies"):
        assert mort not in S, f"{mort} est encore la"


@check("quatre sections, dans l'ordre, en desktop")
def _ordre_desk():
    pos = [DESK.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre desktop casse : {pos}"


@check("quatre sections, dans l'ordre, en mobile")
def _ordre_mob():
    pos = [MOB.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre mobile casse : {pos}"


SECTIONS = ["à chaque étage son usage", "bois, sisal et finitions",
            "Où Chateliers gagne", "Questions fréquentes sur cet arbre à chat"]


def bandes_de_section(t):
    """[(fond, padding)] des quatre bandes de section, dans l'ordre du document.

    Une bande de section est un div a fond plein qui contient un titre de section.
    Ce filtre ecarte la bande du pied de page et les cartes interieures.
    """
    out = []
    for m in re.finditer(r"<div[^>]*background: (#[A-F0-9]{6}); padding: (\d+)px (\d+px);", t):
        if int(m.group(2)) < 40:          # sous 40 px de haut, c'est une carte, pas une bande
            continue
        seg = t[m.end():m.end() + 2600]
        if any(titre in seg for titre in SECTIONS):
            out.append((m.group(1), f"{m.group(2)}px {m.group(3)}"))
    return out


@check("h2 de section a 26 px partout")
def _h2():
    t = sorted(set(re.findall(r"<h2[^>]*font-size: ([\d.]+)px", S)))
    assert t == ["26"], f"tailles h2 : {t}"


@check("kickers a 11 px et en 600")
def _kickers():
    t = sorted(set(re.findall(r"font-size: ([\d.]+)px; font-weight: 600; letter-spacing: 0\.14em", S)))
    assert t == ["11"], f"tailles kicker : {t}"
    assert "font-weight: 700; letter-spacing: 0.14em" not in S, "un kicker est reste en 700"


@check("bandes desktop : 112 px et alternance sable creme")
def _bandes_desk():
    b = bandes_de_section(DESK)
    assert [x[1] for x in b] == ["112px 120px"] * 4, f"paddings desktop : {b}"
    assert [x[0] for x in b] == ["#EDE4D3", "#FDFBF7", "#EDE4D3", "#FDFBF7"], f"fonds desktop : {b}"


@check("bandes mobile : 72 px et alternance sable creme")
def _bandes_mob():
    b = bandes_de_section(MOB)
    assert [x[1] for x in b] == ["72px 20px"] * 4, f"paddings mobile : {b}"
    assert [x[0] for x in b] == ["#EDE4D3", "#FDFBF7", "#EDE4D3", "#FDFBF7"], f"fonds mobile : {b}"


@check("carte de la FAQ en beige, pas en creme")
def _carte_faq():
    for nom, t in (("desktop", DESK), ("mobile", MOB)):
        i = t.index("Questions fréquentes sur cet arbre à chat")
        assert "background: #F5EFE6" in t[i:i + 1400], f"carte FAQ {nom} confondue avec son fond"


COTES = [("Hauteur", "réglable, 144 à 180 cm"),
         ("Niche", "53 × 30 cm"),
         ("Colis", "88,5 × 47 × 29 cm, 22,2 kg"),
         ("Structure", "bois"),
         ("Expédition", "depuis la France")]

TITRE_MAT = "Un arbre à chat solide : bois, sisal et finitions"


@check("le titre matieres porte arbre a chat solide")
def _motcle():
    assert DESK.count(TITRE_MAT) == 1, "titre desktop non reloge"
    assert MOB.count(TITRE_MAT) == 1, "titre mobile non reloge"
    assert "Le Massif de plus près" not in S, "l'ancien titre subsiste"


@check("chapo anti XXL en tete de la section matieres, deux branches")
def _chapo():
    for nom, t in (("desktop", DESK), ("mobile", MOB)):
        i = t.find(TITRE_MAT)
        j = t.find("Le marché vend du « XXL »")
        assert j > i, f"chapo absent ou mal place en {nom}"
        assert j - i < 900, f"chapo trop loin du titre en {nom} ({j - i} caracteres)"


@check("cotes en tableau dans les deux sections matieres")
def _cotes():
    # la buybox garde sa ligne courte : la colonne d'achat est trop etroite
    # pour un tableau. Il en reste donc exactement deux, une par branche.
    n = S.count("Hauteur : réglable de 144 à 180 cm · Niche")
    assert n == 2, f"lignes a puces restantes : {n}, deux attendues (les deux buybox)"
    for cle, val in COTES:
        assert S.count(f">{cle}</span>") >= 2, f"ligne {cle} absente d'une branche"
        assert S.count(val) >= 2, f"valeur manquante dans une branche : {val}"


@check("contact marchand joignable depuis la fiche")
def _contact():
    n = S.count("mailto:contact@chateliers.com")
    assert n == 2, f"un mailto par branche attendu, trouve {n}"
    n = S.count("Retours, rétractation et contact")
    assert n == 2, f"accordeon des retours non renomme, trouve {n}"


@check("un lien produit naturel dans l'accordeon Les matieres")
def _lien_produit():
    n = S.count('href="/products/griffoir-vertical-42-cm-base-stable"')
    assert n == 2, f"un lien par branche attendu, trouve {n}"
    for nom, t in (("desktop", DESK), ("mobile", MOB)):
        i = t.index(">Les matières</span>")
        assert 'href="/products/' in t[i:i + 900], f"lien hors de l'accordeon en {nom}"


@check("galerie mobile carree pleine largeur, sans rail de vignettes")
def _galerie_mob():
    assert "data-ch-thumb data-idx" not in MOB, "le rail de vignettes mobile subsiste"
    assert "ChMobRail" in MOB, "le rail defilable a disparu"
    assert "height: 420px" not in MOB, "la galerie mobile est encore en 420 px de haut"
    carre = MOB.count("aspect-ratio: 1 / 1; flex: 0 0 100%")
    assert carre == 12, f"{carre} images carrees pleine largeur, 12 attendues"
    rail = re.search(r'<div id="ChMobRail" style="([^"]*)"', MOB)
    assert rail, "conteneur du rail introuvable"
    assert "gap:" not in rail.group(1), "gouttiere encore presente entre les images"
    assert "padding:" not in rail.group(1), "marge laterale encore presente"
    assert "border-radius: 12px; scroll-snap-align" not in MOB, "arrondi encore present sur les images"
    assert "358" not in MOB, "le pas du rail est encore code en dur a 358 px"


@check("bullets de buybox sur une ligne, deux branches")
def _bullets_une_ligne():
    """Budget mesure au navigateur le 2026-09-02 : la colonne de texte fait
    328 px a 16 px en mobile, soit 42 caracteres. Le desktop est plus large,
    c'est donc le mobile qui commande. Un bullet plus long passe sur deux
    lignes et casse le rythme de la buybox."""
    motif = re.compile(r'M4 12\.5l5 5L20 6\.5"></path></svg>'
                       r'<span><strong[^>]*>([^<]*)</strong>([^<]*)</span>')
    for nom, bloc in (("desktop", DESK), ("mobile", MOB)):
        trouves = motif.findall(bloc)
        assert len(trouves) >= 5, f"{nom} : {len(trouves)} bullets trouves, 5 au moins attendus"
        # la meme coche sert plus bas dans les accordeons : seuls les cinq
        # premiers de chaque branche sont les bullets de buybox
        for gras, suite in trouves[:5]:
            t = gras + suite
            assert len(t) <= 42, f"{nom} : {len(t)} caracteres, 42 au plus : {t}"


def _erreur_node(stderr):
    """La derniere ligne de node --check est sa banniere de version : inutile.
    On rend la ligne qui porte reellement l'erreur."""
    for ligne in stderr.splitlines():
        if "Error" in ligne:
            return ligne.strip()
    return stderr.strip().splitlines()[0] if stderr.strip() else "erreur muette"


def _scripts_invalides(src):
    """Rend [(numero, message)] pour chaque bloc <script> qui ne parse pas."""
    import subprocess
    import tempfile
    rates = []
    for i, b in enumerate(re.findall(r"<script>(.*?)</script>", src, re.S)):
        b = re.sub(r"\{\{.*?\}\}", "0", b)          # les sorties Liquid deviennent des valeurs
        b = re.sub(r"\{%.*?%\}", "", b)
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(b); chemin = f.name
        r = subprocess.run(["node", "--check", chemin], capture_output=True, text=True)
        if r.returncode != 0:
            rates.append((i + 1, _erreur_node(r.stderr)))
    return rates


@check("les scripts de la fiche sont du JavaScript valide")
def _scripts_valides():
    """Le nettoyage d'asterisques du 02/09 a mange deux multiplications JS et
    tue les scripts en SyntaxError. Chaque bloc <script> passe par node --check."""
    assert re.search(r"<script>", S), "aucun bloc script trouve"
    rates = _scripts_invalides(S)
    assert not rates, "; ".join(f"script {i} : {m}" for i, m in rates)


def _balises_coupees(src):
    """Rend les balises fermantes ou un endif/endfor a ete avale dans le chevron.

    `</div{% endif %}>` rend `</div>` quand la condition est vraie, mais laisse
    un `>` orphelin en clair sur la page quand elle est fausse. Le defaut dort
    tant que la condition tient, et sort le jour ou le produit passe en DRAFT."""
    return re.findall(r"</[a-z]+\{%\s*end(?:if|for)\s*%\}>", src)


@check("aucun endif avale dans une balise fermante")
def _pas_de_balise_coupee():
    c = _balises_coupees(S)
    assert not c, f"{len(c)} balise(s) coupee(s), un > s'affichera en clair : {c[0]}"


def _formules_orphelines(src):
    """Rend les variantes proposees dans le bloc formule que le JS ne rend pas
    cliquables, faute d'etre listees dans LIVE.

    Une ligne affichee mais absente de LIVE se voit, ne se clique pas, et le
    panier part sur la variante d'a cote : le client croit prendre le bundle
    et repart avec l'arbre seul."""
    m = re.search(r"var LIVE = \[(.*?)\];", src)
    if not m:
        return ["bloc LIVE introuvable"]
    live = set(re.findall(r"\{\{\s*(.*?)\s*\}\}", m.group(1)))
    rendues = set(re.findall(r'data-ch-var="\{\{\s*(.*?)\s*\}\}"', src))
    return sorted(rendues - live)


@check("chaque formule affichee est cliquable (couverte par LIVE)")
def _formules_cliquables():
    o = _formules_orphelines(S)
    assert not o, f"variante(s) affichee(s) hors de LIVE, donc mortes au clic : {o}"


@check("images ouvrables en grand, deux branches")
def _lightbox():
    assert S.count('id="ChZoom"') == 1, "une seule visionneuse attendue"
    d = len(re.findall(r"<img[^>]*data-ch-zoom", DESK))
    m = len(re.findall(r"<img[^>]*data-ch-zoom", MOB))
    assert d >= 12, f"desktop : {d} images cliquables, 12 au moins attendues"
    assert m >= 12, f"mobile : {m} images cliquables, 12 au moins attendues"
    assert "ChZoomFermer" in S, "pas de bouton de fermeture"


def main():
    rate = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok    {nom}")
        except AssertionError as e:
            rate += 1
            print(f"  RATE  {nom} : {e}")
        except Exception as e:
            rate += 1
            print(f"  RATE  {nom} : {type(e).__name__} : {e}")
    print(f"{len(CHECKS) - rate}/{len(CHECKS)} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
