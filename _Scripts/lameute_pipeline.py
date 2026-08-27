#!/usr/bin/env python3
"""lameute_pipeline.py — La Meute (app.lameuteecom.com) : leçon -> transcript.

La formation a demenage de Skool vers une plateforme maison (Next.js, video sur
Bunny Stream) et a ete refondue en arbre a deux branches (SEO / Google Ads).
Ce module fait le meme travail que `skool_pipeline.py` pour cette nouvelle source,
et refuse de retranscrire ce que Skool avait deja donne.

Cle de non-retranscription : titre normalise + duree a +/- 3 s. La refonte a
re-uploade les memes fichiers (memes durees a la seconde) — seules les leçons
reellement tournees depuis meritent un passage Whisper.

Entree  : raw/la-meute-app/_inventaire.json  (module, titre, duree, URL signee)
Sortie  : raw/transcripts/<date>-<slug>.md

Usage :
  lameute_pipeline.py plan   [--module "Google Ads"]
  lameute_pipeline.py run    [--module "Google Ads"] [--visual] [--limit N] [--dry-run]

Les URL Bunny sont signees et expirent (~24 h) : reprendre l'inventaire avant un run.
"""

import argparse
import difflib
import json
import os
import re
import sys
import tempfile
import time
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import skool_pipeline as sk  # meme telechargement, meme Whisper, meme srt2md

BRAIN = Path(__file__).resolve().parent.parent
SRC = BRAIN / "raw" / "la-meute-app"
INVENTAIRE = SRC / "_inventaire.json"
FRAMES_DIR = SRC / "frames"
OUT_DIR = BRAIN / "raw" / "transcripts"
REFERER = "https://app.lameuteecom.com/"
STATE = os.environ.get("LAMEUTE_STATE")   # session Playwright, pour rafraichir une URL expiree
TOLERANCE_DUREE_S = 3     # meme video re-uploadee : l'encodage bouge d'une seconde ou deux
SEGMENTS_PARALLELES = 8   # le CDN plafonne par connexion, pas par client
PROXIMITE_TITRE = 0.80    # « avant de se lancer » / « avant de te lancer » : meme leçon

# Modules ou le geste a l'ecran porte l'information (parametrages, outils).
MODULES_VISUELS = (
    "Recherche de Niche", "Veille Concurrentielle", "Sourcing", "SEO On-Site",
    "Créer sa boutique", "Blogs", "Netlinking", "Google Ads",
    "Intelligence Artificielle", "Retargeting", "Pinterest", "Passage en marque",
)


def norm_titre(t):
    """Cle de comparaison d'un titre entre les deux versions de la formation.

    Les memes leçons ont ete renumerotees, ponctuees autrement (& / et,
    apostrophe typographique) et parfois marquees « (NOUVEAU) ».
    """
    t = t.replace("’", "'").replace("&", " et ")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\(\s*nouveau\s*\)", " ", t)
    t = re.sub(r"^\s*\d+(\.\d+)?\s*[.)\-–]?\s*", "", t)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def slug_lecon(l):
    return "la-meute-app-%02d-%s-%02d-%s" % (
        l["module_ordre"], sk.slugify(l["module"], 28),
        l["order"] + 1, sk.slugify(re.sub(r"^\s*\d+(\.\d+)?\s*[.)\-–]\s*", "", l["titre"]), 40),
    )


def sans_video(l):
    return bool(l.get("isText") or l.get("isQuiz")) or not l.get("url")


def apparie_ancien(lecon, anciens):
    """L'ancien transcript qui porte DEJA cette video, ou None.

    Titre seul ne suffit pas : la formation reprend des titres en changeant le
    contenu. Duree seule non plus : deux leçons peuvent durer pareil.
    """
    d = lecon.get("duree_s")
    if not d:
        return None
    cle = norm_titre(lecon["titre"])
    proche = None
    for a in anciens:
        da = a.get("duree_s")
        if not da or abs(da - d) > TOLERANCE_DUREE_S:
            continue
        cle_a = norm_titre(a["titre"])
        if cle_a == cle:
            return a
        # La duree seule ne prouve rien : deux leçons etrangeres peuvent durer
        # pareil. Elle ne tranche qu'accompagnee d'un titre voisin.
        if difflib.SequenceMatcher(None, cle, cle_a).ratio() >= PROXIMITE_TITRE:
            proche = proche or a
    return proche


