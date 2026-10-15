---
type: plan
title: Carrousels statiques TikTok et Insta, plan d'exécution
niche: arbre-a-chat
etape: 9 (lancement, organique)
created: 2026-10-15
tags: [ecom, organique, tiktok, instagram, carrousel, plan, arbre-a-chat]
---

# Carrousels statiques TikTok et Insta : plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** livrer 14 carrousels (J01 à J14) prêts à poster sur TikTok et Instagram, chacun en deux formats, avec légende, validés par Raji.

**Architecture :** une seule source de vérité, `statiques/posts.json` (les 14 posts, slide par slide). Un validateur refuse tout post hors règles (copy, HALAL, images). Un gabarit Python écrit une page HTML par slide (polices embarquées en base64, images en `file://`), Chrome headless la photographie aux deux formats, une seconde passe `--dump-dom` détecte le texte qui déborde, Pillow convertit en JPEG et assemble une planche par jour.

**Tech Stack :** Python 3 stdlib + Pillow 12, Google Chrome headless, pas de pytest (tests en scripts autonomes, comme `_Scripts/test_route.py`).

**Spec :** `Niches/arbre-a-chat/Spec — carrousels statiques TikTok et Insta (2026-10-15).md`

## Global Constraints

- Formats : TikTok 1080 × 1920, Instagram 1080 × 1350, même source HTML.
- 4 à 8 slides par post, la slide 1 est toujours de type `accroche`.
- Types de slide : `accroche`, `benefice`, `preuve`, `comparatif`, `cta`.
- Zone sûre TikTok : aucun texte dans les 420 px du bas ni les 140 px de droite.
- Polices : Young Serif (titres), Figtree (texte). Couleurs : fond `#F5EFE6`, papier `#FDFBF7`, sombre `#2B1F14`, terracotta `#B4532A`, bord `#E2D7C3`.
- Copy : zéro tiret cadratin ni demi-cadratin, aucune fausse urgence, aucun pourcentage de remise sans promo réelle référencée.
- HALAL images : aucune femme ; avis et photos d'avis seulement vérifiés (article et cadre).
- Phrases des concurrents jamais recopiées : angle et structure seulement, source citée dans `source`.
- Rien n'est publié par Claude.

## Review Focus

- Titre long ou mot très long qui déborde de son bloc : le rendu doit le signaler, pas couper le texte en silence (test Task 3).
- Image référencée absente ou chemin faux : le validateur bloque avant tout rendu (test Task 1).
- Caractères `&`, `<`, apostrophe typographique, guillemets « » : affichés tels quels, sans casser le HTML (test Task 2).
- Texte placé dans la zone de l'interface TikTok (bas et droite) : le gabarit réserve la zone, le contrôle visuel la vérifie (test Task 2 + Task 6).
- Packshot carré recadré en 9:16 qui coupe le produit : champ `cadrage` par slide (object-position), contrôle visuel (Task 2 + Task 6).

---

## Structure des fichiers

```
Niches/arbre-a-chat/statiques/
├── posts.json              ← les 14 posts (source de vérité du contenu)
├── outils/
│   ├── valider.py          ← règles copy, HALAL, structure, images
│   ├── gabarit.py          ← slide → HTML autonome
│   ├── rendre.py           ← CLI : valide, rend, contrôle, JPEG, planche, légende
│   ├── test_valider.py
│   ├── test_gabarit.py
│   └── test_rendre.py
└── sortie/
    └── J01/ … J14/
        ├── tiktok-01.jpg …
        ├── insta-01.jpg …
        ├── planche.jpg
        └── legende.txt
```

Polices lues dans `Niches/arbre-a-chat/videos/a1-184-journee/assets/fonts/` (`youngserif-latin.woff2`, `figtree-latin.woff2`). Images lues sous `Niches/arbre-a-chat/` (chemins relatifs dans `posts.json`, ex. `assets/chat-a1-184/02-salon.png`).

### Schéma d'un post

