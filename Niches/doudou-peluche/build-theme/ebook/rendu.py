"""Rendu HTML A4 du guide « Les 7 premiers jours ».

Un seul fichier HTML, douze sections de 794 x 1123 px, imprime en PDF par
`_Scripts/cdp_headless.imprimer_pdf`. Mise en page reprise du guide Chateliers
(`output/ebook-chateliers/build.py`), reteintee aux tokens de `theme/assets/calinuage.css`.

Les deux polices sont lues dans le theme et inlinees : un @import Google Fonts
coutait 73 % du LCP sur chateliers, et ici il rendrait l'impression dependante du reseau.

`images` fait correspondre la cle `image` d'une page a un fichier. Une cle absente
laisse un bloc vide a la place, pour que la mise en page se travaille avant la serie.
"""
import base64
import html as _html
from pathlib import Path

ICI = Path(__file__).resolve().parent
THEME = ICI.parent / "theme" / "assets"

CREME, ENCRE, BLEU = "#FBF8F2", "#273444", "#3D6A8E"
BLEU_CLAIR, BLEU_PALE, FILET = "#CFE3F2", "#EAF3FA", "#E3DDD2"
LARGEUR, HAUTEUR = 794, 1123
MIMES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}


def _police(fichier):
    return base64.b64encode((THEME / fichier).read_bytes()).decode()


def _img(chemin, classe):
    """Balise image inlinee, ou bloc vide si le fichier manque."""
    chemin = Path(chemin) if chemin else None
    if not chemin or not chemin.exists():
        return f'<div class="{classe} vide"></div>'
    mime = MIMES.get(chemin.suffix.lower(), "image/png")
    donnees = base64.b64encode(chemin.read_bytes()).decode()
    return f'<img class="{classe}" src="data:{mime};base64,{donnees}">'


def _e(texte):
    """Echappe, mais garde les <br> volontaires des titres."""
    return _html.escape(texte).replace("&lt;br&gt;", "<br>")


def _art(page, images):
    chemin = (images or {}).get(page.get("image"))
    bloc = _img(chemin, "art-img")
    legende = f'<div class="legende">{_e(page["legende"])}</div>' if page.get("legende") else ""
    return f'<div class="art">{bloc}</div>{legende}'


def _note(page):
    if not page.get("note"):
        return ""
    titre = f'<b>{_e(page.get("note_titre", ""))}</b>' if page.get("note_titre") else ""
    return f'<div class="note">{titre}<p>{_e(page["note"])}</p></div>'