def durees_transcrites():
    """Les durees des transcripts REELLEMENT produits, en secondes.

    `charge_anciens()` lit l'inventaire Skool : il dit qu'une video EXISTAIT,
    pas qu'elle a ete capturee. Une leçon presente sur Skool mais jamais passee
    par Whisper etait donc classee « deja couverte » et disparaissait du plan —
    un trou invisible (cas releve le 2026-08-27 : « Bay' As Salam », 50 min).
    """
    durees = set()
    for f in OUT_DIR.glob("*.md"):
        m = re.search(r"duree:\s*(\d+):(\d+):(\d+)", f.read_text(encoding="utf-8")[:1200])
        if m:
            h, mn, s = (int(x) for x in m.groups())
            durees.add(h * 3600 + mn * 60 + s)
    return durees


def plan(lecons, anciens):
    """Trie les leçons en trois paniers : a transcrire, deja couvert, sans video."""
    res = {"a_transcrire": [], "deja_couvert": [], "sans_video": [], "doublon_interne": []}
    faits = durees_transcrites()
    vus = {}   # bunnyVideoId -> leçon retenue : la refonte range la meme video
               # dans deux modules (branche Ads et module amont)
    for l in lecons:
        if sans_video(l):
            res["sans_video"].append(l)
            continue
        bunny = l.get("bunny")
        if bunny and bunny in vus:
            res["doublon_interne"].append({"lecon": l, "retenu": vus[bunny]})
            continue
        ancien = apparie_ancien(l, anciens)
        # « Existait sur Skool » ne vaut pas « a ete transcrit » : on ne classe
        # en deja-couvert que si un transcript porte reellement cette duree.
        if ancien and any(abs(d - l["duree_s"]) <= TOLERANCE_DUREE_S for d in faits):
            res["deja_couvert"].append({"lecon": l, "ancien": ancien})
        else:
            if ancien:
                l = dict(l, _orphelin=ancien["titre"])
            res["a_transcrire"].append(l)
        if bunny:
            vus[bunny] = l
    return res


def url_lecon(l):
    return f"https://app.lameuteecom.com/formation/{l['id']}" if l.get("id") else ""


def entete_md(l, mots, frames):
    """Frontmatter + titre du transcript. L'URL signee Bunny n'y entre jamais :
    elle expire en 24 h et ne prouve rien — c'est l'URL de la leçon qui trace."""
    slug = slug_lecon(l)
    lignes = [
        "---",
        "type: transcript",
        f'title: "{sk.esc(l["titre"])}"',
        f'module: "{sk.esc(l["module"])}"',
        'source: "La Meute — app.lameuteecom.com"',
        f'source_url: "{url_lecon(l)}"',
        f"duree: {sk.hms(l['duree_s'] or 0)}",
        f"capture: {date.today():%Y-%m-%d}",
        f"methode: whisper ({sk.MODEL.split('/')[-1]})"
        + (f" + {len(frames)} images cles" if frames else ""),
        f"mots: {mots}",
        "tags: [ecom, raw, transcript, la-meute-app]",
        "---",
        "",
        f"# {l['titre']}",
        "",
        f"> {l['module']} · leçon {l['order'] + 1} · {sk.hms(l['duree_s'] or 0)}",
        "",
    ]
    if frames:
        lignes += [
            f"> [!note] Couche visuelle — {len(frames)} images cles dans "
            f"`raw/la-meute-app/frames/{slug}/`",
            "> Non encore decrites : la lecture des gestes et des valeurs saisies "
            "se fait a l'ingest, module par module.",
            "",
        ]
    return lignes


def charge_inventaire():
    if not INVENTAIRE.exists():
        sys.exit(f"inventaire absent : {INVENTAIRE}\n"
                 "  -> relancer l'enumeration depuis le navigateur connecte (URL Bunny signees)")
    return json.loads(INVENTAIRE.read_text())


def charge_anciens():
    """Les leçons du temps de Skool, pour ne pas retranscrire deux fois la meme video."""
    vieux = BRAIN / "raw" / "skool-la-meute" / "_inventaire.json"
    if not vieux.exists():
        return []
    return json.loads(vieux.read_text())["lecons"]


def est_visuel(module):
    return any(k.lower() in module.lower() for k in MODULES_VISUELS)


def deja_fait(l):
    return next(OUT_DIR.glob(f"*-{slug_lecon(l)}.md"), None)