```json
{
  "jour": "J01",
  "angle": "meuble, pas arbre à chat moche",
  "source": "Tuft + Paw, pub image active depuis 2025-06 (teardown n°4)",
  "produit": "A1 184 cm",
  "brief": "§ 3 angle",
  "promo_reelle": null,
  "slides": [
    {"type": "accroche", "titre": "Votre salon mérite mieux qu'un arbre à chat en moquette grise", "image": "assets/chat-a1-184/02-salon.png", "cadrage": "50% 50%"},
    {"type": "benefice", "titre": "Bois et sisal naturel", "sous_titre": "Pas de moquette qui peluche.", "image": "assets/chat-a1-184/03-matiere.png"},
    {"type": "comparatif", "titre": "Ce qui change", "points": ["✕ Moquette grise", "✓ Bois clair et sisal"]},
    {"type": "cta", "titre": "A1, 184 cm", "sous_titre": "Livré en France", "image": "assets/chat-a1-184/01-packshot.png"}
  ],
  "legende": "Texte de légende…",
  "hashtags": ["#arbreachat", "#chat"]
}
```

---

### Task 1 : validateur

**Files:**
- Create: `Niches/arbre-a-chat/statiques/outils/valider.py`
- Test: `Niches/arbre-a-chat/statiques/outils/test_valider.py`

**Interfaces:**
- Produces : `valider_post(post: dict, racine: Path) -> list[str]`, `valider_lot(posts: list[dict], racine: Path) -> list[str]`, constante `TYPES: set[str]`. Liste vide = conforme.

- [ ] **Step 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
"""Tests de valider.py. Lancer : python3 test_valider.py"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import valider  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

tmp = Path(tempfile.mkdtemp())
(tmp / "img.png").write_bytes(b"x")

def post(**kw):
    p = {"jour": "J01", "angle": "a", "source": "s", "produit": "p", "brief": "§3",
         "promo_reelle": None, "legende": "Légende.", "hashtags": ["#chat"],
         "slides": [{"type": "accroche", "titre": "T", "image": "img.png"},
                    {"type": "benefice", "titre": "B"},
                    {"type": "preuve", "titre": "P"},
                    {"type": "cta", "titre": "C"}]}
    p.update(kw); return p

check("post conforme", valider.valider_post(post(), tmp) == [])
check("trop peu de slides", any("slides" in e for e in valider.valider_post(post(slides=post()["slides"][:3]), tmp)))
s = post()["slides"]; s[0] = {"type": "benefice", "titre": "T"}
check("slide 1 pas accroche", any("accroche" in e for e in valider.valider_post(post(slides=s), tmp)))
check("tiret cadratin", any("tiret" in e for e in valider.valider_post(post(legende="Beau — solide"), tmp)))
check("fausse urgence", any("urgence" in e for e in valider.valider_post(post(legende="Plus que 3 en stock !"), tmp)))
check("remise sans promo", any("promo" in e for e in valider.valider_post(post(legende="-20 % ce week-end"), tmp)))
check("remise avec promo", valider.valider_post(post(legende="-20 % ce week-end", promo_reelle="remise auto 2026-10-20"), tmp) == [])
s = post()["slides"]; s[1] = {"type": "benefice", "titre": "B", "image": "absente.png"}
check("image absente", any("absente.png" in e for e in valider.valider_post(post(slides=s), tmp)))
check("champ manquant", any("source" in e for e in valider.valider_post({k: v for k, v in post().items() if k != "source"}, tmp)))
s = post()["slides"]; s[1] = {"type": "inconnu", "titre": "B"}
check("type inconnu", any("inconnu" in e for e in valider.valider_post(post(slides=s), tmp)))
s = post()["slides"]; s[1] = {"type": "benefice", "titre": "x" * 90}
check("titre trop long", any("long" in e for e in valider.valider_post(post(slides=s), tmp)))
lot = [post(jour="J01", angle="a"), post(jour="J02", angle="a")]
check("angle répété", any("angle" in e for e in valider.valider_lot(lot, tmp)))
check("jour en double", any("J01" in e for e in valider.valider_lot([post(), post(angle="b")], tmp)))
check("lot conforme", valider.valider_lot([post(jour="J01", angle="a"), post(jour="J02", angle="b")], tmp) == [])

sys.exit(1 if FAILED else 0)
```

- [ ] **Step 2 : lancer, constater l'échec**

Run : `cd "Niches/arbre-a-chat/statiques/outils" && python3 test_valider.py`
Expected : `ModuleNotFoundError: No module named 'valider'`

- [ ] **Step 3 : implémenter**

```python
"""Validateur des carrousels statiques : refuse tout post hors règles avant rendu."""
import re
from pathlib import Path

TYPES = {"accroche", "benefice", "preuve", "comparatif", "cta"}
CHAMPS = ("jour", "angle", "source", "produit", "brief", "legende", "slides")
MAX_TITRE, MAX_SOUS = 80, 160
URGENCE = [r"plus que \d+", r"derni[eè]res? (pi[eè]ces|places|unit)", r"stock limit",
           r"d[ée]p[êe]chez", r"aujourd'?hui seulement", r"offre (expire|se termine)",
           r"dans \d+ ?h\b", r"bient[ôo]t en rupture"]
REMISE = r"-\s?\d+\s?%|\d+\s?%\s?de r[ée]duction|prix barr"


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
```

- [ ] **Step 4 : relancer, tout passe**

Run : `python3 test_valider.py`
Expected : 14 lignes `OK`, code de sortie 0.

- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/statiques/outils/valider.py" "Niches/arbre-a-chat/statiques/outils/test_valider.py"
git commit -m "feat(chateliers): validateur des carrousels statiques"
```

---

### Task 2 : gabarit HTML

**Files:**
- Create: `Niches/arbre-a-chat/statiques/outils/gabarit.py`
- Test: `Niches/arbre-a-chat/statiques/outils/test_gabarit.py`

**Interfaces:**
- Consumes : schéma de slide (ci-dessus).
- Produces : `FORMATS: dict[str, tuple[int, int]]` (`{"tiktok": (1080, 1920), "insta": (1080, 1350)}`), `slide_html(slide: dict, fmt: str, n: int, total: int, racine: Path) -> str`. La page pose `data-debord="1"` sur `<body>` quand un bloc de texte déborde, une fois les polices chargées.

- [ ] **Step 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
"""Tests de gabarit.py. Lancer : python3 test_gabarit.py"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gabarit  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

