"""Statiques Meta (pub image unique, 1080 x 1350) : une fiche -> une page HTML -> un JPEG.

Méthode : 05_CERVEAU_META_ADS/Creatives_et_Briefs/Funnel_Creatif_et_Natives § 4.
Un message par pub, titre dominant, trois bénéfices au plus, pas de logo, produit en usage.
"""
import json, re, sys, tempfile
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gabarit, valider as V  # noqa: E402
import rendre as RD  # noqa: E402

W, H = 1080, 1350
FORMATS = {"annote", "duel", "temoignage", "offre", "note", "liste", "titre"}

CSS = """
@font-face{font-family:'Young Serif';src:url(data:font/woff2;base64,%(ys)s) format('woff2')}
@font-face{font-family:'Figtree';src:url(data:font/woff2;base64,%(ft)s) format('woff2')}
*{margin:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#F5EFE6;color:#2B1F14;font-family:'Figtree',sans-serif}
.cadre{position:relative;width:1080px;height:1350px;display:flex;flex-direction:column;padding:80px 70px}
.titre{font-family:'Young Serif',Georgia,serif;font-size:86px;line-height:1.08;text-wrap:balance;max-height:300px;overflow:visible}
.sous{font-size:44px;line-height:1.3;margin-top:18px;max-height:180px}
.bas{margin-top:auto;font-size:46px;font-weight:700;color:#B4532A;max-height:120px}
.img{width:100%%;height:100%%;display:block}
/* annoté */
.annote .zone{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:250px minmax(0,1fr) 250px;grid-template-rows:minmax(0,1fr);gap:10px;margin:30px 0}
.annote .zone .centre{min-height:0;mix-blend-mode:multiply}
.annote .zone img{width:100%%;height:100%%;object-fit:contain}
.annote .col{display:flex;flex-direction:column;justify-content:space-around;height:100%%}
.etiquette{background:#FDFBF7;border:3px solid #2B1F14;border-radius:22px;padding:16px 18px;font-size:34px;font-weight:700;line-height:1.15;position:relative}
.col.g .etiquette::after{content:"→";position:absolute;right:-48px;top:50%%;transform:translateY(-50%%);font-size:52px}
.col.d .etiquette::before{content:"←";position:absolute;left:-48px;top:50%%;transform:translateY(-50%%);font-size:52px}
/* duel */
.duel .paire{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:40px}
.duel .moitie{display:flex;flex-direction:column;min-height:0}
.duel .moitie .ph{flex:1 1 auto;min-height:0;border-radius:24px;overflow:hidden}
.duel .moitie img{width:100%%;height:100%%;object-fit:cover}
.duel .lib{font-size:46px;font-weight:800;line-height:1.15;margin-top:22px;height:112px}
.duel .g .lib{color:#7a6a5a}.duel .d .lib{color:#2B1F14}
/* témoignage */
.temoignage{padding:0}
.temoignage .ph{height:760px;overflow:hidden}.temoignage .ph img{width:100%%;height:100%%;object-fit:cover}
.temoignage .texte{padding:56px 70px 70px;display:flex;flex-direction:column;flex:1}
.citation{font-family:'Young Serif',Georgia,serif;font-size:50px;line-height:1.2;max-height:330px}
.citation::before{content:"« "}.citation::after{content:" »"}
.source{font-size:30px;color:#6b5a4a;margin-top:24px}
/* pleine page */
.plein{padding:0;color:#fff}
.plein .ph{position:absolute;inset:0}.plein .ph img{width:100%%;height:100%%;object-fit:cover}
.plein::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(to bottom,rgba(24,16,9,.66) 0%%,rgba(24,16,9,.2) 40%%,rgba(24,16,9,0) 55%%,rgba(24,16,9,.55) 100%%)}
.plein .haut,.plein .pied{position:relative;z-index:2;padding:80px 70px 0}
.plein .pied{margin-top:auto;padding:0 70px 80px}
.plein .titre{font-family:'Figtree',sans-serif;font-weight:800;font-size:96px;text-shadow:0 3px 18px rgba(0,0,0,.45)}
.plein .sous,.plein .bas{color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.offre .titre{font-size:120px}
/* note iPhone */
.note{background:#fff;padding:60px 64px;font-family:-apple-system,'Figtree',sans-serif}
.note .entete{color:#d4a017;font-size:40px;font-weight:600;margin-bottom:40px}
.note .date{color:#9a9a9a;font-size:28px;text-align:center;margin-bottom:28px}
.note .titre{font-family:-apple-system,'Figtree',sans-serif;font-weight:800;font-size:84px;margin-bottom:60px;max-height:none}
.note ul{list-style:none;padding:0}
.note li{font-size:58px;line-height:1.3;margin:0 0 54px;padding-left:92px;position:relative}
.note li::before{content:"";position:absolute;left:0;top:10px;width:56px;height:56px;border:4px solid #c8c8c8;border-radius:50%%}
/* liste */
.liste .rang{display:grid;grid-template-columns:260px 1fr auto;align-items:center;gap:30px;margin-top:34px}
.liste .rang img{width:260px;height:230px;object-fit:cover;border-radius:20px}
.liste .nom{font-size:42px;font-weight:700;line-height:1.15}.liste .prix{font-size:46px;font-weight:800;color:#B4532A}
.liste .total{margin-top:auto;border-top:3px solid #2B1F14;padding-top:26px;display:flex;justify-content:space-between;font-size:54px;font-weight:800}
"""


