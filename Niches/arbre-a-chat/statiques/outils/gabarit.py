"""Gabarit des carrousels statiques : une slide -> une page HTML autonome."""
import base64, re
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
.cadre:not(.plein) .photo img{object-fit:contain}
.txt{overflow:hidden;flex:0 0 auto}
.titre{font-family:'Young Serif',Georgia,serif;font-size:%(tt)spx;line-height:1.12;margin:0 0 22px;max-height:%(mt)spx;text-wrap:balance}
.sous{font-family:'Figtree',sans-serif;font-size:42px;line-height:1.3;max-height:180px;color:#4a3a2a}
.points{font-family:'Figtree',sans-serif;font-size:52px;line-height:1.5;list-style:none;padding:0;max-height:640px}
.page{position:absolute;top:%(haut)spx;left:80px;font-family:'Figtree',sans-serif;font-size:28px;color:#B4532A;letter-spacing:.08em}
.marque{font-family:'Figtree',sans-serif;font-size:40px;font-weight:600;color:#B4532A;margin-top:18px}
.accroche .titre{font-size:%(ta)spx}
.accroche .photo{order:2;margin-top:36px}
.photo + .txt{margin-top:36px}
.plein .photo{position:absolute;inset:0;border:0;border-radius:0;margin:0}
.plein::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(to bottom,rgba(24,16,9,.62) 0%%,rgba(24,16,9,.25) 34%%,rgba(24,16,9,0) 52%%)}
.plein .txt,.plein .page{position:relative;z-index:2}
.plein .page{position:absolute;color:#FDFBF7}
.plein .titre{font-family:'Figtree',sans-serif;font-weight:800;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45);font-size:%(tp)spx;line-height:1.15}
.plein .sous,.plein .points{color:#fff;font-weight:600;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.plein .marque{color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.comparatif,.preuve:not(:has(.photo)){justify-content:center}
.comparatif .titre{font-size:%(ta)spx}
.comparatif .points{font-size:60px;line-height:1.6}
"""

JS = """<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('.txt,.titre,.sous,.points')){const m=parseFloat(getComputedStyle(e).fontSize)*0.3;if(e.scrollHeight>e.clientHeight+m||e.scrollWidth>e.clientWidth+m){document.body.setAttribute('data-debord','1')}}const ph=document.querySelector('.cadre:not(.plein) .photo');if(ph&&ph.offsetHeight<document.querySelector('.cadre').clientHeight*0.35){document.body.setAttribute('data-debord','1')}document.body.setAttribute('data-pret','1')})</script>"""


def _txt(s):
    """Échappe, puis colle « : ? ! ; » au mot précédent par une espace fine insécable."""
    s = re.sub(r"(\d) (cm|mm|kg|m|h|€|%)(?=\W|$)", "\\1\u00a0\\2", escape(s, quote=False))
    return re.sub(r" ([:?!;])", "\u202f\\1", s)


def slide_html(slide, fmt, n, total, racine):
    w, h = FORMATS[fmt]
    sure = "padding-top:250px;padding-bottom:420px;padding-right:140px;" if fmt == "tiktok" else ""
    css = CSS % {"ys": _police("youngserif-latin.woff2"), "ft": _police("figtree-latin.woff2"),
                 "w": w, "h": h, "sure": sure, "cadrage": slide.get("cadrage", "50% 50%"),
                 "tt": 64, "ta": 84 if fmt == "tiktok" else 74, "mt": 300,
                 "tp": 76 if fmt == "tiktok" else 68, "haut": 200 if fmt == "tiktok" else 36}
    t = slide.get("type")
    photo = ""
    if slide.get("image"):
        uri = (Path(racine) / slide["image"]).resolve().as_uri()
        photo = f'<div class="photo"><img src="{uri}" alt=""></div>'
    titre = f'<h1 class="titre">{_txt(slide["titre"])}</h1>' if slide.get("titre") else ""
    sous = f'<p class="sous">{_txt(slide["sous_titre"])}</p>' if slide.get("sous_titre") else ""
    points = ""
    if slide.get("points"):
        points = '<ul class="points">' + "".join(f"<li>{_txt(p)}</li>" for p in slide["points"]) + "</ul>"
    marque = '<p class="marque">chateliers.com</p>' if t == "cta" else ""
    texte = f'<div class="txt">{titre}{sous}{points}{marque}</div>'
    if slide.get("plein"):
        corps = photo + texte
        t += " plein"
    else:
        corps = (texte + photo) if t == "accroche" else (photo + texte)
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body><div class="cadre {t}"><span class="page">{n}/{total}</span>{corps}</div>{JS}</body></html>')