def choisit_variante(master, visuel):
    """La qualite a tirer : la plus haute pour lire l'ecran, la plus basse pour la voix."""
    variantes = []
    for res, chemin in re.findall(r'RESOLUTION=(\d+)x(?:\d+)[^\n]*\n([^\n#]+)', master):
        nom = chemin.strip().split("/")[0]
        variantes.append((int(res), nom))
    if not variantes:
        return None
    return (max if visuel else min)(variantes)[1]


def segments(texte, url_variante_signee):
    """Les segments d'une playlist, en URL absolues SIGNEES.

    Bunny valide chaque requete separement : les segments sont relatifs dans la
    playlist, et sans le token recolle ils repondent 403. Ni yt-dlp ni ffmpeg ne
    propagent la query string — on la recolle nous-memes, et on tire les segments
    a la main (ffmpeg n'envoie pas non plus le Referer aux requetes enfants).
    """
    base = url_variante_signee.rsplit("/", 1)[0]
    requete = "?" + url_variante_signee.split("?", 1)[1]
    out = []
    for l in texte.splitlines():
        nu = l.strip()
        if not nu or nu.startswith("#"):
            continue
        out.append(nu if nu.startswith("http") else f"{base}/{nu}{requete}")
    return out


def reessaie(action, essais=6, pause=5):
    """Rejoue `action` jusqu'a `essais` fois, en espacant de plus en plus.

    Deux pannes distinctes a absorber : le CDN qui lache un segment (Errno 54),
    et la connexion qui tombe (Errno 8, DNS). La nuit du 2026-08-27, une coupure
    reseau a fait echouer 70 leçons d'affilee parce que les reprises tenaient sur
    12 secondes. Avec 6 essais espaces de 5 s a 30 s, on couvre ~1 min 45 de trou.
    """
    for n in range(1, essais + 1):
        try:
            return action()
        except Exception:
            if n == essais:
                raise
            if pause:
                time.sleep(pause * n)