CACHE = Path(tempfile.gettempdir()) / "statiques-cache"


def _uri(racine, chemin, rogner=False):
    """Image prête pour Chrome : JPEG léger (un PNG de 3 Mo n'est pas décodé à temps), packshot rogné si demandé."""
    src = (Path(racine) / chemin).resolve()
    if not rogner and src.stat().st_size < 1_500_000:
        return src.as_uri()
    CACHE.mkdir(exist_ok=True)
    dst = CACHE / f"{abs(hash((str(src), rogner)))}.jpg"
    if not dst.exists():
        im = Image.open(src).convert("RGB")
        if rogner:
            gris = im.convert("L").point(lambda v: 255 if v < 238 else 0)
            boite = gris.getbbox()
            if boite:
                m = 30
                im = im.crop((max(0, boite[0] - m), max(0, boite[1] - m), min(im.width, boite[2] + m), min(im.height, boite[3] + m)))
        im.thumbnail((1600, 1600))
        im.save(dst, quality=90)
    return dst.as_uri()


def _img(racine, chemin, cadrage="50% 50%", rogner=False):
    return f'<img class="img" src="{_uri(racine, chemin, rogner)}" style="object-position:{cadrage}" alt="">'


def _corps(s, racine):
    t, f = gabarit._txt, s["format"]
    titre = f'<h1 class="titre">{t(s["titre"])}</h1>' if s.get("titre") else ""
    sous = f'<p class="sous">{t(s["sous_titre"])}</p>' if s.get("sous_titre") else ""
    bas = f'<p class="bas">{t(s["bas"])}</p>' if s.get("bas") else ""
    if f == "annote":
        pts = s.get("points", [])
        g = [p for i, p in enumerate(pts) if i % 2 == 0]
        d = [p for i, p in enumerate(pts) if i % 2 == 1]
        col = lambda c, xs: f'<div class="col {c}">' + "".join(f'<div class="etiquette">{t(x)}</div>' for x in xs) + "</div>"
        return titre + f'<div class="zone">{col("g", g)}<div class="centre">{_img(racine, s["image"], rogner=True)}</div>{col("d", d)}</div>' + bas
    if f == "duel":
        m = lambda c, x: (f'<div class="moitie {c}"><div class="ph">{_img(racine, x["image"], x.get("cadrage", "50% 50%"))}</div>'
                          f'<p class="lib">{t(x["texte"])}</p></div>')
        return titre + f'<div class="paire">{m("g", s["gauche"])}{m("d", s["droite"])}</div>' + bas
    if f == "temoignage":
        return (f'<div class="ph">{_img(racine, s["image"], s.get("cadrage", "50% 50%"))}</div><div class="texte">'
                f'<p class="citation">{t(s["citation"])}</p><p class="source">{t(s["source"])}</p>{bas}</div>')
    if f in ("offre", "titre"):
        return (f'<div class="ph">{_img(racine, s["image"], s.get("cadrage", "50% 50%"))}</div>'
                f'<div class="haut">{titre}{sous}</div><div class="pied">{bas}</div>')
    if f == "note":
        lignes = "".join(f"<li>{t(x)}</li>" for x in s["lignes"])
        return f'<p class="entete">‹ Notes</p><p class="date">{t(s.get("date", ""))}</p>{titre}<ul>{lignes}</ul>'
    if f == "liste":
        rangs = "".join(f'<div class="rang">{_img(racine, x["image"], x.get("cadrage", "50% 50%"))}'
                        f'<p class="nom">{t(x["texte"])}</p><p class="prix">{t(x["prix"])}</p></div>' for x in s["lignes"])
        return titre + rangs + f'<div class="total"><span>Total</span><span>{t(s["total"])}</span></div>'
    raise ValueError(f"format inconnu {f}")