def _corps(page, images):
    t = page["type"]
    eyebrow = f'<div class="eyebrow">{_e(page["eyebrow"])}</div>' if page.get("eyebrow") else ""

    if t == "couverture":
        return (f'{eyebrow}<h1>{_e(page["titre"])}</h1>'
                f'<p class="chapeau">{_e(page["chapeau"])}</p>'
                f'{_img((images or {}).get(page.get("image")), "cover")}'
                f'<div class="bas">{_e(page["bas"])}</div>')

    if t == "intro":
        puces = "".join(f"<p>&#9633; {_e(p)}</p>" for p in page["puces"])
        return (f'{eyebrow}<h2>{_e(page["titre"])}</h2>'
                f'<p class="chapeau">{_e(page["chapeau"])}</p>'
                f'{_art(page, images)}<div class="puces">{puces}</div>{_note(page)}')

    if t == "jour":
        n = page["numero"]
        points = "".join('<i class="%s"></i>' % ("on" if j <= n else "") for j in range(1, 8))
        return (f'<div class="dayline"><span class="eyebrow">JOUR {n:02d}</span>'
                f'<div class="progress">{points}</div></div>'
                f'<h2>{_e(page["titre"])}</h2>{_art(page, images)}'
                f'<div class="geste"><h3>LE GESTE DU JOUR</h3><p>{_e(page["geste"])}</p></div>'
                f'<div class="repere"><b>Le repère utile</b><p>{_e(page["repere"])}</p></div>'
                f'<div class="eviter"><b>À éviter</b><p>{_e(page["eviter"])}</p></div>{_note(page)}')

    if t == "depannage":
        cas = "".join(f"<div><b>{_e(q)}</b><p>{_e(r)}</p></div>" for q, r in page["cas"])
        return (f'{eyebrow}<h2>{_e(page["titre"])}</h2>'
                f'<p class="chapeau">{_e(page["chapeau"])}</p>'
                f'<div class="cas">{cas}</div>{_note(page)}')

    if t == "memo":
        points = "".join(f'<p><span>{i:02d}</span> {_e(p)}</p>'
                         for i, p in enumerate(page["points"], 1))
        lignes = "".join(f"<b>{_e(l)}</b><div></div>" for l in page["lignes"])
        return (f'{eyebrow}<h2>{_e(page["titre"])}</h2><div class="memo-points">{points}</div>'
                f'<div class="lignes">{lignes}</div>{_note(page)}')

    sources = "".join(f'<a href="{u}">{_e(libelle)} &#8599;</a>' for libelle, u in page["sources"])
    return (f'{eyebrow}<h2>{_e(page["titre"])}</h2>'
            f'<p class="chapeau">{_e(page["chapeau"])}</p>'
            f'<a class="contact" href="mailto:{page["contact"]}">{page["contact"]}</a>'
            f'<a class="lien" href="{page["lien_contact"]}">Nous écrire &#8594;</a>'
            f'<div class="sources"><h3>POUR ALLER PLUS LOIN</h3>{sources}'
            f'<p>Conseils généraux. Pour votre enfant en particulier, votre médecin reste la référence.</p></div>'
            f'<div class="signature">{_e(page["signature"])}</div>')