tmp = Path(tempfile.mkdtemp()); (tmp / "a.png").write_bytes(b"x")
s = {"type": "accroche", "titre": "Chat & salon <beau> « l’objet »", "image": "a.png", "cadrage": "50% 30%"}
h = gabarit.slide_html(s, "tiktok", 1, 5, tmp)
check("dimensions tiktok", "width:1080px" in h and "height:1920px" in h)
check("dimensions insta", "height:1350px" in gabarit.slide_html(s, "insta", 1, 5, tmp))
check("échappement", "Chat &amp; salon &lt;beau&gt; « l’objet »" in h)
check("image en file://", (tmp / "a.png").resolve().as_uri() in h)
check("cadrage", "object-position:50% 30%" in h)
check("polices embarquées", h.count("data:font/woff2;base64,") == 2)
check("zone sûre tiktok", "padding-bottom:420px" in h and "padding-right:140px" in h)
check("pas de zone sûre insta", "padding-bottom:420px" not in gabarit.slide_html(s, "insta", 1, 5, tmp))
check("marqueur de débord", "data-debord" in h and "document.fonts.ready" in h)
c = {"type": "comparatif", "titre": "Ce qui change", "points": ["✕ Moquette", "✓ Bois"]}
hc = gabarit.slide_html(c, "insta", 3, 5, tmp)
check("points comparatif", "✕ Moquette" in hc and "✓ Bois" in hc)
check("pagination", "3/5" in hc)
check("cta porte le domaine", "chateliers.com" in gabarit.slide_html({"type": "cta", "titre": "A1"}, "insta", 5, 5, tmp))
sys.exit(1 if FAILED else 0)
```

- [ ] **Step 2 : lancer, constater l'échec**

Run : `python3 test_gabarit.py`
Expected : `ModuleNotFoundError: No module named 'gabarit'`

- [ ] **Step 3 : implémenter**

```python
"""Gabarit des carrousels statiques : une slide -> une page HTML autonome."""
import base64
from html import escape
from pathlib import Path