def _http(url):
    """GET texte, avec reprises : une coupure DNS ou reseau ne doit pas couter une leçon."""
    def tire():
        req = urllib.request.Request(
            url, headers={"Referer": REFERER, "User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=60).read().decode()
    return reessaie(tire)


def telecharge(url, dest, visuel):
    """Tire la video Bunny segment par segment, puis remuxe.

    Le Referer est obligatoire a chaque requete et ffmpeg ne le transmet pas aux
    segments d'un HLS : on telecharge nous-memes, on concatene le flux TS, et on
    laisse ffmpeg ne faire que le remux (aucun re-encodage).
    """
    try:
        master = _http(url)
        qualite = choisit_variante(master, visuel)
        if not qualite:
            return None, "aucune variante dans la playlist maitre"
        base, requete = url.split("playlist.m3u8")
        url_var = f"{base}{qualite}/video.m3u8{requete}"
        liste = segments(_http(url_var), url_var)
        if not liste:
            return None, "playlist sans segment"
    except Exception as e:
        code = getattr(e, "code", None)
        return None, f"playlist inaccessible ({code or e})" + (
            "  — session expiree, refaire l'enumeration" if code == 403 else "")

    # Un segment a la fois plafonne a ~0,8 Mo/s (limite par connexion du CDN) :
    # 6 h de video mettraient deux heures a descendre. On tire en parallele,
    # on ecrit dans l'ordre — un flux TS concatene hors sequence est illisible.
    brut = dest.with_suffix(".ts")

    def tire(seg):
        req = urllib.request.Request(
            seg, headers={"Referer": REFERER, "User-Agent": "Mozilla/5.0"})
        return reessaie(lambda: urllib.request.urlopen(req, timeout=120).read())

    try:
        with open(brut, "wb") as f, ThreadPoolExecutor(max_workers=SEGMENTS_PARALLELES) as ex:
            for morceau in ex.map(tire, liste):
                f.write(morceau)
    except Exception as e:
        return None, f"segments ({len(liste)}) : {getattr(e, 'code', None) or e}"

    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(brut), "-c", "copy"]
    if not visuel:
        cmd += ["-vn"]
    cmd += ["-y", str(dest)]
    r = sk.run(cmd)
    brut.unlink(missing_ok=True)
    if r.returncode != 0 or not dest.exists():
        err = (r.stderr or "").strip().splitlines()
        return None, err[-1] if err else "ffmpeg muet"
    return dest, None


def url_rafraichie(l):
    """Redemande une URL signee pour une leçon, et la note dans l'inventaire."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import lameute_enum as le
        neuve = le.url_fraiche(l["id"], STATE)
    except Exception as e:
        print(f"   (rafraichissement impossible : {str(e)[:60]})", flush=True)
        return None
    if neuve and INVENTAIRE.exists():
        inv = json.loads(INVENTAIRE.read_text())
        for x in inv:
            if x["id"] == l["id"]:
                x["url"] = neuve
        INVENTAIRE.write_text(json.dumps(inv, ensure_ascii=False, indent=1))
    return neuve


def traite(l, visuel, dry):
    slug = slug_lecon(l)
    if (existant := deja_fait(l)):
        return "saute", existant.name
    if dry:
        return "prevu", f"{slug} ({'visuel+audio' if visuel else 'audio'}, {l.get('duree_s')}s)"
    if not l.get("url"):
        return "echec", "pas d'URL video"

    tmp = Path(tempfile.mkdtemp(prefix="lameute_"))
    try:
        media, err = telecharge(l["url"], tmp / ("v.mp4" if visuel else "a.mp4"), visuel)
        if err and "403" in err and STATE:
            # Les tokens Bunny ne durent que ~3 h : sur un module long, ceux de
            # l'enumeration expirent en cours de route. On en redemande un pour
            # cette leçon precise plutot que de perdre le lot.
            neuve = url_rafraichie(l)
            if neuve:
                l["url"] = neuve
                media, err = telecharge(neuve, tmp / ("v.mp4" if visuel else "a.mp4"), visuel)
        if err:
            return "echec", err
        frames = sk.images_cles(media, FRAMES_DIR / slug) if visuel else []
        srt, err = sk.transcrit(media, tmp)
        if err:
            return "echec", err
        corps = sk.run([sys.executable, str(sk.SRT2MD), str(srt)]).stdout.strip()
        if not corps:
            return "echec", "transcript vide"

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / f"{date.today():%Y-%m-%d}-{slug}.md"
        out.write_text("\n".join(entete_md(l, len(corps.split()), frames)) + corps + "\n")
        if frames:
            (FRAMES_DIR / slug / "_frames.json").write_text(json.dumps({
                "lecon": l["titre"], "module": l["module"], "slug": slug,
                "transcript": out.name,
                "images": [{"seconde": s, "hms": sk.hms(s), "fichier": Path(p).name}
                           for s, p in frames],
            }, ensure_ascii=False, indent=2))
        return "ok", f"{out.name} ({len(corps.split())} mots" + \
                     (f", {len(frames)} images)" if frames else ")")
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("commande", choices=["plan", "run"])
    ap.add_argument("--module", action="append", default=[],
                    help="limiter a ce(s) module(s) (repetable)")
    ap.add_argument("--visual", action="store_true", help="forcer la couche visuelle")
    ap.add_argument("--audio", action="store_true", help="forcer l'audio seul")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    lecons = charge_inventaire()
    if a.module:
        lecons = [l for l in lecons if l["module"] in a.module]
    p = plan(lecons, charge_anciens())

    if a.commande == "plan":
        print(f"{len(lecons)} leçons | a transcrire {len(p['a_transcrire'])} | "
              f"deja couvert {len(p['deja_couvert'])} | doublon interne "
              f"{len(p['doublon_interne'])} | sans video {len(p['sans_video'])}")
        heures = sum(l.get("duree_s") or 0 for l in p["a_transcrire"]) / 3600
        print(f"a transcrire : {heures:.1f} h")
        for l in p["a_transcrire"]:
            d = l.get("duree_s") or 0
            print(f"  + {l['module']:<26} {d // 60:>3}m{d % 60:02d}  {l['titre']}")
        for c in p["deja_couvert"]:
            print(f"  = {c['lecon']['titre']}  <- deja transcrit : {c['ancien']['titre']}")
        for d in p["doublon_interne"]:
            print(f"  ~ {d['lecon']['module']} / {d['lecon']['titre']}"
                  f"  <- meme video que {d['retenu']['module']}")
        return

    cible = p["a_transcrire"][:a.limit] if a.limit else p["a_transcrire"]
    for i, l in enumerate(cible, 1):
        visuel = a.visual or (est_visuel(l["module"]) and not a.audio)
        etat, detail = traite(l, visuel, a.dry_run)
        print(f"[{i}/{len(cible)}] {etat:<6} {detail}", flush=True)


if __name__ == "__main__":
    main()