def css():
    return f"""@font-face{{font-family:'Fraunces';src:url(data:font/woff2;base64,{_police('fraunces-latin.woff2')}) format('woff2');font-weight:400 700;font-display:block}}
@font-face{{font-family:'Nunito';src:url(data:font/woff2;base64,{_police('nunito-latin.woff2')}) format('woff2');font-weight:400 800;font-display:block}}
*{{box-sizing:border-box}}
body{{margin:0;background:#ccc;color:{ENCRE};font-family:'Nunito',system-ui,sans-serif}}
.page{{width:{LARGEUR}px;height:{HAUTEUR}px;background:{CREME};position:relative;padding:44px 64px;overflow:hidden;margin:20px auto;page-break-after:always}}
header{{font-family:'Fraunces',Georgia,serif;font-size:23px;letter-spacing:1.5px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {FILET};padding-bottom:17px;margin-bottom:34px}}
header span{{font-family:'Nunito',sans-serif;font-size:11px;letter-spacing:1.6px;font-weight:800;color:{BLEU}}}
footer{{position:absolute;bottom:30px;left:64px;right:64px;display:flex;justify-content:space-between;border-top:1px solid {FILET};padding-top:15px;font-size:11px;letter-spacing:1.4px;font-weight:800;color:{BLEU}}}
.eyebrow{{font-size:12px;letter-spacing:2px;font-weight:800;color:{BLEU}}}
h1,h2{{font-family:'Fraunces',Georgia,serif;font-weight:600;letter-spacing:-1.4px;line-height:1.07;margin:18px 0 18px}}
h1{{font-size:70px}}h2{{font-size:52px}}
h3{{font-size:11px;letter-spacing:1.8px;color:{BLEU};margin:0 0 8px;font-weight:800}}
p{{font-size:21px;line-height:1.45;margin:7px 0}}
b{{font-size:16px}}
.chapeau{{font-size:23px;line-height:1.4}}
.art{{height:300px;background:{BLEU_PALE};border-radius:20px;margin:20px 0 6px;overflow:hidden}}
.art-img{{width:100%;height:100%;object-fit:cover;display:block}}
.vide{{width:100%;height:100%;background:{BLEU_CLAIR}}}
.legende{{text-align:center;font-size:11px;letter-spacing:1.6px;font-weight:800;color:{BLEU};margin-bottom:16px}}
.geste{{margin-bottom:14px}}
.repere{{background:{BLEU_PALE};padding:15px 20px;border-radius:14px;margin-top:12px}}
.repere p,.eviter p{{font-size:18px;line-height:1.35}}
.eviter{{border-left:3px solid {BLEU};padding-left:17px;margin-top:14px}}
.eviter b{{color:{BLEU}}}
.note{{background:{ENCRE};color:{CREME};padding:20px 24px;border-radius:16px;margin-top:20px}}
.note p{{font-size:19px}}
.puces p{{font-size:21px;margin:15px 0}}
.cover{{position:absolute;left:64px;top:430px;width:666px;height:520px;object-fit:cover;object-position:center 62%;border-radius:200px 200px 16px 16px;display:block}}
.cover.vide{{position:absolute;left:64px;top:430px;width:666px;height:520px;border-radius:200px 200px 16px 16px}}
.bas{{position:absolute;left:64px;top:980px;font-size:19px}}
.cas>div{{padding:17px 0;border-bottom:1px solid {FILET}}}
.cas b{{font-family:'Fraunces',Georgia,serif;font-weight:600;font-size:24px}}
.cas p{{font-size:19px}}
.memo-points{{margin:24px 0}}
.memo-points p{{display:flex;gap:18px;align-items:center;font-size:21px;padding:13px 0;border-bottom:1px solid {FILET}}}
.memo-points span{{font-family:'Fraunces',Georgia,serif;color:{BLEU};font-size:28px}}
.lignes{{margin-top:16px}}
.lignes div{{height:36px;border-bottom:1px solid {FILET};margin-bottom:18px}}
.dayline{{display:flex;align-items:center;justify-content:space-between}}
.progress{{display:flex;gap:6px}}
.progress i{{height:5px;width:24px;background:{FILET};border-radius:3px}}
.progress .on{{background:{BLEU}}}
.fin{{background:{ENCRE};color:{CREME}}}
.fin .eyebrow,.fin h3{{color:{BLEU_CLAIR}}}
.fin header,.fin footer{{border-color:#4A5A6E}}
.fin header span,.fin footer{{color:{BLEU_CLAIR}}}
.fin h2{{font-size:56px}}
.contact{{display:block;color:{CREME};font-size:28px;text-decoration:none;margin:24px 0 10px}}
.lien{{color:{BLEU_CLAIR};font-size:19px}}
.sources{{margin-top:40px;border-top:1px solid #4A5A6E;padding-top:22px}}
.sources a{{display:block;color:{BLEU_PALE};font-size:16px;margin:11px 0}}
.sources p{{font-size:14px;line-height:1.4;color:#A8B6C4;margin-top:18px}}
.signature{{font-family:'Fraunces',Georgia,serif;font-size:22px;margin-top:26px;color:{BLEU_CLAIR}}}
@page{{size:{LARGEUR}px {HAUTEUR}px;margin:0}}
@media print{{body{{background:none}}.page{{margin:0}}}}"""


def html(pages, images):
    sections = []
    for n, page in enumerate(pages, 1):
        classe = "page " + page["type"]
        sections.append(
            f'<section class="{classe}">'
            f'<header>CALINUAGE<span>LE GUIDE DES PREMIERS JOURS</span></header>'
            f'{_corps(page, images)}'
            f'<footer><span>LES 7 PREMIERS JOURS</span><span>{n:02d} / {len(pages)}</span></footer>'
            f'</section>')
    return ('<!doctype html><html lang="fr"><head><meta charset="UTF-8">'
            '<title>Calinuage, les 7 premiers jours</title><style>' + css() + '</style></head><body>'
            + "".join(sections) + '</body></html>')