FORMATS = {"tiktok": (1080, 1920), "insta": (1080, 1350)}
POLICES = Path(__file__).resolve().parents[2] / "videos/a1-184-journee/assets/fonts"
_cache = {}


def _police(nom):
    if nom not in _cache:
        _cache[nom] = base64.b64encode((POLICES / nom).read_bytes()).decode()
    return _cache[nom]


CSS = """
@font-face{font-family:'Young Serif';src:url(data:font/woff2;base64,%(ys)s) format('woff2')}
@font-face{font-family:'Figtree';src:url(data:font/woff2;base64,%(ft)s) format('woff2')}
*{margin:0;box-sizing:border-box}
html,body{width:%(w)spx;height:%(h)spx;overflow:hidden;background:#F5EFE6;color:#2B1F14}
.cadre{position:relative;width:%(w)spx;height:%(h)spx;display:flex;flex-direction:column;padding:90px 80px 80px 80px;%(sure)s}
.photo{flex:1 1 auto;min-height:0;border-radius:28px;overflow:hidden;border:2px solid #E2D7C3;background:#FDFBF7}
.photo img{width:100%%;height:100%%;object-fit:cover;object-position:%(cadrage)s;display:block}
.txt{overflow:hidden;flex:0 0 auto}
.titre{font-family:'Young Serif',Georgia,serif;font-size:%(tt)spx;line-height:1.12;margin:0 0 22px;max-height:%(mt)spx;text-wrap:balance}
.sous{font-family:'Figtree',sans-serif;font-size:42px;line-height:1.3;max-height:180px;color:#4a3a2a}
.points{font-family:'Figtree',sans-serif;font-size:52px;line-height:1.5;list-style:none;padding:0;max-height:640px}
.page{position:absolute;top:36px;left:80px;font-family:'Figtree',sans-serif;font-size:28px;color:#B4532A;letter-spacing:.08em}
.marque{font-family:'Figtree',sans-serif;font-size:40px;font-weight:600;color:#B4532A;margin-top:18px}
.accroche .titre{font-size:%(ta)spx}
.accroche .photo{order:2;margin-top:36px}
.photo + .txt{margin-top:36px}
"""

JS = """<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('.txt,.titre,.sous,.points')){if(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1){document.body.setAttribute('data-debord','1')}}document.body.setAttribute('data-pret','1')})</script>"""


def slide_html(slide, fmt, n, total, racine):
    w, h = FORMATS[fmt]
    sure = "padding-bottom:420px;padding-right:140px;" if fmt == "tiktok" else ""
    css = CSS % {"ys": _police("youngserif-latin.woff2"), "ft": _police("figtree-latin.woff2"),
                 "w": w, "h": h, "sure": sure, "cadrage": slide.get("cadrage", "50% 50%"),
                 "tt": 64, "ta": 84 if fmt == "tiktok" else 74, "mt": 300}
    t = slide.get("type")
    photo = ""
    if slide.get("image"):
        uri = (Path(racine) / slide["image"]).resolve().as_uri()
        photo = f'<div class="photo"><img src="{uri}" alt=""></div>'
    titre = f'<h1 class="titre">{escape(slide.get("titre", ""), quote=False)}</h1>'
    sous = f'<p class="sous">{escape(slide["sous_titre"], quote=False)}</p>' if slide.get("sous_titre") else ""
    points = ""
    if slide.get("points"):
        points = '<ul class="points">' + "".join(f"<li>{escape(p, quote=False)}</li>" for p in slide["points"]) + "</ul>"
    marque = '<p class="marque">chateliers.com</p>' if t == "cta" else ""
    texte = f'<div class="txt">{titre}{sous}{points}{marque}</div>'
    corps = (texte + photo) if t == "accroche" else (photo + texte)
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body><div class="cadre {t}"><span class="page">{n}/{total}</span>{corps}</div>{JS}</body></html>')
```

- [ ] **Step 4 : relancer, tout passe**

Run : `python3 test_gabarit.py`
Expected : 12 lignes `OK`, code de sortie 0.

- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/statiques/outils/gabarit.py" "Niches/arbre-a-chat/statiques/outils/test_gabarit.py"
git commit -m "feat(chateliers): gabarit HTML des carrousels statiques"
```

