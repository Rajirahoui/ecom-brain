#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais du poids image mobile, sur pages servies.

Six controles. Les cinq premiers lisent le HTML servi et ne dependent d'aucun
navigateur. Le sixieme pese les images que le navigateur va chercher de toute
facon, c'est a dire toutes celles qui ne portent pas loading="lazy", en prenant
pour chacune le candidat srcset qu'un viewport de 412 px choisirait. C'est
exactement la grandeur que la passe fait baisser : une image lazy dans un bloc
display:none ne transfere rien, une image eager dans le meme bloc transfere tout.

Pieges evites, tous rencontres sur ce store :
- une page de moins de 20 Ko servie sans erreur est un 429 deguise
  (« Verifying your connection »), pas une page vide. Controle 1.
- sans en-tete Accept navigateur, le CDN sert la source en png ou jpeg et on
  mesure un poids qui n'existe pour personne.
- un apercu de theme injecte sa barre : 183 Ko de JS, 96 Ko de CSS et une police.
  Les octets images n'en dependent pas, mais le HTML oui : le seuil de 20 Ko du
  controle 1 reste valable, pas les comparaisons de poids total.

Lancement :
  python3 verif_poids_mobile.py --releve https://chateliers.com/ ...   (ecrit les seuils)
  python3 verif_poids_mobile.py https://chateliers.com/                (controle)
  python3 verif_poids_mobile.py --base "https://...?preview_theme_id=N"  (meme chemins, autre theme)
