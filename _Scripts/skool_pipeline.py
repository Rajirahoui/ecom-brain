#!/usr/bin/env python3
"""skool_pipeline.py — La Meute (Skool) : telechargement -> transcript (+ couche visuelle).

Consomme les deux fichiers produits par l'enumeration :
  raw/skool-la-meute/_inventaire.json   leçons, doublons, durees, playbackId
  raw/skool-la-meute/_tokens.json       tokens Mux signes (~24 h de validite)

Par leçon retenue :
  1. telechargement HLS Mux           audio seul, ou 1080p si la leçon porte du visuel
  2. mlx_whisper                      SRT horodate (fr)
  3. srt2md.py                        corps normalise [HH:MM:SS]
  4. ffmpeg (visuel uniquement)       images cles par changement de plan
  5. ecriture                         raw/transcripts/<date>-<slug>.md  + frames/<slug>/

La video est supprimee des les images extraites — 91 h ne tiennent pas sur le disque.
Idempotent : une leçon deja transcrite est sautee, on peut relancer apres coupure.

Usage :
  skool_pipeline.py list
  skool_pipeline.py run --course "9 - SEO ON-SITE" [--visual] [--limit N] [--dry-run]
  skool_pipeline.py run --all-audio            # audio seul, tous les cours retenus
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

BRAIN = Path(__file__).resolve().parent.parent
SRC = BRAIN / "raw" / "skool-la-meute"
INVENTAIRE = SRC / "_inventaire.json"
TOKENS = SRC / "_tokens.json"
FRAMES_DIR = SRC / "frames"
OUT_DIR = BRAIN / "raw" / "transcripts"
SRT2MD = BRAIN / "_Scripts" / "srt2md.py"
MODEL = "mlx-community/whisper-large-v3-turbo"
REFERER = "https://www.skool.com/"

# Modules ou le geste a l'ecran porte l'information (reglages, parametrages, outils).
# Ailleurs — mindset, fiscalite, rediffusions — la parole suffit : cf Journal 2026-08-13.
COURS_VISUELS = (
    "Recherche de Niche", "Sourcing", "SEO ON-SITE", "Configuration de la boutique",
    "Blogs", "Netlinking", "Google Ads", "Intelligence Artificielle",
    "Retargeting", "Pinterest Ads",
)

# Modules ecartes sur decision de Raji (2026-08-14) : ni methode, ni geste — du
# cadrage et du bavardage. Les leçons restent dans l'inventaire, telechargeables
# a la demande si un sujet precis y est enterre.
COURS_EXCLUS = ("introduction", "etat d esprit", "rediffusion des lives")

SCENE_SEUIL = 0.12      # sensibilite : un screencast change par petites touches,
                        # pas par coupes franches — 0.30 ne voyait presque rien
ECART_MIN_S = 5         # deux images cles ne peuvent pas etre plus proches que ca
PAS_PLANCHER_S = 45     # image forcee tous les N s, meme sans changement detecte
DELAI_STABILISATION_S = 0.7   # on extrait APRES l'instant detecte : le changement
                              # de plan, c'est le fondu d'ouverture d'une modale,
                              # image inexploitable — 0,7 s plus tard, l'ecran est pose
FRAMES_MAX = 150        # garde-fou par leçon
SEEKS_PARALLELES = 8    # les seeks d'extraction sont independants entre eux

# Whisper transcrit un vocabulaire generaliste : sans amorce, "SEO" ressort en
# "sio"/"essieu" et "closer" en "clauses". L'amorce fixe l'orthographe du metier.
AMORCE = (
    "Formation e-commerce en français. Vocabulaire : SEO, référencement naturel, "
    "SERP, backlink, netlinking, maillage interne, Google Ads, Search, PMax, "
    "Merchant Center, flux produit, ROAS, CPC, CPA, CTR, taux de conversion, "
    "Shopify, Liquid, thème, collection, checkout, dropshipping, sourcing, "
    "AliExpress, Alibaba, fournisseur, marge, persona, tunnel de vente, "
    "closer, upsell, cross-sell, retargeting, pixel, audience, Pinterest, "
    "Meta, TikTok, halal, licite."
)


def slugify(txt, maxlen=60):
    t = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return (t[:maxlen].rstrip("-")) or "sans-titre"


def charge():
    if not INVENTAIRE.exists():
        sys.exit(f"inventaire absent : {INVENTAIRE}")
    inv = json.loads(INVENTAIRE.read_text())
    toks = {}
    if TOKENS.exists():
        toks = json.loads(TOKENS.read_text())["tokens"]
    return inv, toks


def sans_accents(t):
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()


def titre_lecon_norme(t):
    """Cle de comparaison entre pistes.

    Les deux formations ne titrent pas pareil : la piste ADS supprime la
    numerotation de tete (« 4. Trouver son persona » -> « Trouver son persona »)
    et pose parfois un marqueur « (NOUVEAU) ». Sans ces deux nettoyages, douze
    leçons rigoureusement identiques passaient pour distinctes.
    """
    t = re.sub(r"\(\s*nouveau\s*\)", "", sans_accents(t))
    t = re.sub(r"^\s*\d+\s*[.)\-–]\s*", "", t)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def est_visuel(cours):
    return any(k.lower() in cours.lower() for k in COURS_VISUELS)


def est_exclu(cours):
    c = re.sub(r"[^a-z0-9]+", " ", sans_accents(cours)).strip()
    c = re.sub(r"^\d+\s*", "", c)
    return any(c.startswith(k) or k in c for k in COURS_EXCLUS)


def slug_lecon(l):
    return "la-meute-%02d-%s-%02d-%s" % (
        l["ordre_cours"], slugify(l["cours"], 28), l["ordre_lecon"], slugify(l["titre"], 40)
    )


def sortie_md(l):
    return OUT_DIR / f"{date.today():%Y-%m-%d}-{slug_lecon(l)}.md"


def deja_fait(l):
    """Une leçon est faite si un transcript porte son slug, quelle que soit la date."""
    motif = f"*-{slug_lecon(l)}.md"
    return next(OUT_DIR.glob(motif), None)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def telecharge(url, dest, visuel):
    fmt = ("bv*[height<=1080]+ba/b[height<=1080]/b" if visuel
           else "ba/bestaudio/worst")
    cmd = ["yt-dlp", "--no-warnings", "--referer", REFERER, "-f", fmt,
           "--retries", "5", "-o", str(dest), url]
    r = run(cmd)
    if r.returncode != 0 or not dest.exists():
        err = (r.stderr or "").strip().splitlines()
        msg = err[-1] if err else "echec inconnu"
        if "403" in msg:
            msg += "  (token expire ? relancer la recuperation des tokens depuis le navigateur)"
        return None, msg
    return dest, None


def transcrit(media, tmp):
    cmd = ["mlx_whisper", "--model", MODEL, "--language", "fr",
           "--initial-prompt", AMORCE,
           "--output-format", "srt", "--output-dir", str(tmp),
           "--output-name", "w", str(media)]
    r = run(cmd)
    srt = tmp / "w.srt"
    if not srt.exists():
        cands = list(tmp.glob("w*.srt"))
        if cands:
            srt = cands[0]
        else:
            return None, ((r.stderr or "").strip().splitlines() or ["mlx_whisper muet"])[-1]
    return srt, None


def images_cles(video, dossier):
    """Images aux changements de plan, nommees par leur seconde. -> [(sec, chemin)]"""
    dossier.mkdir(parents=True, exist_ok=True)

    # Temps 1 — REPERAGE sur flux reduit, sans ecrire une seule image.
    # Detecter les changements de plan en decodant du 1080p complet coutait plus
    # cher que la transcription elle-meme ; en 480 de large, la detection donne
    # les memes instants pour une fraction du travail.
    # « changement de plan OU N secondes depuis la derniere image retenue » :
    # un screencast peut rester 3 min sur le meme ecran en le remplissant peu a peu.
    select = f"select='gt(scene,{SCENE_SEUIL})+gte(t-prev_selected_t,{PAS_PLANCHER_S})'"
    r = run(["ffmpeg", "-hide_banner", "-i", str(video),
             "-vf", f"scale=480:-2,{select},showinfo",
             "-an", "-f", "null", "-"])
    temps = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr or "")]

    # Filet : une video longue sans changement de plan detecte reste illisible.
    duree = duree_media(video)
    if len(temps) < 3 and duree > 180:
        temps = [float(t) for t in range(0, int(duree), 60)]

    retenus, dernier = [], -1e9
    for t in temps:
        if t - dernier < ECART_MIN_S:
            continue
        dernier = t
        retenus.append(t)
        if len(retenus) >= FRAMES_MAX:
            break

    # Temps 2 — EXTRACTION ciblee, pleine resolution : un seek par instant retenu.
    # Les seeks sont independants : les enchainer un par un coutait 18 min sur une
    # leçon de build a 150 images (constate le 2026-08-26). En parallele, le meme
    # travail tient en quelques minutes — ffmpeg ne sature pas un coeur par seek.
    def extrait(t):
        cible = dossier / f"t{int(t):06d}.jpg"
        pose = min(t + DELAI_STABILISATION_S, max(t, duree - 0.2)) if duree else t
        run(["ffmpeg", "-hide_banner", "-ss", f"{pose:.2f}", "-i", str(video),
             "-frames:v", "1", "-q:v", "3", "-y", str(cible)])
        return (int(t), cible) if cible.exists() else None

    with ThreadPoolExecutor(max_workers=SEEKS_PARALLELES) as ex:
        garde = [g for g in ex.map(extrait, retenus) if g]
    return garde


def duree_media(f):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(f)])
    try:
        return float((r.stdout or "0").strip())
    except ValueError:
        return 0.0


def hms(sec):
    sec = int(sec)
    return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}:{sec % 60:02d}"


def esc(s):
    return str(s).replace("\\", "\\\\").replace('"', '\\"')


def traite(l, tok, visuel, dry):
    slug = slug_lecon(l)
    if (existant := deja_fait(l)):
        return "saute", existant.name
    if dry:
        return "prevu", f"{slug} ({'visuel+audio' if visuel else 'audio'}, {l['duree_s']}s)"
    if not tok or tok.get("err"):
        return "echec", "pas de token"

    url = f"https://stream.mux.com/{tok['playbackId']}.m3u8?token={tok['token']}"
    tmp = Path(tempfile.mkdtemp(prefix="skool_"))
    try:
        media, err = telecharge(url, tmp / ("v.mp4" if visuel else "a.m4a"), visuel)
        if err:
            return "echec", err

        frames = []
        if visuel:
            frames = images_cles(media, FRAMES_DIR / slug)

        srt, err = transcrit(media, tmp)
        if err:
            return "echec", err
        corps = run([sys.executable, str(SRT2MD), str(srt)]).stdout.strip()
        if not corps:
            return "echec", "transcript vide"

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = sortie_md(l)
        entete = [
            "---",
            "type: transcript",
            f'title: "{esc(l["titre"])}"',
            f'cours: "{esc(l["cours"])}"',
            'source: "Skool — La Meute"',
            f'source_url: "{esc(l["url"])}"',
            f"duree: {hms(l['duree_s'])}",
            f"capture: {date.today():%Y-%m-%d}",
            f"methode: whisper ({MODEL.split('/')[-1]})"
            + (f" + {len(frames)} images cles" if frames else ""),
            f"mots: {len(corps.split())}",
            "tags: [ecom, raw, transcript, la-meute]",
            "---",
            "",
            f"# {l['titre']}",
            "",
            f"> {l['cours']} · leçon {l['ordre_lecon']} · {hms(l['duree_s'])}",
            "",
        ]
        if frames:
            entete += [
                f"> [!note] Couche visuelle — {len(frames)} images cles dans "
                f"`raw/skool-la-meute/frames/{slug}/`",
                "> Non encore decrites : la lecture des gestes et des valeurs saisies "
                "se fait a l'ingest, module par module.",
                "",
            ]
        out.write_text("\n".join(entete) + corps + "\n")
        if frames:
            (FRAMES_DIR / slug / "_frames.json").write_text(json.dumps({
                "lecon": l["titre"], "cours": l["cours"], "slug": slug,
                "transcript": out.name,
                "images": [{"seconde": s, "hms": hms(s), "fichier": p.name} for s, p in frames],
            }, ensure_ascii=False, indent=2))
        return "ok", f"{out.name} ({len(corps.split())} mots{', %d images' % len(frames) if frames else ''})"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def dhash(chemin, taille=8):
    """Empreinte perceptuelle : compare chaque pixel a son voisin de droite.

    8x8 (64 bits) et pas plus fin : mesure faite sur un screencast reel, une
    empreinte 16x16 reagit au bruit de compression autant qu'au contenu
    (42 bits d'ecart entre deux images identiques a l'oeil). En 8x8, deux
    images identiques tombent a 7, un vrai changement d'ecran a 14-26.
    """
    from PIL import Image
    import numpy as np
    with Image.open(chemin) as im:
        g = np.asarray(im.convert("L").resize((taille + 1, taille)), dtype=np.int16)
    return (g[:, 1:] > g[:, :-1]).flatten()


def frames_dedupe(seuil):
    """Ecarte les images quasi identiques a la precedente retenue.

    Un screencast bouge parfois d'un compteur de vues et de rien d'autre : ces
    images-la coutent une lecture pour zero information. Seuil bas exprès — mieux
    vaut garder une image de trop qu'effacer celle ou un champ est rempli.
    """
    import numpy as np
    total = ecartes = 0
    for manifeste in sorted(FRAMES_DIR.glob("*/_frames.json")):
        d = json.loads(manifeste.read_text())
        dossier = manifeste.parent
        garde, ref = [], None
        for img in d["images"]:
            f = dossier / img["fichier"]
            if not f.exists():
                continue
            total += 1
            h = dhash(f)
            if ref is not None and int(np.count_nonzero(h != ref)) <= seuil:
                f.unlink()
                ecartes += 1
                continue
            ref = h
            garde.append(img)
        d["images"] = garde
        d["dedupe_perceptuelle"] = {"seuil": seuil, "restant": len(garde)}
        manifeste.write_text(json.dumps(d, ensure_ascii=False, indent=2))
    print(f"{total} images examinees · {ecartes} ecartees · {total - ecartes} gardees")


def redup(dry):
    """Recalcule les doublons avec la normalisation de titre corrigee.

    Doublon = meme titre normalise ET meme duree a 3 s pres. On garde le plus
    ancien : c'est l'original, la copie est le re-upload de l'autre piste.
    """
    inv = json.loads(INVENTAIRE.read_text())
    groupes = {}
    for l in inv["lecons"]:
        groupes.setdefault(titre_lecon_norme(l["titre"]), []).append(l)
    change = []
    for v in groupes.values():
        if len(v) < 2:
            continue
        v.sort(key=lambda x: x["createdAt"])
        garde = v[0]
        for l in v[1:]:
            if abs(l["duree_s"] - garde["duree_s"]) > 3:
                continue                      # meme titre, autre contenu : on garde
            if l["retenu"]:
                change.append(l)
            if not dry:
                l["retenu"] = False
                l["doublon_de"] = garde["lessonId"]
    h = sum(l["duree_s"] for l in change) / 3600
    for l in change[:12]:
        print(f"  doublon  {l['cours'][:30]:<30} {l['titre'][:44]}")
    if len(change) > 12:
        print(f"  … et {len(change) - 12} autres")
    if not dry:
        t = inv["totaux"]
        t["retenues"] = sum(1 for l in inv["lecons"] if l["retenu"])
        t["doublons_ecartes"] = len(inv["lecons"]) - t["retenues"]
        t["heures_retenues"] = round(
            sum(l["duree_s"] for l in inv["lecons"] if l["retenu"]) / 3600, 1)
        INVENTAIRE.write_text(json.dumps(inv, ensure_ascii=False, indent=2))
        print(f"\ninventaire mis a jour : {t['retenues']} retenues · "
              f"{t['heures_retenues']} h · {t['doublons_ecartes']} doublons ecartes")
    else:
        print(f"\n{len(change)} doublons supplementaires · {h:.1f} h (essai a blanc)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    rd = sub.add_parser("redup")
    rd.add_argument("--dry-run", action="store_true")
    dd = sub.add_parser("frames-dedupe")
    dd.add_argument("--seuil", type=int, default=8,
                    help="distance de Hamming max pour considerer deux images "
                         "identiques (dhash 8x8 = 64 bits ; defaut 8, calibre "
                         "sur screencast : identique <= 7, changement >= 14)")
    r = sub.add_parser("run")
    r.add_argument("--course", help="titre exact ou fragment du cours")
    r.add_argument("--group", choices=("action", "cours", "lives"),
                   help="action = modules a couche visuelle · cours = le reste du "
                        "curriculum, audio · lives = rediffusions, audio, en dernier")
    r.add_argument("--all-audio", action="store_true", help="tous les cours, audio seul")
    r.add_argument("--visual", dest="visual", action="store_true", default=None)
    r.add_argument("--no-visual", dest="visual", action="store_false")
    r.add_argument("--limit", type=int)
    r.add_argument("--tout", action="store_true",
                   help="inclut aussi les modules ecartes (introduction, etat "
                        "d'esprit, rediffusions de lives)")
    r.add_argument("--jobs", type=int, default=3,
                   help="leçons traitees en parallele (defaut 3) — le goulot est "
                        "le reseau et ffmpeg, pas le CPU")
    r.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    inv, toks = charge()
    retenues = [l for l in inv["lecons"] if l["retenu"]]

    if a.cmd == "list":
        vus = {}
        for l in retenues:
            c = vus.setdefault((l["ordre_cours"], l["cours"]), [0, 0])
            c[0] += 1
            c[1] += l["duree_s"]
        print(f"{'#':>3}  {'cours':<42} {'leçons':>6} {'duree':>8}  visuel  etat")
        for (o, cours), (n, sec) in sorted(vus.items()):
            print(f"{o:>3}  {cours[:42]:<42} {n:>6} {sec/3600:>7.1f}h  "
                  f"{'oui' if est_visuel(cours) else '—':<6}  "
                  f"{'ECARTE' if est_exclu(cours) else ''}")
        actifs = [l for l in retenues if not est_exclu(l["cours"])]
        faits = sum(1 for l in actifs if deja_fait(l))
        h = lambda ls: sum(x["duree_s"] for x in ls) / 3600
        print(f"\n{len(retenues)} retenues ({h(retenues):.1f} h) dont "
              f"{len(retenues) - len(actifs)} ecartees ({h(retenues) - h(actifs):.1f} h)")
        print(f"a traiter : {len(actifs)} leçons · {h(actifs):.1f} h · "
              f"{faits} deja transcrites · reste {h(actifs) - h([l for l in actifs if deja_fait(l)]):.1f} h")
        return

    if a.cmd == "frames-dedupe":
        frames_dedupe(a.seuil)
        return

    if a.cmd == "redup":
        redup(a.dry_run)
        return

    if a.course:
        cibles = [l for l in retenues if a.course.lower() in l["cours"].lower()]
        if not cibles:
            sys.exit(f"aucun cours ne correspond a « {a.course} »")
    elif a.group:
        est_live = lambda l: "rediffusion" in l["cours"].lower()
        tri = {
            "action": lambda l: est_visuel(l["cours"]) and not est_live(l),
            "cours": lambda l: not est_visuel(l["cours"]) and not est_live(l),
            "lives": est_live,
        }[a.group]
        cibles = [l for l in retenues if tri(l)]
        if a.group != "action" and a.visual is None:
            a.visual = False
    elif a.all_audio:
        cibles = retenues
    else:
        sys.exit("preciser --course ou --all-audio")

    if not a.tout:
        cibles = [l for l in cibles if not est_exclu(l["cours"])]
    cibles.sort(key=lambda l: (l["ordre_cours"], l["ordre_lecon"]))
    if a.limit:
        cibles = cibles[:a.limit]

    def visuel_de(l):
        if a.all_audio and a.visual is None:
            return False
        return est_visuel(l["cours"]) if a.visual is None else a.visual

    stats = {"ok": 0, "saute": 0, "echec": 0, "prevu": 0}
    fait = 0
    jobs = 1 if a.dry_run else max(1, a.jobs)
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(traite, l, toks.get(l["lessonId"]), visuel_de(l), a.dry_run): l
                for l in cibles}
        for fut in as_completed(futs):
            l = futs[fut]
            try:
                etat, detail = fut.result()
            except Exception as e:                      # une leçon ne fait pas tomber le lot
                etat, detail = "echec", f"{type(e).__name__}: {e}"
            stats[etat] += 1
            fait += 1
            print(f"[{fait}/{len(cibles)}] {etat:<6} {l['cours'][:30]:<30} "
                  f"{l['titre'][:40]:<40} {detail}", flush=True)
    print("\n" + " · ".join(f"{k}: {v}" for k, v in stats.items() if v))


if __name__ == "__main__":
    main()