---

### Task 3 : rendu, contrôle de débord, JPEG, planche, légende

**Files:**
- Create: `Niches/arbre-a-chat/statiques/outils/rendre.py`
- Test: `Niches/arbre-a-chat/statiques/outils/test_rendre.py`

**Interfaces:**
- Consumes : `valider.valider_lot`, `gabarit.slide_html`, `gabarit.FORMATS`.
- Produces : `rendre_post(post: dict, racine: Path, sortie: Path) -> list[str]` (liste des problèmes : débords, PNG absents ou mal dimensionnés), CLI `python3 rendre.py <posts.json> [--jour J01]`, sortie `sortie/<jour>/{tiktok,insta}-NN.jpg`, `planche.jpg`, `legende.txt`.

- [ ] **Step 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
"""Tests de rendre.py (lance Chrome headless, ~30 s). Lancer : python3 test_rendre.py"""
import sys, tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rendre  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

racine = Path(__file__).resolve().parents[2]  # Niches/arbre-a-chat
sortie = Path(tempfile.mkdtemp())
post = {"jour": "J99", "angle": "a", "source": "s", "produit": "A1", "brief": "§3", "promo_reelle": None,
        "legende": "Une légende.", "hashtags": ["#arbreachat", "#chat"],
        "slides": [{"type": "accroche", "titre": "Un vrai meuble pour votre chat", "image": "assets/chat-a1-184/02-salon.png"},
                   {"type": "benefice", "titre": "Bois et sisal", "sous_titre": "Rien qui peluche.", "image": "assets/chat-a1-184/03-matiere.png"},
                   {"type": "comparatif", "titre": "Ce qui change", "points": ["✕ Moquette grise", "✓ Bois clair"]},
                   {"type": "cta", "titre": "A1, 184 cm", "image": "assets/chat-a1-184/01-packshot.png"}]}