"""
import argparse
import gzip
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
    "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
)
ACCEPT_IMG = "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
VIEWPORT = 412
DPR = 2
HTML_MINI = 20_000

SEUILS = Path(__file__).with_name("verif_poids_mobile.seuils.json")


def _get(url, accept):
    req = urllib.request.Request(
        url, headers={"User-Agent": UA, "Accept": accept, "Accept-Encoding": "gzip"}
    )
    r = urllib.request.urlopen(req, timeout=60)
    b = r.read()
    if r.headers.get("Content-Encoding") == "gzip":
        b = gzip.decompress(b)
    return r.status, b


def _norm(u):
    u = html.unescape(u.strip())
    if u.startswith("//"):
        return "https:" + u
    if u.startswith("/"):
        return "https://chateliers.com" + u
    return u


def _balises(s):
    return re.findall(r"<img\b[^>]*>", s)


def _attr(t, nom):
    m = re.search(r'\b%s="([^"]*)"' % nom, t)
    return m.group(1) if m else None


def _besoin(sizes):
    """Largeur utile en pixels pour un viewport mobile, lue comme un navigateur.

    Un attribut sizes est une liste ordonnee : la PREMIERE entree dont la
    condition media s'applique gagne, et la derniere sans condition n'est qu'un
    repli desktop. Lire le repli au lieu de la condition mobile surestime le
    besoin et fait croire a un candidat plus lourd que celui reellement demande :
    sur le hero de l'accueil, sizes vaut "(max-width: 989px) 390px, 1440px", donc
    390 px et non 1440."""
    for entree in [e.strip() for e in sizes.split(",") if e.strip()]:
        media = re.match(r"\((max-width):\s*(\d+)px\)\s*(.+)$", entree)
        if media:
            if VIEWPORT <= int(media.group(2)):
                v = re.search(r"(\d+)px", media.group(3))
                if v:
                    return int(v.group(1)) * DPR
                vw = re.search(r"(\d+)vw", media.group(3))
                if vw:
                    return int(VIEWPORT * int(vw.group(1)) / 100) * DPR
            continue
        v = re.search(r"^(\d+)px$", entree)
        if v:
            return int(v.group(1)) * DPR
        vw = re.search(r"^(\d+)vw$", entree)
        if vw:
            return int(VIEWPORT * int(vw.group(1)) / 100) * DPR
    return VIEWPORT * DPR


def _candidat_mobile(t):
    """Rend l'URL qu'un viewport de 412 px a DPR 2 irait chercher.

    Sans srcset, c'est le src. Avec un srcset, c'est le plus petit candidat dont
    la largeur couvre le besoin, et a defaut le plus grand disponible : c'est la
    regle que suivent les navigateurs, et elle explique les paliers rates (une
    echelle qui saute de 352 a 832 fait prendre 832 pour un besoin de 400)."""
    src = _attr(t, "src")
    srcset = _attr(t, "srcset")
    if not srcset:
        return _norm(src) if src else None
    besoin = _besoin(_attr(t, "sizes") or "")
    cands = []
    for part in srcset.split(","):
        bout = part.strip().split()
        if len(bout) == 2 and bout[1].endswith("w"):
            try:
                cands.append((int(bout[1][:-1]), _norm(bout[0])))
            except ValueError:
                pass
    if not cands:
        return _norm(src) if src else None
    cands.sort()
    for largeur, u in cands:
        if largeur >= besoin:
            return u
    return cands[-1][1]


def _octets(url):
    try:
        _, b = _get(url, ACCEPT_IMG)
        return len(b)
    except Exception:
        return 0


def controler(url, seuil=None):
    """Rend (echecs, poids). echecs est une liste de chaines, vide si tout passe."""
    echecs = []
    statut, brut = _get(url, "text/html,application/xhtml+xml,*/*;q=0.8")
    s = brut.decode("utf-8", "replace")

    # 1. la page est reellement servie
    if statut != 200 or len(brut) < HTML_MINI:
        echecs.append(
            "1. page non servie : code %s, %d o. Sous %d o c'est un 429 deguise, "
            "pas une page vide." % (statut, len(brut), HTML_MINI)
        )
        return echecs, 0

    balises = _balises(s)

    # 2. aucune image du CDN sans parametre de largeur, hors SVG
    nus = []
    for t in balises:
        for u in filter(None, [_attr(t, "src")]):
            u = _norm(u)
            if "cdn.shopify.com" not in u and "/cdn/shop/files/" not in u:
                continue
            if u.split("?")[0].endswith(".svg"):
                continue
            if "width=" not in urllib.parse.urlparse(u).query:
                nus.append(u.rsplit("/", 1)[-1][:60])
    if nus:
        echecs.append("2. %d image(s) sans parametre width : %s" % (len(nus), sorted(set(nus))[:6]))

    # 3. le mega menu ne charge plus rien en eager
    mega = re.search(r'<div class="ch-mega[\s\S]{0,40000}?</div>\s*<div class="ch-mega-backdrop"', s)
    zone = mega.group(0) if mega else s
    eagers = [t for t in _balises(zone) if 'loading="eager"' in t]
    if eagers:
        echecs.append("3. %d image(s) en loading=eager dans le mega menu" % len(eagers))

    # 4. les deux images du tiroir sont lazy
    for fichier in ("chatelier-detail-menuiserie.png", "chatelier-massif-01-packshot.png"):
        pose = [t for t in balises if fichier in t and 'class="ch-so' not in t]
        tiroir = [t for t in pose if 'loading="lazy"' not in t and "decoding=" in t]
        if tiroir:
            echecs.append("4. %s est encore chargee sans lazy" % fichier)

    # 5. la bascule precede le markup qu'elle gouverne
    i_regle = s.find(".ch-root .ch-mob")
    i_markup = s.find('class="ch-mob"')
    if i_markup != -1 and (i_regle == -1 or i_regle > i_markup):
        echecs.append(
            "5. la regle de bascule arrive a l'octet %s alors que le markup commence a %s"
            % (i_regle, i_markup)
        )

    # 6. poids des images que le navigateur ira chercher quoi qu'il arrive
    urls = set()
    for t in balises:
        if 'loading="lazy"' in t:
            continue
        u = _candidat_mobile(t)
        if u and u.startswith("http") and "' +" not in u:
            urls.add(u)
    poids = sum(_octets(u) for u in sorted(urls))
    if seuil is not None and poids > seuil:
        echecs.append("6. poids image non differe %d o, au-dessus du releve d'avant %d o" % (poids, seuil))
    return echecs, poids


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("urls", nargs="*", help="pages a controler")
    ap.add_argument("--releve", action="store_true", help="ecrit les poids mesures comme seuils de reference")
    a = ap.parse_args(argv)

    seuils = {}
    if SEUILS.exists():
        seuils = json.loads(SEUILS.read_text(encoding="utf-8"))

    total_echecs = 0
    releve = {}
    for url in a.urls:
        chemin = urllib.parse.urlparse(url).path or "/"
        echecs, poids = controler(url, None if a.releve else seuils.get(chemin))
        releve[chemin] = poids
        marque = "OK  " if not echecs else "ROUGE"
        print("%s %-52s poids image non differe : %d o" % (marque, chemin, poids))
        for e in echecs:
            print("      %s" % e)
        total_echecs += len(echecs)

    if a.releve:
        seuils.update(releve)
        SEUILS.write_text(json.dumps(seuils, indent=1, ensure_ascii=False), encoding="utf-8")
        print("\nseuils ecrits dans %s" % SEUILS.name)
        return 0

    print("\n%d echec(s)" % total_echecs)
    return 1 if total_echecs else 0


if __name__ == "__main__":
    sys.exit(main())
