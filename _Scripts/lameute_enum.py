#!/usr/bin/env python3
"""lameute_enum.py — enumere le curriculum de app.lameuteecom.com.

La plateforme est un Next.js sans API publique : le curriculum complet (modules,
leçons, ids) est serialise dans la charge RSC de n'importe quelle page de leçon
(`self.__next_f`). On lit ce flux, puis on ouvre chaque leçon pour recuperer son
URL Bunny SIGNEE (valable ~24 h) et sa duree reelle — la duree n'est pas dans le
curriculum (`durationSeconds` y est toujours nul).

Ecrit raw/la-meute-app/_inventaire.json, consomme par lameute_pipeline.py.

Prerequis : une session connectee sauvegardee (storage_state Playwright).

Usage :
  lameute_enum.py --state /chemin/storage_state.json [--module "Google Ads"] [--sans-duree]
"""

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

BRAIN = Path(__file__).resolve().parent.parent
SRC = BRAIN / "raw" / "la-meute-app"
INVENTAIRE = SRC / "_inventaire.json"
BASE = "https://app.lameuteecom.com"
REFERER = BASE + "/"
RE_BUNNY = re.compile(r'https://vz-[a-z0-9-]+\.b-cdn\.net/[0-9a-f-]+/playlist\.m3u8\?[^"\\\s]+')
RE_MODULE = re.compile(r'\{"id":"[^"]+","title":"(?:[^"\\]|\\.)*","displayOrder":\d+,"isRequiredUnlock"')


def _objets_json(flux, motif):
    """Decoupe les objets JSON complets qui commencent par `motif` dans un flux texte."""
    out = []
    for m in motif.finditer(flux):
        depth, instr, esc = 0, False, False
        for i in range(m.start(), len(flux)):
            c = flux[i]
            if instr:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    instr = False
                continue
            if c == '"':
                instr = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    try:
                        out.append(json.loads(flux[m.start():i + 1]))
                    except ValueError:
                        pass
                    break
    return out


def modules_depuis_flux(flux):
    """Les modules du curriculum, dedoublonnes par id, tries par displayOrder."""
    vus = {}
    for m in _objets_json(flux, RE_MODULE):
        vus[m["id"]] = m
    return sorted(vus.values(), key=lambda m: m["displayOrder"])


def aplatis(modules):
    """Une ligne par leçon, prete pour l'inventaire (duree et URL encore vides)."""
    lignes = []
    for m in modules:
        for l in (m.get("lessons") or []):
            lignes.append({
                "module": m["title"], "module_id": m["id"], "module_ordre": m["displayOrder"],
                "id": l["id"], "titre": l["title"], "order": l["displayOrder"],
                "section": l.get("sectionTitle"), "bunny": l.get("bunnyVideoId"),
                "isText": l.get("isTextLesson"), "isQuiz": l.get("isQuizLesson"),
                "cree_le": l.get("createdAt"), "url": None, "duree_s": None,
            })
    return lignes


def duree_depuis_playlist(texte):
    secondes = sum(float(x) for x in re.findall(r"#EXTINF:([\d.]+)", texte))
    return round(secondes) or None


def url_variante(url_playlist, qualite):
    """L'URL d'une variante (240p…) en gardant la signature de la playlist maitre."""
    base, requete = url_playlist.split("playlist.m3u8")
    return f"{base}{qualite}/video.m3u8{requete}"


def recupere_duree(url_playlist):
    if not url_playlist:
        return None
    req = urllib.request.Request(url_variante(url_playlist, "240p"),
                                 headers={"Referer": REFERER, "User-Agent": "Mozilla/5.0"})
    try:
        return duree_depuis_playlist(urllib.request.urlopen(req, timeout=30).read().decode())
    except Exception:
        return None


def enumere(state, modules_voulus=None, avec_duree=True, verbose=True):
    """Ouvre la formation avec une session connectee et rend l'inventaire complet."""
    from playwright.sync_api import sync_playwright  # dependance optionnelle : venv scratchpad

    with sync_playwright() as p:
        nav = p.chromium.launch(headless=True)
        ctx = nav.new_context(storage_state=state)
        page = ctx.new_page()
        page.goto(f"{BASE}/formation", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(3000)
        if "/login" in page.url:
            sys.exit("session expiree : refaire la connexion au navigateur")

        # Le curriculum complet ne vit pas sur /formation (qui ne porte que l'arbre)
        # mais dans la charge de n'importe quelle page de leçon : on en ouvre une.
        premiere = re.search(r'href="/formation/([0-9a-f-]{36})"', page.content())
        if not premiere:
            sys.exit("aucune leçon accessible depuis /formation")
        page.goto(f"{BASE}/formation/{premiere.group(1)}", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(3000)
        flux = page.evaluate("() => (self.__next_f||[]).map(x=>x&&x[1]).filter(Boolean).join('')")
        lecons = aplatis(modules_depuis_flux(flux or ""))
        if modules_voulus:
            lecons = [l for l in lecons if l["module"] in modules_voulus]
        if verbose:
            print(f"{len(lecons)} leçons a sonder", flush=True)

        for i, l in enumerate(lecons, 1):
            if l["isText"] or l["isQuiz"]:
                continue
            try:
                page.goto(f"{BASE}/formation/{l['id']}", wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(2200)
                html = page.content().replace("\\u0026", "&").replace("&amp;", "&")
                m = RE_BUNNY.search(html)
                l["url"] = m.group(0) if m else None
            except Exception as e:
                print(f"  err {l['titre'][:45]} : {str(e)[:60]}", flush=True)
            if avec_duree:
                l["duree_s"] = recupere_duree(l["url"])
            if verbose and i % 20 == 0:
                print(f"  {i}/{len(lecons)}", flush=True)
        nav.close()
    return lecons


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--state", required=True, help="storage_state.json d'une session connectee")
    ap.add_argument("--module", action="append", default=[])
    ap.add_argument("--sans-duree", action="store_true")
    ap.add_argument("--sortie", default=str(INVENTAIRE))
    a = ap.parse_args()

    lecons = enumere(a.state, a.module or None, avec_duree=not a.sans_duree)
    out = Path(a.sortie)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(lecons, ensure_ascii=False, indent=1))
    heures = sum(l.get("duree_s") or 0 for l in lecons) / 3600
    print(f"{len(lecons)} leçons ecrites dans {out} ({heures:.1f} h)")


if __name__ == "__main__":
    main()