def html(s, racine):
    css = CSS % {"ys": gabarit._police("youngserif-latin.woff2"), "ft": gabarit._police("figtree-latin.woff2")}
    classes = {"titre": "photo-titre"}.get(s["format"], s["format"]) + (" plein" if s["format"] in ("offre", "titre") else "")
    js = gabarit.JS.replace(".txt,.titre,.sous,.points", ".titre,.sous,.bas,.citation,.lib,.nom")
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body><div class="cadre {classes}">{_corps(s, racine)}</div>{js}</body></html>')


def _textes(s):
    for k in ("titre", "sous_titre", "bas", "citation", "total", "legende"):
        if s.get(k):
            yield k, s[k]
    for k in ("points", "lignes"):
        for x in s.get(k, []):
            yield k, x if isinstance(x, str) else x.get("texte", "") + " " + x.get("prix", "")
    for k in ("gauche", "droite"):
        if s.get(k):
            yield k, s[k]["texte"]


def _images(s):
    if s.get("image"):
        yield s["image"]
    for k in ("gauche", "droite"):
        if s.get(k):
            yield s[k]["image"]
    for x in s.get("lignes", []):
        if isinstance(x, dict):
            yield x["image"]


def valider(s, racine):
    sid, err = s.get("id", "?"), []
    if s.get("format") not in FORMATS:
        err.append(f"{sid}: format {s.get('format')} inconnu")
    if len(s.get("points", [])) > 3:
        err.append(f"{sid}: plus de 3 bénéfices")
    for chemin in _images(s):
        if not (Path(racine) / chemin).is_file():
            err.append(f"{sid}: image introuvable {chemin}")
    for ou, txt in _textes(s):
        if any(c in txt for c in "—–"):
            err.append(f"{sid}: {ou} contient un tiret cadratin")
        if any(re.search(m, txt, re.I) for m in V.URGENCE):
            err.append(f"{sid}: {ou} fausse urgence")
        if re.search(V.REMISE, txt, re.I) and not s.get("promo_reelle"):
            err.append(f"{sid}: {ou} remise sans promo_reelle")
    return err


def rendre(s, racine, sortie):
    sortie = Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    page = tmp / f"{s['id']}.html"
    page.write_text(html(s, racine), encoding="utf-8")
    pb = []
    dom = RD._chrome(W, H, "--dump-dom", page.as_uri()).stdout
    if 'data-pret="1"' not in dom:
        pb.append(f"{s['id']} : page jamais prête")
    if 'data-debord="1"' in dom:
        pb.append(f"{s['id']} : le texte déborde")
    png = tmp / f"{s['id']}.png"
    RD._chrome(W, H, f"--screenshot={png}", page.as_uri())
    im = Image.open(png).convert("RGB")
    if im.size != (W, H):
        pb.append(f"{s['id']} : {im.size}")
    im.save(sortie / f"{s['id']}.jpg", quality=92)
    return pb


def main():
    chemin = Path(sys.argv[1]).resolve()
    racine = chemin.parents[1]
    fiches = json.loads(chemin.read_text(encoding="utf-8"))
    err = [e for s in fiches for e in valider(s, racine)]
    if err:
        print("\n".join(err)); sys.exit(1)
    sortie = chemin.parent / "sortie-meta"
    for vieux in sortie.glob("*.jpg"):
        vieux.unlink()
    pb = []
    for s in fiches:
        pb += rendre(s, racine, sortie)
        print(s["id"], "rendu")
    RD._planche(sorted(sortie.glob("S*.jpg")), sortie / "planche.jpg")
    print("\n".join(pb) if pb else "aucun problème")
    sys.exit(1 if pb else 0)


if __name__ == "__main__":
    main()
