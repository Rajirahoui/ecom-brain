# -*- coding: utf-8 -*-
"""Transformations communes maquette → sections Liquid."""
import re, json, os

SP = "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/321756c8-acdf-42e0-b03a-cb9658befcd8/scratchpad"
M = f"{SP}/maquette"
CDN = json.load(open(f"{SP}/maquette/cdn_urls.json")) if os.path.exists(f"{SP}/maquette/cdn_urls.json") else json.load(open(f"{SP}/cdn_urls.json"))
VAR = json.load(open(f"{SP}/variant_ids.json"))

SLIDE = {f"s{i:02d}.jpg": None for i in range(1, 13)}
_sq = ["01-packshot","02-bois","03-poids","04-avis","05-emotion","06-hauteur","07-pieces","08-montage","09-sisal","10-niche","11-synthese","12-carton"]
IMGMAP = {}
for i, stem in enumerate(_sq, 1):
    IMGMAP[f"s{i:02d}.jpg"] = CDN[f"chatelier-massif-{stem}.png"]
IMGMAP.update({
  "hero-salon.jpg": CDN["chatelier-hero-salon.png"],
  "detail-menuiserie.jpg": CDN["chatelier-detail-menuiserie.png"],
  "housse-bouclette.jpg": CDN["chatelier-housse-bouclette.png"],
  "mainecoon-plateau.jpg": CDN["chatelier-mainecoon-plateau.png"],
  "poteau-sisal.jpg": CDN["chatelier-poteau-sisal.png"],
  "salon-homme.jpg": CDN["chatelier-salon-homme.png"],
  "detail-bouclette.jpg": CDN["chatelier-detail-bouclette.jpg"],
  "detail-sisal.jpg": CDN["chatelier-detail-sisal.jpg"],
  "hero-produit.jpg": CDN["chatelier-hero-produit.jpg"],
  "salon.jpg": CDN["chatelier-salon.jpg"],
})

BUMP_DESK = (
  '{% if herbe_v and herbe_v.available %}<label style="border: 1px dashed #C9B99F; border-radius: 12px; padding: 12px 16px; display: flex; align-items: center; gap: 12px; background: #F5EFE6; cursor: pointer;"><input type="checkbox" class="ch-bump" data-variant="{{ herbe_v.id }}" style="width: 18px; height: 18px; accent-color: #B4532A; flex-shrink: 0; margin: 0;"><span style="display: flex; flex-direction: column; gap: 1px; flex-grow: 1;"><span style="font-size: 13.5px; font-weight: 600;">Ajouter l\'herbe à chat séchée</span><span style="font-size: 12px; color: #8A7860;">Pour guider votre chat vers l\'arbre les premiers jours</span></span><span style="font-size: 14px; font-weight: 700; white-space: nowrap;">{{ herbe_v.price | money_without_currency }} €</span></label>{% endif %}'
)

BUMP_MOB = (
  '{% if herbe_v and herbe_v.available %}<label style="border: 1px dashed #C9B99F; border-radius: 12px; padding: 14px; display: flex; align-items: center; gap: 12px; background: #F5EFE6; cursor: pointer;"><input type="checkbox" class="ch-bump" data-variant="{{ herbe_v.id }}" style="width: 20px; height: 20px; accent-color: #B4532A; flex-shrink: 0; margin: 0;"><span style="display: flex; flex-direction: column; gap: 2px; flex-grow: 1;"><span style="font-size: 14.5px; font-weight: 700;">Ajouter l\'herbe à chat séchée</span><span style="font-size: 12.5px; line-height: 1.35; color: #5C4B3A;">Pour guider votre chat vers l\'arbre les premiers jours</span></span><span style="font-size: 15px; font-weight: 700; white-space: nowrap;">{{ herbe_v.price | money_without_currency }} €</span></label>{% endif %}'
)

def blocks(page):
    t = open(f"{M}/{page}.dc.html", encoding="utf-8").read()
    start = t.find('<div', t.find('</helmet>'))
    body = t[start:]
    body = body[:body.rfind('</div>')]
    parts = re.split(r'\n  <!-- (.*?) -->\n', body)
    order, bl = [], {}
    for i in range(1, len(parts), 2):
        order.append(parts[i].strip()); bl[parts[i].strip()] = parts[i+1]
    return order, bl

def swap_imgs(t):
    for k, v in IMGMAP.items():
        t = t.replace(f'src="{k}"', f'src="{v}"')
    return t

