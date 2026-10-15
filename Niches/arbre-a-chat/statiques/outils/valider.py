"""Validateur des carrousels statiques : refuse tout post hors règles avant rendu."""
import re
from pathlib import Path

TYPES = {"accroche", "benefice", "preuve", "comparatif", "cta"}
CHAMPS = ("jour", "angle", "source", "produit", "brief", "legende", "slides")
MAX_TITRE, MAX_SOUS = 80, 160
URGENCE = [r"plus que \d+ ?(en stock|pi[eè]ces?|exemplaires?|places?|unit)", r"n['’]en reste (que )?\d+",
           r"reste (plus )?que \d+", r"derni(er|[eè]re)s? (pi[eè]ces?|places?|unit|exemplaires?|chance|stocks?)",
           r"stocks? limit", r"quantit[ée]s? limit", r"(offre|[ée]dition|s[ée]rie) limit", r"d[ée]p[êe]ch",
           r"ne tardez", r"[ée]puisement", r"aujourd['’]?hui seulement", r"offre (expire|se termine|valable)",
           r"bient[ôo]t (en rupture|[ée]puis)", r"(plus que|encore|seulement) \d+ ?h(eures?)?\b"]
REMISE = (r"(^|[\s(])[-−–]\s?\d+\s?%|\d+\s?%\s?(de )?(r[ée]duction|remise)|\bremise\b|\bsoldes?\b|\bpromo"
          r"|au lieu de|[ée]conomis|moiti[ée] prix|prix barr")


def _textes(post):
    yield "legende", post.get("legende", "")
    for i, s in enumerate(post.get("slides", []), 1):
        for champ in ("titre", "sous_titre"):
            if s.get(champ):
                yield f"slide {i} {champ}", s[champ]
        for p in s.get("points", []):
            yield f"slide {i} point", p


def valider_post(post, racine):
    jour = post.get("jour", "?")
    err = [f"{jour}: champ {c} manquant" for c in CHAMPS if not post.get(c)]
    slides = post.get("slides") or []
    if not 4 <= len(slides) <= 8:
        err.append(f"{jour}: {len(slides)} slides, attendu 4 à 8")
    if slides and slides[0].get("type") != "accroche":
        err.append(f"{jour}: la slide 1 doit être une accroche")
    for i, s in enumerate(slides, 1):
        if s.get("type") not in TYPES:
            err.append(f"{jour}: slide {i} type {s.get('type')} inconnu")
        if len(s.get("titre", "")) > MAX_TITRE:
            err.append(f"{jour}: slide {i} titre trop long ({len(s['titre'])} > {MAX_TITRE})")
        if len(s.get("sous_titre", "")) > MAX_SOUS:
            err.append(f"{jour}: slide {i} sous-titre trop long")
        if s.get("image") and not (Path(racine) / s["image"]).is_file():
            err.append(f"{jour}: slide {i} image introuvable {s['image']}")
    for ou, t in _textes(post):
        if "—" in t or "–" in t:
            err.append(f"{jour}: {ou} contient un tiret cadratin")
        if any(re.search(m, t, re.I) for m in URGENCE):
            err.append(f"{jour}: {ou} fausse urgence")
        if re.search(REMISE, t, re.I) and not post.get("promo_reelle"):
            err.append(f"{jour}: {ou} remise sans promo_reelle")
    return err


def valider_lot(posts, racine):
    err = []
    vus = set()
    for p in posts:
        if p.get("jour") in vus:
            err.append(f"{p.get('jour')}: jour en double")
        vus.add(p.get("jour"))
        err += valider_post(p, racine)
    for a, b in zip(posts, posts[1:]):
        if a.get("angle") == b.get("angle"):
            err.append(f"{b.get('jour')}: même angle que la veille ({b.get('angle')})")
    return err
