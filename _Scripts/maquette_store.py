#!/usr/bin/env python3
"""Vérifie les textes d'une maquette de store et capture ses pages en webp.

  python3 _Scripts/maquette_store.py verifier <dossier>
  python3 _Scripts/maquette_store.py capturer <dossier> --sortie <dir>
"""

import argparse
import base64
import functools
import http.server
import re
import shutil
import socket
import sys
import tempfile
import threading
import time
from html.parser import HTMLParser
from pathlib import Path

PAGES = ("accueil", "collection", "produit", "panier", "contenu")
LARGEURS = {"ordinateur": 1440, "telephone": 390}
MAX_OCTETS = 10 * 1024 * 1024
RUNTIME = Path(__file__).resolve().parent / "dc-runtime.js"

REGLES = (
    ("cadratin", r"—"),
    ("avis ou note chiffrée", r"\d[.,]\d\s*/\s*5|\b\d+\s*avis\b|\b\d+\s*étoiles?\b|\bnote de \d"),
    ("fausse rareté", r"\bplus que \d+\b|\bil (n['’]en )?reste (que )?\d+\b|\bdernières? pièces?\b|\bstock limité\b"),
    ("fausse urgence", r"\b\d{1,2}:\d{2}:\d{2}\b|\b(dans|plus que|encore)\s+\d{1,2}:\d{2}\b|\bse termine dans\b|\bdernières? heures?\b|\bfin (de l['’]offre )?dans\b"),
    ("texte provisoire", r"lorem ipsum|\bTODO\b|\bXXX\b|\[à compléter\]|(?-i:\[[A-ZÀ-Ü][A-ZÀ-Ü _]*\])"),
    ("formule bannie", r"ce que nous ne savons pas encore|ce qu['’]il a\b"),
)


def fautes(texte: str) -> list[str]:
    return [nom for nom, motif in REGLES if re.search(motif, texte, re.I)]


def fautes_rendu(nom: str, texte: str) -> list[str]:
    """Fautes du texte rendu par le navigateur (couvre le contenu venu des scripts)."""
    trouvees = fautes(texte)
    if "{{" in texte or "}}" in texte:  # liaison non résolue visible à l'écran
        trouvees.append("texte provisoire")
    return [f"{nom}: {f}" for f in dict.fromkeys(trouvees)]


def nom_capture(page: str, largeur: str) -> str:
    return f"{page}-{largeur}.webp"


def pages_attendues(dossier: Path) -> dict[str, tuple[Path | None, Path | None]]:
    def un(nom):
        p = Path(dossier) / nom
        return p if p.is_file() else None
    return {p: (un(f"{p.capitalize()}.dc.html"), un(f"{p.capitalize()}Mobile.dc.html")) for p in PAGES}


class _Texte(HTMLParser):
    """Texte visible avec sa ligne ; alt, title et placeholder inclus."""

    def __init__(self):
        super().__init__()
        self.morceaux, self._saut = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._saut += 1
        for k, v in attrs:
            if k in ("alt", "title", "placeholder") and v:
                self.morceaux.append((self.getpos()[0], v))

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._saut:
            self._saut -= 1

    def handle_data(self, data):
        if not self._saut and data.strip():
            self.morceaux.append((self.getpos()[0], data))


def verifier(dossier: Path) -> list[str]:
    sorties = []
    for page, couple in pages_attendues(dossier).items():
        for chemin, nom in zip(couple, (f"{page.capitalize()}.dc.html", f"{page.capitalize()}Mobile.dc.html")):
            if chemin is None:
                sorties.append(f"{nom}: page absente")
                continue
            p = _Texte()
            p.feed(chemin.read_text(encoding="utf-8"))
            for ligne, txt in p.morceaux:
                sorties += [f"{nom}:{ligne}: {f}" for f in fautes(txt)]
    return sorties


def _port_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


HAUTEUR_MAX = 16000


def _hauteur(chrome) -> int:
    return int(chrome.js("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)"))


def _webp(chrome, largeur: int, h: int, qualite: int) -> bytes:
    chrome.emulate(largeur, h, dpr=1, mobile=False)
    r = chrome.cmd("Page.captureScreenshot", format="webp", quality=qualite,
                   captureBeyondViewport=True, clip=dict(x=0, y=0, width=largeur, height=h, scale=1))
    return base64.b64decode(r["data"])


def capturer(dossier: Path, sortie: Path) -> tuple[list[str], list[str]]:
    from cdp_headless import Chrome

    statiques = [l for l in verifier(dossier) if not l.endswith("page absente")]
    if statiques:  # aucune capture tant que les sources ont des fautes
        return [], statiques
    support = Path(dossier) / "support.js"
    if not support.exists():
        if not RUNTIME.exists():
            raise FileNotFoundError(f"support.js introuvable et {RUNTIME} absent : récupérer dc-runtime.js (voir la recette)")
        shutil.copy(RUNTIME, support)
    sortie.mkdir(parents=True, exist_ok=True)
    manques, rendues = [], []
    serveur = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(_Silencieux, directory=str(dossier)))
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{serveur.server_address[1]}"
    profil = tempfile.mkdtemp(prefix="maquette-chrome-")
    chrome = None
    try:
        chrome = Chrome(port=_port_libre(), profile=profil)
        for page, couple in pages_attendues(dossier).items():
            for chemin, (cote, largeur) in zip(couple, LARGEURS.items()):
                nom = nom_capture(page, cote)
                court = nom.removesuffix(".webp")
                (sortie / nom).unlink(missing_ok=True)  # jamais de capture périmée
                if chemin is None:
                    manques.append(nom)
                    continue
                chrome.emulate(largeur, 900, dpr=1, mobile=False)
                chrome.goto(f"{base}/{chemin.name}", wait=1.0)
                taille, stable = -1, 0
                for _ in range(40):  # jusqu'à ~10 s : on attend que le rendu client se stabilise
                    t = chrome.js("document.body.innerText.length") or 0
                    stable = stable + 1 if t == taille and t > 0 else 0
                    taille = t
                    if stable >= 3:
                        break
                    time.sleep(0.25)
                texte = chrome.js("document.body.innerText") or ""
                fautes_page = fautes_rendu(court, texte)
                if not texte.strip():
                    fautes_page.append(f"{court}: texte rendu vide")
                for src in chrome.js("[...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src)") or []:
                    fautes_page.append(f"{court}: image non chargée {src}")
                h = _hauteur(chrome)
                if h > HAUTEUR_MAX:
                    fautes_page.append(f"{court}: page trop haute ({h} px)")
                rendues += fautes_page
                if fautes_page:
                    manques.append(nom)
                    continue
                for q in (80, 60):
                    data = _webp(chrome, largeur, h, q)
                    if len(data) <= MAX_OCTETS:
                        (sortie / nom).write_bytes(data)
                        break
                else:
                    manques.append(nom)
    finally:
        if chrome is not None:
            chrome.close()
        serveur.shutdown()
        shutil.rmtree(profil, ignore_errors=True)
    return manques, rendues


class _Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verifier").add_argument("dossier", type=Path)
    c = sub.add_parser("capturer")
    c.add_argument("dossier", type=Path)
    c.add_argument("--sortie", type=Path, required=True)
    a = ap.parse_args(argv)
    if a.cmd == "verifier":
        lignes = verifier(a.dossier)
    else:
        try:
            manques, rendues = capturer(a.dossier, a.sortie)
            lignes = rendues + [f"manque: {n}" for n in manques]
        except FileNotFoundError as e:
            print(e)
            return 1
    print("\n".join(lignes))
    return 1 if lignes else 0


if __name__ == "__main__":
    sys.exit(main())