pb = rendre.rendre_post(post, racine, sortie)
d = sortie / "J99"
check("aucun problème", pb == [])
check("8 JPEG", len(list(d.glob("tiktok-*.jpg"))) == 4 and len(list(d.glob("insta-*.jpg"))) == 4)
check("taille tiktok", Image.open(d / "tiktok-01.jpg").size == (1080, 1920))
check("taille insta", Image.open(d / "insta-01.jpg").size == (1080, 1350))
check("pas de PNG résiduel", not list(d.glob("*.png")))
check("planche", (d / "planche.jpg").is_file())
lg = (d / "legende.txt").read_text()
check("légende + hashtags", "Une légende." in lg and "#arbreachat #chat" in lg)
long = dict(post, jour="J98", slides=[dict(post["slides"][0], titre="Anticonstitutionnellement " * 8)] + post["slides"][1:])
pb = rendre.rendre_post(long, racine, sortie)
check("débord détecté", any("déborde" in p for p in pb))
sys.exit(1 if FAILED else 0)
```

- [ ] **Step 2 : lancer, constater l'échec**

Run : `python3 test_rendre.py`
Expected : `ModuleNotFoundError: No module named 'rendre'`

- [ ] **Step 3 : implémenter**

```python
"""Rendu des carrousels statiques : posts.json -> JPEG TikTok + Insta, planche, légende."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gabarit, valider  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def _chrome(w, h, *args):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                           "--force-device-scale-factor=1", "--virtual-time-budget=5000",
                           f"--window-size={w},{h}", *args],
                          capture_output=True, text=True, timeout=90)


def rendre_post(post, racine, sortie):
    pb = []
    d = Path(sortie) / post["jour"]
    d.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    slides = post["slides"]
    for fmt, (w, h) in gabarit.FORMATS.items():
        for n, s in enumerate(slides, 1):
            html = tmp / f"{fmt}-{n:02d}.html"
            html.write_text(gabarit.slide_html(s, fmt, n, len(slides), racine), encoding="utf-8")
            dom = _chrome(w, h, "--dump-dom", html.as_uri()).stdout
            if 'data-pret="1"' not in dom:
                pb.append(f"{post['jour']} {fmt} slide {n} : page jamais prête (polices ?)")
            if 'data-debord="1"' in dom:
                pb.append(f"{post['jour']} {fmt} slide {n} : le texte déborde")
            png = tmp / f"{fmt}-{n:02d}.png"
            _chrome(w, h, f"--screenshot={png}", html.as_uri())
            if not png.is_file():
                pb.append(f"{post['jour']} {fmt} slide {n} : capture absente"); continue
            im = Image.open(png).convert("RGB")
            if im.size != (w, h):
                pb.append(f"{post['jour']} {fmt} slide {n} : {im.size} au lieu de {(w, h)}")
            im.save(d / f"{fmt}-{n:02d}.jpg", quality=92)
    _planche(sorted(d.glob("tiktok-*.jpg")), d / "planche.jpg")
    (d / "legende.txt").write_text(post["legende"].strip() + "\n\n" + " ".join(post.get("hashtags", [])) + "\n",
                                   encoding="utf-8")
    return pb


def _planche(jpgs, sortie, haut=640):
    ims = [Image.open(p) for p in jpgs]
    if not ims:
        return
    vign = [im.resize((im.width * haut // im.height, haut)) for im in ims]
    pl = Image.new("RGB", (sum(v.width for v in vign) + 20 * (len(vign) + 1), haut + 40), "#2B1F14")
    x = 20
    for v in vign:
        pl.paste(v, (x, 20)); x += v.width + 20
    pl.save(sortie, quality=85)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts")
    ap.add_argument("--jour")
    a = ap.parse_args()
    chemin = Path(a.posts).resolve()
    racine = chemin.parents[1]  # Niches/arbre-a-chat
    posts = json.loads(chemin.read_text(encoding="utf-8"))
    err = valider.valider_lot(posts, racine)
    if err:
        print("\n".join(err)); sys.exit(1)
    pb = []
    for p in posts:
        if a.jour and p["jour"] != a.jour:
            continue
        pb += rendre_post(p, racine, chemin.parent / "sortie")
        print(f"{p['jour']} rendu")
    print("\n".join(pb) if pb else "aucun problème")
    sys.exit(1 if pb else 0)


if __name__ == "__main__":
    main()
```

- [ ] **Step 4 : relancer, tout passe**

Run : `python3 test_rendre.py`
Expected : 8 lignes `OK`. Si `taille` échoue (capture plus courte que la fenêtre), passer la capture par `_Scripts/cdp_headless.py` avec `Emulation.setDeviceMetricsOverride` aux dimensions exactes.

- [ ] **Step 5 : contrôle visuel du fixture**

Ouvrir avec Read `sortie/J99/tiktok-01.jpg`, `tiktok-03.jpg`, `insta-01.jpg` (dans le dossier temporaire affiché) : texte entier, rien dans les 420 px du bas ni les 140 px de droite en TikTok, produit non coupé. Ajuster le CSS de `gabarit.py` si besoin, relancer les deux tests.

- [ ] **Step 6 : commit**

```bash
git add "Niches/arbre-a-chat/statiques/outils/rendre.py" "Niches/arbre-a-chat/statiques/outils/test_rendre.py"
git commit -m "feat(chateliers): rendu des carrousels statiques en deux formats"
```

---

### Task 4 : planning des 14 posts

**Files:**
- Create: `Niches/arbre-a-chat/statiques/posts.json`
- Lire : `Niches/arbre-a-chat/Teardown — créas statiques TikTok (2026-10-15).md`, `BRIEF NICHE.md` (§ 1 vocabulaire, § 3 angle, § 4 offre, § 5 preuve), `Banque problème → solution (copy).md`, `Sourcing — tableau produits.md` (cotes et matières réelles), listing `assets/`.

**Interfaces:**
- Consumes : schéma de post, `valider.valider_lot`.
- Produces : `posts.json` conforme, 14 posts `J01` à `J14`.

- [ ] **Step 1 : choisir les 14 angles** dans le top 10 du teardown, plus les angles déjà validés (relevé vidéo du 10/10) ; jamais deux fois le même angle d'affilée ; répartir les produits (A1 184 cm en tête, puis les autres best-sellers du store).
- [ ] **Step 2 : écrire chaque post** au schéma : accroche reformulée (jamais la phrase du concurrent), 4 à 8 slides, cotes et matières tirées du tableau sourcing, `source` = compte concurrent + numéro du teardown, `brief` = section appliquée, légende courte avec question en fin pour les commentaires, 3 à 6 hashtags.
- [ ] **Step 3 : vérifier les images** : chaque `image` pointe un fichier sous `assets/` ; une mise en scène manquante est notée dans une liste `manquantes` (Task 5) et remplacée provisoirement par le packshot.
- [ ] **Step 4 : valider**

Run : `python3 -c "import json,sys;sys.path.insert(0,'statiques/outils');import valider;from pathlib import Path;e=valider.valider_lot(json.load(open('statiques/posts.json')),Path('.'));print('\n'.join(e) or 'conforme')"` (depuis `Niches/arbre-a-chat`)
Expected : `conforme`

- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/statiques/posts.json"
git commit -m "feat(chateliers): planning des 14 carrousels statiques"
```

---

### Task 5 : images manquantes

Sautée si la liste `manquantes` de Task 4 est vide.

- [ ] **Step 1 :** pour chaque image manquante, générer la mise en scène avec `_Scripts/chatgpt_img2img.py` selon `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)` : vraie photo fournisseur en entrée, référence de rendu jointe, un chat par produit, quota de 90 images par jour.
- [ ] **Step 2 :** contrôle à l'œil de chaque image (Read) : article identique au produit vendu, aucune femme, pas de rendu visible-IA. Rejet = nouvelle génération.
- [ ] **Step 3 :** ranger sous `assets/<produit>/organique-NN.png`, mettre à jour `posts.json`, relancer la validation (Task 4 Step 4).
- [ ] **Step 4 : commit**

```bash
git add "Niches/arbre-a-chat/assets" "Niches/arbre-a-chat/statiques/posts.json"
git commit -m "feat(chateliers): mises en scène des carrousels organiques"
```

---

### Task 6 : rendu complet, contrôle, livraison

- [ ] **Step 1 : rendre le lot**

Run : `python3 statiques/outils/rendre.py statiques/posts.json` (depuis `Niches/arbre-a-chat`)
Expected : `J01 rendu` … `J14 rendu`, puis `aucun problème`. Un débord : raccourcir le texte dans `posts.json`, relancer avec `--jour`.

- [ ] **Step 2 : contrôle visuel** : lire chaque `planche.jpg` (14) puis les slides douteuses en taille réelle, aux deux formats. Critères : texte entier et lisible sur téléphone, zone sûre TikTok libre, produit non coupé, aucune femme, cohérence prix et cotes avec la fiche du store.
- [ ] **Step 3 : gate HALAL** : relire les 14 légendes contre `00_CERVEAU_MERE/04_Conformité HALAL` (description vraie, zéro chiffre inventé, zéro urgence).
- [ ] **Step 4 : consigner** : ligne dans `📜 Journal sessions.md`, prochaine action dans `🗂️ DASHBOARD.md` (« Raji valide et poste J01 »), dépôt passif de la synthèse du teardown dans le wiki.
- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/statiques" "📜 Journal sessions.md" "🗂️ DASHBOARD.md"
git commit -m "feat(chateliers): 14 carrousels statiques prêts à poster"
```

- [ ] **Step 6 : remise à Raji** : montrer les 14 planches, chemin des dossiers `sortie/J01` à `J14`, attendre sa validation avant toute publication.