def purge_common(t):
    # barrés
    t = re.sub(r'<span[^>]*text-decoration: line-through[^>]*>[^<]*</span>', '', t)
    # badges économisez (span ou div)
    t = re.sub(r'<(span|div)[^>]*>ÉCONOMISEZ[^<]*</\1>', '', t)
    # compteurs 04 j / 11 h / 26 m
    t = re.sub(r'<span[^>]*>0?4 j</span>\s*<span[^>]*>11 h</span>\s*<span[^>]*>26 m</span>', '', t)
    t = re.sub(r'<(span|div)[^>]*>\s*(fin dans|Offre de lancement, fin dans|Offre de lancement jusqu\'au \[date\] ·?)\s*</\1>', '', t)
    # badges d'économie (−70 €, −40 €…) : même famille que les barrés
    t = re.sub(r'<(div|span)[^>]*>−\s?\d+\s?€</\1>', '', t)
    return t

def scan(t, page):
    banned = ["876", "4,9/5", "Karim<", "Julie<", "Marc<", "Achat vérifié", "line-through",
              "ÉCONOMISEZ", "04 j", "11 h", "26 m", "fin dans", "-28 %", "JUSQU'À",
              "2 à 9", "24 h ouvrées", "165 cm", "165 CM", "Ø 12", "20 kg", "18 kg",
              "60 × 45", "40 × 30", "abarit d'empreinte", "Imprimer", "1:04",
              "18 s", "9 s", "ans son", "9,90", "compte à rebours", "−70", "−50", "−40", "−10 €"]
    hits = [b for b in banned if b in t]
    if hits:
        raise SystemExit(f"[{page}] TOKENS INTERDITS RESTANTS : {hits}")

def sub(t, pat, rep, n_expected, flags=0, page="?"):
    new, n = re.subn(pat, rep, t, flags=flags)
    assert n == n_expected, f"[{page}] motif « {pat[:60]} » : {n} occurrence(s), attendu {n_expected}"
    return new

def section(name, inner, extra_css="", schema_name=None):
    schema_name = schema_name or name
    return f"""{{% comment %}} Généré depuis la maquette CHATELIERS v5 (canvas 75b1667d), purge gate/GMC appliquée. Ne pas éditer à la main : la maquette fait foi. {{% endcomment %}}
<div class="ch-root">
{inner}
</div>
<style>
.ch-root .ch-desk {{ display: block; }}
.ch-root .ch-mob {{ display: none; }}
@media (max-width: 767px) {{ .ch-root .ch-desk {{ display: none; }} .ch-root .ch-mob {{ display: block; }} }}
{extra_css}
</style>
{{% schema %}}
{{ "name": "{schema_name}", "settings": [], "presets": [{{ "name": "{schema_name}" }}] }}
{{% endschema %}}
"""

def _div_bounds(t, label_idx, anchor):
    """Bornes du div englobant : remonte au dernier `anchor` avant label, équilibre les <div>."""
    start = t.rfind(anchor, 0, label_idx)
    assert start >= 0, f"anchor introuvable avant {label_idx}"
    depth, i = 0, start
    while i < len(t):
        m = re.compile(r'<div\b|</div>').search(t, i)
        assert m, "déséquilibre div"
        if m.group(0) == '<div': depth += 1
        else: depth -= 1
        i = m.end()
        if depth == 0: return start, i
    raise AssertionError("fin non trouvée")

def remove_row(t, label, anchor='<div style="display: flex; align-items: center;'):
    i = t.find(label)
    assert i >= 0, f"label absent : {label}"
    s, e = _div_bounds(t, i, anchor)
    return t[:s] + t[e:]

def tag_row(t, label, attrs, anchor='<div style="border'):
    """Ajoute des attributs au div englobant et class ch-dot au rond intérieur."""
    i = t.find(label)
    assert i >= 0, f"label absent : {label}"
    s, e = _div_bounds(t, i, anchor)
    row = t[s:e]
    row = row.replace('<div style="', f'<div {attrs} style="', 1)
    row = re.sub(r'<div style="(width: \d+px; height: \d+px; border-radius: 50%;[^"]*)"',
                 r'<div class="ch-dot" style="\1"', row, count=1)
    return t[:s] + row + t[e:]

def balance_divs(t, page="?"):
    """Supprime les </div> orphelins (curseur négatif) et ferme les <div> restés ouverts."""
    out, depth, removed = [], 0, 0
    pos = 0
    for m in re.finditer(r'<div\b|</div>', t):
        if m.group(0) == '<div':
            depth += 1
        else:
            if depth == 0:
                out.append(t[pos:m.start()]); pos = m.end(); removed += 1
                continue
            depth -= 1
    out.append(t[pos:])
    t = "".join(out)
    if depth > 0:
        t += "</div>" * depth
    if removed or depth:
        print(f"  [{page}] équilibrage : {removed} fermant(s) retirés, {depth} ajoutés")
    return t
