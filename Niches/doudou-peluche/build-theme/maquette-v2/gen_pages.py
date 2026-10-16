"""Genere les pages v2 de Calinuage avec l'en-tete, le pied et le style de AccueilV2."""
import json
import re
from pathlib import Path

P = Path(__file__).parent
SRC = (P / "AccueilV2.dc.html").read_text().splitlines()


def bloc(debut, fin):
    return "\n".join(SRC[debut - 1:fin])


HELMET = bloc(10, 65)
BAR = bloc(68, 68)
HEADER = bloc(70, 85)
FOOTER = bloc(275, 285)

LIENS = {
    '<a href="#">Doudous</a>': '<a href="CollectionV2.dc.html">Doudous</a>',
    '<a href="#">Peluches</a>': '<a href="CollectionV2.dc.html">Peluches</a>',
    '<a href="#">Coffrets naissance</a>': '<a href="CoffretV2.dc.html">Coffrets naissance</a>',
    '<a href="#">Sécurité</a>': '<a href="SecuriteV2.dc.html">Sécurité</a>',
    '<a href="#">Aide</a>': '<a href="AideV2.dc.html">Aide</a>',
    '<a href="#" style="display: flex; align-items: center; gap: 10px" aria-label="Calinuage, accueil">':
        '<a href="AccueilV2.dc.html" style="display: flex; align-items: center; gap: 10px" aria-label="Calinuage, accueil">',
    '<a href="#">Livraison</a>': '<a href="AideV2.dc.html">Livraison</a>',
    '<a href="#">Retours</a>': '<a href="AideV2.dc.html">Retours</a>',
    '<a href="#">Sécurité de nos doudous</a>': '<a href="SecuriteV2.dc.html">Sécurité de nos doudous</a>',
    '<a href="#">Contact</a>': '<a href="AideV2.dc.html">Contact</a>',
    '<a href="#">Mentions légales</a>': '<a href="LegalV2.dc.html">Mentions légales</a>',
    '<a href="#">CGV</a>': '<a href="LegalV2.dc.html">CGV</a>',
    '<a href="#">Confidentialité</a>': '<a href="LegalV2.dc.html">Confidentialité</a>',
}


def lier(html):
    for a, b in LIENS.items():
        html = html.replace(a, b)
    return html


HEADER_L = lier(HEADER).replace('onClick="{{openCart}}"', 'onClick="{{openCart}}" data-href="PanierV2.dc.html"')
FOOTER_L = lier(FOOTER)

EXTRA_CSS = """<style>
.chip{min-height:44px;padding:0 18px;border-radius:999px;border:2px solid #E3DDD2;background:#ffffff;font-family:inherit;font-weight:800;font-size:15px;color:#273444;cursor:pointer;transition:background .2s ease,border-color .2s ease,color .2s ease}
.chip[aria-pressed="true"]{background:#273444;border-color:#273444;color:#ffffff}
.prose{max-width:720px;margin:0 auto}
.prose h2{font-family:'Fraunces',Georgia,serif;font-variation-settings:'SOFT' 100;font-weight:600;font-size:30px;line-height:1.2;margin:44px 0 12px}
.prose p,.prose li{font-size:18px;line-height:1.75}
.h1s{font-size:50px}
.side{display:grid;grid-template-columns:260px minmax(0,1fr);gap:48px;align-items:start}
.cartg{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:40px;align-items:start}
.field{display:flex;flex-direction:column;gap:6px;font-weight:800;font-size:15px}
.field input,.field textarea,.field select{font-family:inherit;font-size:16px;padding:14px 16px;border-radius:16px;border:2px solid #E3DDD2;background:#ffffff;color:#273444}
@media (max-width:820px){.h1s{font-size:34px}.side,.cartg{grid-template-columns:minmax(0,1fr);gap:24px}.prose h2{font-size:24px}.prose p,.prose li{font-size:17px}}
</style>"""


def page(nom, titre, corps, logique, hauteur):
    helmet = HELMET.replace("</helmet>", "") + "\n" + EXTRA_CSS + "\n</helmet>"
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{helmet}
<div class="cn" style="background: #FBF8F2; color: #273444">

{BAR}

{HEADER_L}

{corps}

{FOOTER_L}

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{hauteur}}}}}'>
class Component extends DCLogic {{
{logique}
}}
</script>
</body>
</html>
"""
    assert "—" not in html, nom
    (P / f"{nom}.dc.html").write_text(html)


def mobile(nom, titre, hauteur):
    (P / f"{nom}Mobile.dc.html").write_text(f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre} mobile</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div>
<dc-import name="{nom}" hint-size="100%,{hauteur}px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":{hauteur}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
""")


CART_VALS = "cartCount: 0, hasCart: false, bumpClass: '', openCart: () => {},"

IMG = {
    "hero": "/_blob/d38b315544b71dc5dd4b53ab599f262e",
    "chambre": "/_blob/7e89892572cda02fddcfeae03013bb27",
    "a0": "/_blob/81ae7ef845044bb918dfe47464ac165e",
    "a1": "/_blob/634e6f15bf10cd5d4d5de2080c8425a5",
    "a2": "/_blob/783d416cdffc3493cbcd77f1d34c8642",
    "coffret": "/_blob/61a1d1980bc078c37390988bcf69606a",
    "double": "/_blob/1e1a2237f248728e50ec9e39fac1a3f6",
}

BEAR = """<svg width="62%" viewBox="0 0 200 200" aria-hidden="true"><circle cx="58" cy="52" r="22" fill="{F}"></circle><circle cx="142" cy="52" r="22" fill="{F}"></circle><circle cx="58" cy="52" r="11" fill="#F8F0E4"></circle><circle cx="142" cy="52" r="11" fill="#F8F0E4"></circle><ellipse cx="100" cy="150" rx="56" ry="44" fill="{F}"></ellipse><circle cx="100" cy="88" r="52" fill="{F}"></circle><ellipse cx="100" cy="104" rx="22" ry="17" fill="#F8F0E4"></ellipse><circle cx="82" cy="82" r="5" fill="#273444"></circle><circle cx="118" cy="82" r="5" fill="#273444"></circle><ellipse cx="100" cy="98" rx="7" ry="5" fill="#273444"></ellipse></svg>"""
BUNNY = """<svg width="62%" viewBox="0 0 200 200" aria-hidden="true"><ellipse cx="76" cy="44" rx="16" ry="40" fill="{F}"></ellipse><ellipse cx="124" cy="44" rx="16" ry="40" fill="{F}"></ellipse><ellipse cx="76" cy="46" rx="7" ry="28" fill="#F6CFC6"></ellipse><ellipse cx="124" cy="46" rx="7" ry="28" fill="#F6CFC6"></ellipse><ellipse cx="100" cy="152" rx="54" ry="42" fill="{F}"></ellipse><circle cx="100" cy="100" r="48" fill="{F}"></circle><circle cx="84" cy="96" r="5" fill="#273444"></circle><circle cx="116" cy="96" r="5" fill="#273444"></circle></svg>"""
CLOUD = """<svg width="70%" viewBox="0 0 180 120" aria-hidden="true"><path d="M30 104h118a24 24 0 0 0 2-47.9A38 38 0 0 0 82 40a30 30 0 0 0-52 16A24 24 0 0 0 30 104z" fill="{F}"></path><circle cx="74" cy="78" r="5" fill="#273444"></circle><circle cx="106" cy="78" r="5" fill="#273444"></circle><path d="M84 90q6 6 12 0" stroke="#273444" stroke-width="3" fill="none" stroke-linecap="round"></path></svg>"""
CHECK = """<span style="flex: none; width: 26px; height: 26px; border-radius: 50%; background: #EAF3FA; display: flex; align-items: center; justify-content: center; color: #3D6A8E"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg></span>"""


def illus(var="p"):
    f = "{{%s.fill}}" % var
    return (f'<sc-if value="{{{{{var}.isBear}}}}" hint-placeholder-val="{{{{ true }}}}">{BEAR.replace("{F}", f)}</sc-if>'
            f'<sc-if value="{{{{{var}.isBunny}}}}" hint-placeholder-val="{{{{ false }}}}">{BUNNY.replace("{F}", f)}</sc-if>'
            f'<sc-if value="{{{{{var}.isCloud}}}}" hint-placeholder-val="{{{{ false }}}}">{CLOUD.replace("{F}", f)}</sc-if>')


def titre_page(kick, h1, sous, fond="#EAF3FA"):
    return f"""<section style="background: {fond}; position: relative; overflow: hidden">
<svg class="cloud" style="position: absolute; top: 26px; right: 6%; opacity: .9" width="160" height="62" viewBox="0 0 180 70" aria-hidden="true"><path d="M30 66h118a22 22 0 0 0 2-43.9A34 34 0 0 0 86 10a26 26 0 0 0-46 14A21 21 0 0 0 30 66z" fill="#ffffff"></path></svg>
<div class="wrap" style="position: relative; padding-top: 56px; padding-bottom: 56px; display: flex; flex-direction: column; gap: 12px; max-width: 1200px">
<p class="kick" style="color: #3D6A8E; margin: 0">{kick}</p>
<h1 class="serif h1 h1s" style="font-weight: 600">{h1}</h1>
<p style="margin: 0; font-size: 19px; max-width: 640px">{sous}</p>
</div>
</section>"""


PRODUITS_JS = """const PRODS = [
      { name: 'Nuage, l\\u2019ourson', age: 0, color: 'Crème', bg: '#EAF3FA', fill: '#EADBC6', isBear: true, isBunny: false, isCloud: false },
      { name: 'Plume, le lapin', age: 1, color: 'Crème', bg: '#F4EEE4', fill: '#F1E9DE', isBear: false, isBunny: true, isCloud: false },
      { name: 'Céleste, le nuage', age: 2, color: 'Bleu ciel', bg: '#E2EEF7', fill: '#ffffff', isBear: false, isBunny: false, isCloud: true },
      { name: 'Cacao, l\\u2019ourson', age: 0, color: 'Cacao', bg: '#F7EBE7', fill: '#C9A98A', isBear: true, isBunny: false, isCloud: false },
      { name: 'Nuage, l\\u2019ourson', age: 0, color: 'Bleu ciel', bg: '#EAF3FA', fill: '#E4EEF6', isBear: true, isBunny: false, isCloud: false },
      { name: 'Plume, le lapin', age: 1, color: 'Cacao', bg: '#F4EEE4', fill: '#C9A98A', isBear: false, isBunny: true, isCloud: false }
    ];"""

# ---------------------------------------------------------------- Collection
COLL = titre_page("Doudous et peluches", "Les doudous Calinuage",
                  "Tous testés dès la naissance, chacun avec sa preuve de sécurité et sa matière écrites sur sa fiche.") + f"""
<section class="wrap" style="padding-top: 36px; padding-bottom: 16px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center" role="group" aria-label="Filtrer par animal">
<strong style="font-size: 15px; margin-right: 6px">Animal</strong>
<sc-for list="{{{{ageChips}}}}" as="c" hint-placeholder-count="4"><button class="chip" aria-pressed="{{{{c.on}}}}" onClick="{{{{c.pick}}}}">{{{{c.label}}}}</button></sc-for>
</div>
<div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center" role="group" aria-label="Filtrer par coloris">
<strong style="font-size: 15px; margin-right: 6px">Coloris</strong>
<sc-for list="{{{{colorChips}}}}" as="c" hint-placeholder-count="4"><button class="chip" aria-pressed="{{{{c.on}}}}" onClick="{{{{c.pick}}}}"><span style="display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: {{{{c.dot}}}}; margin-right: 8px; border: 1px solid #E3DDD2"></span>{{{{c.label}}}}</button></sc-for>
</div>
<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; border-top: 1px solid #E3DDD2; padding-top: 16px">
<span style="font-weight: 800" aria-live="polite">{{{{countLabel}}}}</span>
<label style="display: flex; gap: 10px; align-items: center; font-weight: 700; font-size: 15px">Trier<select style="font-family: inherit; font-size: 15px; padding: 10px 14px; border-radius: 999px; border: 2px solid #E3DDD2; background: #ffffff"><option>Nouveautés</option><option>Prix croissant</option><option>Prix décroissant</option></select></label>
</div>
</section>
<section class="wrap" style="padding-top: 12px; padding-bottom: 40px">
<div class="g4">
<sc-for list="{{{{shown}}}}" as="p" hint-placeholder-count="6">
<div class="reveal" style="display: flex; flex-direction: column; gap: 12px">
<a href="FicheV2.dc.html" class="card lift" style="aspect-ratio: 4 / 5; background: {{{{p.bg}}}}; display: flex; align-items: center; justify-content: center; position: relative">
{illus()}
<span style="position: absolute; top: 14px; left: 14px; background: #ffffff; font-size: 12px; font-weight: 800; padding: 6px 12px; border-radius: 999px; color: #3D6A8E">{{{{p.ageLabel}}}}</span>
</a>
<div style="display: flex; justify-content: space-between; gap: 8px; align-items: center">
<div style="display: flex; flex-direction: column"><strong style="font-size: 17px">{{{{p.name}}}}</strong><span style="font-size: 14px; opacity: .75">{{{{p.color}}}}</span><span style="font-weight: 800">[PRIX] €</span></div>
<button aria-label="Ajouter {{{{p.name}}}} au panier" style="flex: none; width: 48px; height: 48px; border-radius: 50%; border: 0; background: #3D6A8E; color: #ffffff; cursor: pointer; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg></button>
</div>
</div>
</sc-for>
</div>
<sc-if value="{{{{empty}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 40px; text-align: center; display: flex; flex-direction: column; gap: 14px; align-items: center"><strong class="serif" style="font-size: 26px; font-weight: 600">Aucun doudou pour ce choix</strong><button class="btn" onClick="{{{{reset}}}}" style="background: #3D6A8E; color: #ffffff">Voir tous les doudous</button></div></sc-if>
</section>
<section class="wrap" style="padding-top: 24px; padding-bottom: 88px">
<div class="card split reveal" style="background: #CFE3F2; padding: 40px; box-sizing: border-box">
<div style="aspect-ratio: 4 / 3; border-radius: 24px; overflow: hidden; border: 8px solid #ffffff"><img class="photo" src="{IMG['coffret']}" alt="Coffret ouvert avec un doudou ourson, un plaid bébé bleu ciel plié et une carte" loading="lazy"></div>
<div style="display: flex; flex-direction: column; gap: 16px">
<p class="kick" style="margin: 0; opacity: .8">Cadeau de naissance</p>
<h2 class="serif h2" style="font-weight: 600">Le coffret naissance, prêt à offrir</h2>
<p style="margin: 0; font-size: 18px">Un doudou, un plaid bébé tout doux et une carte avec votre message, dans une boîte qui se garde.</p>
<a class="btn" href="CoffretV2.dc.html" style="align-self: flex-start; background: #3D6A8E; color: #ffffff">Composer un coffret</a>
</div>
</div>
</section>"""

COLL_JS = f"""  constructor(props) {{ super(props); this.state = {{ age: -1, color: '' }}; }}
  renderVals() {{
    const s = this.state;
    {PRODUITS_JS}
    const AGES = ['Ourson', 'Lapin', 'Nuage'];
    const COLORS = [{{ label: 'Crème', dot: '#EADBC6' }}, {{ label: 'Bleu ciel', dot: '#E4EEF6' }}, {{ label: 'Cacao', dot: '#C9A98A' }}];
    const shown = PRODS.filter((p) => (s.age < 0 || p.age === s.age) && (!s.color || p.color === s.color)).map((p) => ({{ ...p, ageLabel: 'Dès la naissance' }}));
    return {{
      {CART_VALS}
      ageChips: [{{ label: 'Tous', on: s.age < 0, pick: () => this.setState({{ age: -1 }}) }}].concat(AGES.map((label, i) => ({{ label, on: s.age === i, pick: () => this.setState({{ age: i }}) }}))),
      colorChips: [{{ label: 'Tous', dot: '#ffffff', on: !s.color, pick: () => this.setState({{ color: '' }}) }}].concat(COLORS.map((c) => ({{ ...c, on: s.color === c.label, pick: () => this.setState({{ color: c.label }}) }}))),
      shown, empty: shown.length === 0,
      countLabel: shown.length + (shown.length > 1 ? ' doudous' : ' doudou'),
      reset: () => this.setState({{ age: -1, color: '' }})
    }};
  }}"""

# ---------------------------------------------------------------- Coffret
COFF = f"""<section style="position: relative; overflow: hidden; background: #CFE3F2">
<svg class="cloud" style="position: absolute; top: 30px; left: 3%; opacity: .9" width="170" height="66" viewBox="0 0 180 70" aria-hidden="true"><path d="M30 66h118a22 22 0 0 0 2-43.9A34 34 0 0 0 86 10a26 26 0 0 0-46 14A21 21 0 0 0 30 66z" fill="#ffffff"></path></svg>
<div class="wrap hero" style="position: relative; padding-top: 64px; padding-bottom: 72px">
<div style="display: flex; flex-direction: column; gap: 20px">
<span style="align-self: flex-start; background: #ffffff; color: #3D6A8E; font-weight: 800; font-size: 14px; padding: 8px 16px; border-radius: 999px">Cadeau de naissance</span>
<h1 class="serif h1" style="font-weight: 600">Le coffret naissance, prêt à offrir</h1>
<p style="margin: 0; font-size: 20px; max-width: 520px">Un doudou, un plaid bébé tout doux et une carte avec votre message, dans une boîte qui se garde.</p>
<div style="display: flex; gap: 14px; flex-wrap: wrap; align-items: center"><a class="btn" href="#composer" style="background: #3D6A8E; color: #ffffff">Composer le coffret</a><strong style="font-size: 18px">[PRIX] € · Livraison offerte</strong></div>
</div>
<div class="breathe card" style="aspect-ratio: 1 / 1; border: 10px solid #ffffff; box-shadow: 0 34px 80px rgba(61,106,142,.22)"><img class="photo" src="{IMG['coffret']}" alt="Coffret ouvert avec un doudou ourson, un plaid bébé bleu ciel plié et une carte"></div>
</div>
</section>
<section class="wrap" style="padding-top: 80px; padding-bottom: 24px">
<div class="reveal" style="text-align: center; margin-bottom: 32px"><p class="kick" style="color: #3D6A8E">Dans la boîte</p><h2 class="serif h2" style="font-weight: 600">Trois choses, choisies par vous</h2></div>
<div class="g3">
<sc-for list="{{{{inside}}}}" as="i" hint-placeholder-count="3">
<div class="card lift reveal" style="background: #ffffff; border: 1px solid #E3DDD2; display: flex; flex-direction: column">
<div style="aspect-ratio: 4 / 3; overflow: hidden"><img class="photo" src="{{{{i.img}}}}" alt="{{{{i.alt}}}}" loading="lazy"></div>
<div style="padding: 22px 24px; display: flex; flex-direction: column; gap: 6px"><strong class="serif" style="font-size: 24px; font-weight: 600">{{{{i.title}}}}</strong><span>{{{{i.sub}}}}</span></div>
</div>
</sc-for>
</div>
</section>
<section id="composer" class="wrap" style="padding-top: 72px; padding-bottom: 24px">
<div class="card reveal" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 44px; box-sizing: border-box; display: flex; flex-direction: column; gap: 24px">
<h2 class="serif h2" style="font-weight: 600">Composez votre coffret</h2>
<div class="split" style="align-items: start; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; gap: 8px; flex-wrap: wrap" role="tablist" aria-label="Étapes du coffret">
<sc-for list="{{{{steps}}}}" as="s" hint-placeholder-count="3"><button role="tab" aria-selected="{{{{s.on}}}}" class="chip" aria-pressed="{{{{s.on}}}}" onClick="{{{{s.pick}}}}">{{{{s.label}}}}</button></sc-for>
</div>
<sc-if value="{{{{stepDoudou}}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px"><sc-for list="{{{{giftDoudous}}}}" as="g" hint-placeholder-count="3"><button onClick="{{{{g.pick}}}}" aria-pressed="{{{{g.on}}}}" style="background: #FBF8F2; border: 3px solid {{{{g.ring}}}}; border-radius: 20px; padding: 14px; cursor: pointer; font-family: inherit; display: flex; flex-direction: column; align-items: center; gap: 6px"><span style="width: 56px; height: 56px; border-radius: 50%; background: {{{{g.fill}}}}"></span><strong style="font-size: 14px">{{{{g.name}}}}</strong></button></sc-for></div></sc-if>
<sc-if value="{{{{stepPlaid}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px"><sc-for list="{{{{giftPlaids}}}}" as="g" hint-placeholder-count="2"><button onClick="{{{{g.pick}}}}" aria-pressed="{{{{g.on}}}}" style="background: #FBF8F2; border: 3px solid {{{{g.ring}}}}; border-radius: 20px; padding: 14px; cursor: pointer; font-family: inherit; display: flex; flex-direction: column; align-items: center; gap: 6px"><span style="width: 80px; height: 52px; border-radius: 12px; background: {{{{g.fill}}}}"></span><strong style="font-size: 14px">{{{{g.name}}}}</strong></button></sc-for></div></sc-if>
<sc-if value="{{{{stepCarte}}}}" hint-placeholder-val="{{{{ false }}}}"><div class="field"><label for="msgc">Votre message (120 caractères)</label><textarea id="msgc" maxlength="120" rows="3" placeholder="Bienvenue au monde, petit nuage."></textarea></div></sc-if>
<div style="display: flex; gap: 14px; align-items: center; flex-wrap: wrap"><a class="btn" href="PanierV2.dc.html" style="background: #3D6A8E; color: #ffffff">Ajouter le coffret au panier</a><span style="font-weight: 800">Total : [PRIX] €</span></div>
</div>
<div style="background: #EAF3FA; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 8px; font-size: 16px">
<strong class="serif" style="font-size: 22px; font-weight: 600">Votre coffret</strong>
<span>Doudou : {{{{giftDoudou.name}}}}</span><span>Plaid bébé : {{{{giftPlaid.name}}}}</span><span>Carte avec votre message</span>
<span style="font-weight: 800; color: #3D6A8E">Livraison offerte</span>
</div>
</div>
</div>
</section>
<section class="wrap" style="padding-top: 72px; padding-bottom: 24px">
<div class="reveal" style="margin-bottom: 28px"><p class="kick" style="color: #3D6A8E">Comment ça se passe</p><h2 class="serif h2" style="font-weight: 600">De votre clic à leurs bras</h2></div>
<div class="g3">
<sc-for list="{{{{howto}}}}" as="h" hint-placeholder-count="3">
<div class="card reveal" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 28px; display: flex; flex-direction: column; gap: 10px"><span class="serif" style="font-size: 40px; font-weight: 600; color: #3D6A8E">{{{{h.n}}}}</span><strong class="serif" style="font-size: 22px; font-weight: 600">{{{{h.title}}}}</strong><span>{{{{h.sub}}}}</span></div>
</sc-for>
</div>
</section>
<section class="wrap" style="padding-top: 72px; padding-bottom: 96px">
<div class="split" style="align-items: start">
<div class="reveal" style="display: flex; flex-direction: column; gap: 12px"><p class="kick" style="color: #3D6A8E; margin: 0">Questions de cadeau</p><h2 class="serif h2" style="font-weight: 600">Offrir sans souci</h2></div>
<div style="display: flex; flex-direction: column; gap: 12px">
<sc-for list="{{{{faq}}}}" as="f" hint-placeholder-count="4">
<div style="background: #ffffff; border: 1px solid #E3DDD2; border-radius: 20px; padding: 4px 24px">
<button onClick="{{{{f.toggle}}}}" aria-expanded="{{{{f.open}}}}" style="width: 100%; min-height: 60px; display: flex; justify-content: space-between; align-items: center; gap: 12px; background: transparent; border: 0; font-family: inherit; font-size: 17px; font-weight: 800; color: #273444; cursor: pointer; padding: 0; text-align: left">{{{{f.q}}}}<span style="flex: none; font-size: 22px; color: #3D6A8E">{{{{f.sign}}}}</span></button>
<div class="acc-body" style="grid-template-rows: {{{{f.rows}}}}"><div style="overflow: hidden"><p style="margin: 0 0 18px; font-size: 15px; opacity: .85">{{{{f.a}}}}</p></div></div>
</div>
</sc-for>
</div>
</div>
</section>"""

FAQ_JS = """faq: FAQ.map((f, i) => ({ ...f, open: s.faq === i, sign: s.faq === i ? '\\u2212' : '+', rows: s.faq === i ? '1fr' : '0fr', toggle: () => this.setState({ faq: s.faq === i ? -1 : i }) }))"""

COFF_JS = f"""  constructor(props) {{ super(props); this.state = {{ step: 0, gd: 0, gp: 0, faq: 0 }}; }}
  renderVals() {{
    const s = this.state;
    const gds = [{{ name: 'Nuage, l\\u2019ourson', fill: '#EADBC6' }}, {{ name: 'Plume, le lapin', fill: '#F1E9DE' }}, {{ name: 'Céleste, le nuage', fill: '#E4EEF6' }}];
    const gps = [{{ name: 'Bleu ciel', fill: '#CFE3F2' }}, {{ name: 'Crème', fill: '#F4EEE4' }}];
    const stepNames = ['1. Le doudou', '2. Le plaid bébé', '3. Votre carte'];
    const FAQ = [
      {{ q: 'Puis-je le faire livrer directement chez les parents ?', a: 'Oui. Indiquez leur adresse comme adresse de livraison au moment de commander.' }},
      {{ q: 'Le prix apparaît-il dans le colis ?', a: '[À confirmer avec le fournisseur : colis neutre, sans prix ni facture.]' }},
      {{ q: 'Sous quel délai arrive-t-il ?', a: '[Délai constaté sur commande test, décomposé : préparation + acheminement]' }},
      {{ q: 'Et si le doudou ne convient pas ?', a: 'Vous avez 14 jours pour changer d\\u2019avis après la réception.' }}
    ];
    return {{
      {CART_VALS}
      inside: [
        {{ title: 'Un doudou', sub: 'Avec sa preuve de sécurité écrite sur sa fiche.', img: '{IMG['a1']}', alt: 'Un doudou ourson sur un petit oreiller' }},
        {{ title: 'Un plaid bébé', sub: 'Tout doux, assorti au doudou.', img: '{IMG['a0']}', alt: 'Une couverture tricotée blanche et un lange bleu ciel' }},
        {{ title: 'Votre carte', sub: 'Votre message, écrit pour eux.', img: '{IMG['coffret']}', alt: 'Une carte posée dans le coffret ouvert' }}
      ],
      steps: stepNames.map((label, i) => ({{ label, on: s.step === i, pick: () => this.setState({{ step: i }}) }})),
      stepDoudou: s.step === 0, stepPlaid: s.step === 1, stepCarte: s.step === 2,
      giftDoudous: gds.map((g, i) => ({{ ...g, on: s.gd === i, ring: s.gd === i ? '#3D6A8E' : 'transparent', pick: () => this.setState({{ gd: i, step: 1 }}) }})),
      giftPlaids: gps.map((g, i) => ({{ ...g, on: s.gp === i, ring: s.gp === i ? '#3D6A8E' : 'transparent', pick: () => this.setState({{ gp: i, step: 2 }}) }})),
      giftDoudou: gds[s.gd], giftPlaid: gps[s.gp],
      howto: [
        {{ n: '1', title: 'Vous composez', sub: 'Le doudou, le plaid, votre message.' }},
        {{ n: '2', title: 'Nous préparons', sub: 'Le coffret est assemblé avec votre carte.' }},
        {{ n: '3', title: 'Livré, offert', sub: 'Chez vous ou directement chez les parents.' }}
      ],
      {FAQ_JS}
    }};
  }}"""

# ---------------------------------------------------------------- Securite
SECU = titre_page("Notre engagement", "Chaque doudou porte sa preuve",
                  "Avant d'être en ligne, chaque doudou doit avoir ses papiers. Vous les retrouvez sur sa fiche.") + f"""
<section class="wrap" style="padding-top: 72px; padding-bottom: 24px">
<div class="split">
<div class="reveal" style="display: flex; flex-direction: column; gap: 14px">
<p class="kick" style="color: #3D6A8E; margin: 0">Notre règle</p>
<h2 class="serif h2" style="font-weight: 600">Pas de certificat, pas de mise en ligne</h2>
<p style="margin: 0; font-size: 18px">Un doudou entre chez Calinuage seulement si son fabricant nous a transmis un rapport de test lisible : nom du laboratoire, numéro et date. Une promesse ne suffit pas.</p>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; font-weight: 700">
<sc-for list="{{{{rules}}}}" as="r" hint-placeholder-count="3"><li style="display: flex; gap: 10px; align-items: center">{CHECK}{{{{r}}}}</li></sc-for>
</ul>
</div>
<div class="card reveal" style="aspect-ratio: 1 / 1"><img class="photo" src="{IMG['chambre']}" alt="Un doudou ourson crème posé dans un berceau blanc" loading="lazy"></div>
</div>
</section>
<section style="background: #ffffff; margin-top: 64px">
<div class="wrap" style="padding-top: 72px; padding-bottom: 72px">
<div class="reveal" style="margin-bottom: 32px"><p class="kick" style="color: #3D6A8E">Ce que veulent dire les normes</p><h2 class="serif h2" style="font-weight: 600">CE et EN 71, en clair</h2></div>
<div class="g4">
<sc-for list="{{{{norms}}}}" as="n" hint-placeholder-count="4">
<div class="card lift reveal" style="background: #FBF8F2; padding: 28px; display: flex; flex-direction: column; gap: 10px"><span style="align-self: flex-start; background: #EAF3FA; color: #3D6A8E; font-weight: 800; font-size: 13px; padding: 6px 12px; border-radius: 999px">{{{{n.code}}}}</span><strong class="serif" style="font-size: 22px; font-weight: 600">{{{{n.title}}}}</strong><span style="font-size: 15px">{{{{n.sub}}}}</span></div>
</sc-for>
</div>
</div>
</section>
<section class="wrap" style="padding-top: 72px; padding-bottom: 24px">
<div class="card split reveal" style="background: #EAF3FA; padding: 44px; box-sizing: border-box; align-items: center">
<div style="display: flex; flex-direction: column; gap: 14px">
<p class="kick" style="color: #3D6A8E; margin: 0">Le sommeil des tout-petits</p>
<h2 class="serif h2" style="font-weight: 600">Dès la naissance, et l'avis de votre pédiatre</h2>
<p style="margin: 0; font-size: 18px">Une peluche se fait pour tous les âges : nous refusons tout doudou marqué « 3 ans et plus » ou « dès 10 mois ». Pour le coucher des tout-petits, suivez les recommandations officielles et les conseils de votre pédiatre.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 12px; font-weight: 700">
<sc-for list="{{{{tips}}}}" as="t" hint-placeholder-count="3"><div style="background: #ffffff; border-radius: 18px; padding: 16px 20px; display: flex; gap: 12px; align-items: center">{CHECK}{{{{t}}}}</div></sc-for>
</div>
</div>
</section>
<section class="wrap" style="padding-top: 72px; padding-bottom: 96px">
<div class="card reveal" style="background: #273444; color: #ffffff; padding: 48px; box-sizing: border-box; display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap">
<div style="display: flex; flex-direction: column; gap: 8px; max-width: 640px"><strong class="serif" style="font-size: 32px; font-weight: 600">Vous voulez voir un certificat ?</strong><span style="font-size: 18px; opacity: .85">Donnez-nous le nom du doudou : nous vous envoyons le document du fabricant.</span></div>
<a class="btn" href="AideV2.dc.html" style="background: #ffffff; color: #273444">Demander un certificat</a>
</div>
</section>"""

SECU_JS = f"""  renderVals() {{
    return {{
      {CART_VALS}
      rules: ['Un rapport de test par modèle, pas un certificat général', 'Testé pour tous les âges, dès la naissance', 'La matière et l\\u2019entretien donnés par le fabricant, mot pour mot'],
      norms: [
        {{ code: 'CE', title: 'Le marquage CE', sub: 'Le fabricant déclare que le jouet respecte la réglementation européenne sur la sécurité des jouets.' }},
        {{ code: 'EN 71-1', title: 'Solidité', sub: 'Coutures, yeux et petites pièces : le jouet est testé pour ne pas se défaire en petits morceaux.' }},
        {{ code: 'EN 71-2', title: 'Inflammabilité', sub: 'Le tissu et le rembourrage sont testés face à une flamme.' }},
        {{ code: 'EN 71-3', title: 'Matières', sub: 'Le laboratoire mesure ce qui pourrait migrer des matières, par exemple certains métaux.' }}
      ],
      tips: ['Gardez son étiquette cousue : elle porte la référence du fabricant', 'Lavez-le selon la consigne du fabricant', 'Contrôlez les coutures de temps en temps']
    }};
  }}"""

# ---------------------------------------------------------------- Aide
AIDE = titre_page("Aide", "On vous répond",
                  "Livraison, retours, paiement : tout est ici. Une autre question ? Écrivez-nous, une vraie personne vous répond.") + f"""
<section class="wrap" style="padding-top: 48px; padding-bottom: 24px">
<div class="g4">
<sc-for list="{{{{cards}}}}" as="c" hint-placeholder-count="4">
<button onClick="{{{{c.pick}}}}" aria-pressed="{{{{c.on}}}}" class="card lift" style="text-align: left; cursor: pointer; font-family: inherit; color: #273444; background: {{{{c.bg}}}}; border: 2px solid {{{{c.ring}}}}; padding: 24px; display: flex; flex-direction: column; gap: 10px">
<span style="width: 48px; height: 48px; border-radius: 16px; background: #EAF3FA; color: #3D6A8E; display: flex; align-items: center; justify-content: center"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{{{{c.icon}}}}"></path></svg></span>
<strong class="serif" style="font-size: 21px; font-weight: 600">{{{{c.title}}}}</strong><span style="font-size: 14px">{{{{c.sub}}}}</span>
</button>
</sc-for>
</div>
</section>
<section class="wrap" style="padding-top: 32px; padding-bottom: 24px">
<div class="side">
<nav aria-label="Rubriques d'aide" style="position: sticky; top: 100px; display: flex; flex-direction: column; gap: 6px; font-weight: 800">
<sc-for list="{{{{cards}}}}" as="c" hint-placeholder-count="4"><button onClick="{{{{c.pick}}}}" style="text-align: left; background: {{{{c.navBg}}}}; border: 0; border-radius: 14px; padding: 12px 16px; font-family: inherit; font-size: 16px; font-weight: 800; color: #273444; cursor: pointer">{{{{c.title}}}}</button></sc-for>
</nav>
<div style="display: flex; flex-direction: column; gap: 12px">
<h2 class="serif h2" style="font-weight: 600">{{{{section.title}}}}</h2>
<sc-for list="{{{{qa}}}}" as="f" hint-placeholder-count="4">
<div style="background: #ffffff; border: 1px solid #E3DDD2; border-radius: 20px; padding: 4px 24px">
<button onClick="{{{{f.toggle}}}}" aria-expanded="{{{{f.open}}}}" style="width: 100%; min-height: 60px; display: flex; justify-content: space-between; align-items: center; gap: 12px; background: transparent; border: 0; font-family: inherit; font-size: 17px; font-weight: 800; color: #273444; cursor: pointer; padding: 0; text-align: left">{{{{f.q}}}}<span style="flex: none; font-size: 22px; color: #3D6A8E">{{{{f.sign}}}}</span></button>
<div class="acc-body" style="grid-template-rows: {{{{f.rows}}}}"><div style="overflow: hidden"><p style="margin: 0 0 18px; font-size: 15px; opacity: .85">{{{{f.a}}}}</p></div></div>
</div>
</sc-for>
</div>
</div>
</section>
<section class="wrap" style="padding-top: 72px; padding-bottom: 96px">
<div class="card split" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 44px; box-sizing: border-box; align-items: start">
<div style="display: flex; flex-direction: column; gap: 12px"><p class="kick" style="color: #3D6A8E; margin: 0">Contact</p><h2 class="serif h2" style="font-weight: 600">Écrivez-nous</h2><p style="margin: 0; font-size: 18px">Une vraie personne vous répond par e-mail sous [délai de réponse].</p><span style="font-weight: 800">[adresse e-mail de contact]</span></div>
<sc-if value="{{{{sent}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="background: #EAF3FA; border-radius: 20px; padding: 28px; display: flex; flex-direction: column; gap: 8px"><strong class="serif" style="font-size: 24px; font-weight: 600">Message envoyé</strong><span>Merci, nous vous répondons par e-mail.</span></div></sc-if>
<sc-if value="{{{{notSent}}}}" hint-placeholder-val="{{{{ true }}}}">
<div style="display: flex; flex-direction: column; gap: 14px">
<div class="field"><label for="n">Votre prénom</label><input id="n" autocomplete="given-name"></div>
<div class="field"><label for="e">Votre e-mail</label><input id="e" type="email" autocomplete="email"></div>
<div class="field"><label for="o">Numéro de commande (si vous en avez un)</label><input id="o" placeholder="#1001"></div>
<div class="field"><label for="m">Votre message</label><textarea id="m" rows="4"></textarea></div>
<button class="btn" onClick="{{{{send}}}}" style="align-self: flex-start; background: #3D6A8E; color: #ffffff">Envoyer</button>
</div>
</sc-if>
</div>
</section>"""

AIDE_JS = f"""  constructor(props) {{ super(props); this.state = {{ sec: 0, faq: 0, sent: false }}; }}
  renderVals() {{
    const s = this.state;
    const SECTIONS = [
      {{ title: 'Livraison', sub: 'Offerte, sur toutes les commandes', icon: 'M3 7h11v9H3zM14 10h4l3 3v3h-7', qa: [
        {{ q: 'La livraison est-elle payante ?', a: 'Non, la livraison est offerte sur toutes les commandes.' }},
        {{ q: 'Sous quel délai est-il livré ?', a: '[Délai constaté sur commande test, décomposé : préparation + acheminement]' }},
        {{ q: 'D\\u2019où part mon colis ?', a: '[Pays d\\u2019expédition réel, dit tel quel.]' }},
        {{ q: 'Comment suivre ma commande ?', a: 'Vous recevez un lien de suivi par e-mail dès l\\u2019expédition.' }}
      ] }},
      {{ title: 'Retours', sub: '14 jours pour changer d\\u2019avis', icon: 'M4 12a8 8 0 1 0 2.3-5.6M4 4v4h4', qa: [
        {{ q: 'Puis-je le retourner ?', a: 'Oui, vous avez 14 jours pour changer d\\u2019avis.' }},
        {{ q: 'Comment faire un retour ?', a: 'Écrivez-nous avec votre numéro de commande : nous vous envoyons la marche à suivre.' }},
        {{ q: 'Quand suis-je remboursé ?', a: '[Délai de remboursement après réception du retour.]' }}
      ] }},
      {{ title: 'Paiement', sub: 'Sécurisé, en une fois', icon: 'M6 10V8a6 6 0 0 1 12 0v2M5 10h14v10H5z', qa: [
        {{ q: 'Quels moyens de paiement acceptez-vous ?', a: '[Moyens de paiement activés sur la boutique.]' }},
        {{ q: 'Le paiement est-il sécurisé ?', a: 'Oui, le paiement passe par la plateforme sécurisée de la boutique : nous ne voyons jamais votre numéro de carte.' }}
      ] }},
      {{ title: 'Nos doudous', sub: 'Sécurité, lavage, double', icon: 'M12 3l7 3v6c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6l7-3z', qa: [
        {{ q: 'À partir de quel âge peut-il dormir avec son doudou ?', a: 'Nos doudous sont testés pour tous les âges, dès la naissance. Pour le sommeil des tout-petits, suivez les recommandations officielles et les conseils de votre pédiatre.' }},
        {{ q: 'Et s\\u2019il se perd ?', a: 'Choisissez-le « En double » : le même doudou, à l\\u2019identique, un pour la maison et un pour la crèche. Le second vous coûte [AVANTAGE] € de moins.' }},
        {{ q: 'Le doudou est-il lavable ?', a: 'L\\u2019entretien exact est précisé sur chaque fiche, d\\u2019après le fabricant.' }},
        {{ q: 'Puis-je voir le certificat ?', a: 'Oui, demandez-le avec le nom du doudou : nous vous envoyons le document du fabricant.' }}
      ] }}
    ];
    const sec = SECTIONS[s.sec];
    return {{
      {CART_VALS}
      cards: SECTIONS.map((c, i) => ({{ title: c.title, sub: c.sub, icon: c.icon, on: s.sec === i, bg: s.sec === i ? '#EAF3FA' : '#ffffff', ring: s.sec === i ? '#3D6A8E' : '#E3DDD2', navBg: s.sec === i ? '#EAF3FA' : 'transparent', pick: () => this.setState({{ sec: i, faq: 0 }}) }})),
      section: {{ title: sec.title }},
      qa: sec.qa.map((f, i) => ({{ ...f, open: s.faq === i, sign: s.faq === i ? '\\u2212' : '+', rows: s.faq === i ? '1fr' : '0fr', toggle: () => this.setState({{ faq: s.faq === i ? -1 : i }}) }})),
      sent: s.sent, notSent: !s.sent, send: () => this.setState({{ sent: true }})
    }};
  }}"""

# ---------------------------------------------------------------- Guide
GUIDE = f"""<div class="wrap" style="padding-top: 20px; font-size: 14px; opacity: .75"><a href="AccueilV2.dc.html">Accueil</a> / <a href="BlogV2.dc.html">Conseils</a> / Bien choisir</div>
<article style="padding-bottom: 72px">
<header class="prose" style="padding: 32px 20px 0; display: flex; flex-direction: column; gap: 14px">
<span style="align-self: flex-start; background: #EAF3FA; color: #3D6A8E; font-weight: 800; font-size: 13px; padding: 6px 14px; border-radius: 999px">Bien choisir</span>
<h1 class="serif h1 h1s" style="font-weight: 600">Comment choisir le premier doudou de bébé</h1>
<span style="font-size: 15px; opacity: .75">[Date de publication] · [Temps de lecture] min de lecture</span>
</header>
<div class="wrap" style="padding-top: 32px"><div class="card" style="aspect-ratio: 16 / 7"><img class="photo" src="{IMG['a0']}" alt="Un doudou plat lapin posé sur une couverture tricotée blanche"></div></div>
<div class="prose" style="padding: 0 20px">
<nav aria-label="Sommaire" style="background: #ffffff; border: 1px solid #E3DDD2; border-radius: 20px; padding: 20px 24px; margin-top: 40px"><strong>Dans ce guide</strong><ol style="margin: 10px 0 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px; font-weight: 700"><sc-for list="{{{{toc}}}}" as="t" hint-placeholder-count="4"><li style="font-size: 16px">{{{{t}}}}</li></sc-for></ol></nav>
<h2>1. Un doudou fait pour tous les âges</h2>
<p>Une peluche se fait pour tous les âges : elle ne doit porter ni « ne convient pas aux moins de 3 ans », ni « dès 10 mois ». Si vous voyez l'une de ces mentions sur un doudou, passez votre chemin. Cherchez plutôt le marquage CE.</p>
<h2>2. Une taille qui tient dans sa main</h2>
<p>Un premier doudou se serre, se traîne et se mâchouille. Un modèle léger, que bébé attrape seul, sera plus vite adopté qu'une grande peluche.</p>
<div class="card" style="background: #EAF3FA; padding: 22px; display: flex; gap: 18px; align-items: center; margin: 28px 0">
<span style="flex: none; width: 96px; height: 96px; border-radius: 20px; background: #ffffff; display: flex; align-items: center; justify-content: center">{BUNNY.replace('{F}', '#F1E9DE').replace('width="62%"', 'width="74"')}</span>
<div style="flex: 1; display: flex; flex-direction: column; gap: 4px"><strong style="font-size: 18px">Plume, le lapin</strong><span style="font-size: 15px">Dès la naissance · Norme CE et EN 71</span><span style="font-weight: 800">[PRIX] €</span></div>
<a class="btn" href="FicheV2.dc.html" style="background: #3D6A8E; color: #ffffff; min-height: 48px; font-size: 15px">Voir le doudou</a>
</div>
<h2>3. Une matière douce, et un entretien simple</h2>
<p>Il passera par la bouche, par terre et par la lessive. Lisez la consigne de lavage du fabricant avant d'acheter : c'est elle qui dira s'il supporte la machine.</p>
<h2>4. Prévoyez son jumeau</h2>
<p>Le jour où il se perd, ou le jour de la lessive, son jumeau prend le relais. Un même doudou, à l'identique, un pour la maison et un pour la crèche.</p>
</div>
</article>
<section class="wrap" style="padding-top: 24px; padding-bottom: 96px">
<h2 class="serif h2" style="font-weight: 600; margin-bottom: 28px">À lire aussi</h2>
<div class="g3">
<sc-for list="{{{{more}}}}" as="g" hint-placeholder-count="3">
<a href="GuideV2.dc.html" class="card lift" style="background: #ffffff; border: 1px solid #E3DDD2; display: flex; flex-direction: column">
<div style="aspect-ratio: 16 / 10; overflow: hidden"><img class="photo" src="{{{{g.img}}}}" alt="{{{{g.alt}}}}" loading="lazy"></div>
<div style="padding: 22px 24px; display: flex; flex-direction: column; gap: 8px"><span style="font-size: 13px; font-weight: 800; color: #3D6A8E">{{{{g.tag}}}}</span><strong class="serif" style="font-size: 22px; font-weight: 600; line-height: 1.25">{{{{g.title}}}}</strong></div>
</a>
</sc-for>
</div>
</section>"""

GUIDE_JS = f"""  renderVals() {{
    return {{
      {CART_VALS}
      toc: ['Un doudou fait pour tous les âges', 'Une taille qui tient dans sa main', 'Une matière douce, et un entretien simple', 'Prévoyez son jumeau'],
      more: [
        {{ tag: 'Sommeil', title: 'Le doudou et l\\u2019endormissement, ce qui aide vraiment', img: '{IMG['a1']}', alt: 'Doudou ourson à l\\u2019heure de la sieste' }},
        {{ tag: 'Entretien', title: 'Laver un doudou sans l\\u2019abîmer', img: '{IMG['double']}', alt: 'Deux doudous identiques' }},
        {{ tag: 'Cadeau', title: 'Cadeau de naissance pour une filleule : nos idées tout douces', img: '{IMG['coffret']}', alt: 'Coffret naissance ouvert' }}
      ]
    }};
  }}"""

# ---------------------------------------------------------------- Panier
PAN = f"""<section class="wrap" style="padding-top: 48px; padding-bottom: 96px">
<h1 class="serif h1 h1s" style="font-weight: 600; margin-bottom: 28px">Votre panier</h1>
<sc-if value="{{{{isEmpty}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 56px; text-align: center; display: flex; flex-direction: column; gap: 16px; align-items: center">
<svg width="120" viewBox="0 0 180 120" aria-hidden="true"><path d="M30 104h118a24 24 0 0 0 2-47.9A38 38 0 0 0 82 40a30 30 0 0 0-52 16A24 24 0 0 0 30 104z" fill="#EAF3FA"></path><circle cx="74" cy="78" r="5" fill="#273444"></circle><circle cx="106" cy="78" r="5" fill="#273444"></circle></svg>
<strong class="serif" style="font-size: 28px; font-weight: 600">Votre panier est vide</strong>
<a class="btn" href="CollectionV2.dc.html" style="background: #3D6A8E; color: #ffffff">Découvrir les doudous</a>
</div>
</sc-if>
<sc-if value="{{{{hasLines}}}}" hint-placeholder-val="{{{{ true }}}}">
<div class="cartg">
<div style="display: flex; flex-direction: column; gap: 14px">
<div style="background: #EAF3FA; border-radius: 16px; padding: 14px 18px; font-weight: 800; color: #3D6A8E">Livraison offerte sur toute la commande</div>
<sc-for list="{{{{lines}}}}" as="l" hint-placeholder-count="2">
<div class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 18px; display: flex; gap: 18px; align-items: center">
<span style="flex: none; width: 96px; height: 96px; border-radius: 20px; background: {{{{l.bg}}}}; display: flex; align-items: center; justify-content: center">{BEAR.replace('{F}', '{{l.fill}}').replace('width="62%"', 'width="70"')}</span>
<div style="flex: 1; display: flex; flex-direction: column; gap: 4px"><strong style="font-size: 17px">{{{{l.name}}}}</strong><span style="font-size: 14px; opacity: .75">{{{{l.detail}}}}</span>
<div style="display: flex; gap: 14px; align-items: center; margin-top: 6px">
<div style="display: flex; align-items: center; border: 2px solid #E3DDD2; border-radius: 999px"><button aria-label="Retirer un" onClick="{{{{l.minus}}}}" style="width: 40px; height: 40px; border: 0; background: transparent; font-size: 20px; cursor: pointer; color: #273444">−</button><span style="min-width: 22px; text-align: center; font-weight: 800">{{{{l.qty}}}}</span><button aria-label="Ajouter un" onClick="{{{{l.plus}}}}" style="width: 40px; height: 40px; border: 0; background: transparent; font-size: 20px; cursor: pointer; color: #273444">+</button></div>
<button onClick="{{{{l.remove}}}}" style="background: transparent; border: 0; font-family: inherit; font-size: 14px; font-weight: 800; color: #3D6A8E; cursor: pointer; text-decoration: underline">Retirer</button>
</div></div>
<strong style="font-size: 17px">[PRIX] €</strong>
</div>
</sc-for>
<div style="border: 2px dashed #CFE3F2; border-radius: 20px; padding: 18px; display: flex; gap: 14px; align-items: center">
<span style="width: 64px; height: 64px; border-radius: 14px; background: #CFE3F2"></span>
<div style="flex: 1; display: flex; flex-direction: column"><strong>Plaid bébé assorti</strong><span style="font-size: 14px">Pour aller avec · [PRIX] €</span></div>
<button style="min-height: 44px; padding: 0 18px; border-radius: 999px; border: 2px solid #273444; background: #ffffff; font-family: inherit; font-weight: 800; cursor: pointer">Ajouter</button>
</div>
</div>
<aside class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 28px; display: flex; flex-direction: column; gap: 14px; position: sticky; top: 100px">
<strong class="serif" style="font-size: 24px; font-weight: 600">Récapitulatif</strong>
<div style="display: flex; justify-content: space-between"><span>Sous-total</span><span>[PRIX] €</span></div>
<div style="display: flex; justify-content: space-between"><span>Livraison</span><strong style="color: #3D6A8E">Offerte</strong></div>
<div style="display: flex; justify-content: space-between; font-weight: 800; font-size: 19px; border-top: 1px solid #E3DDD2; padding-top: 14px"><span>Total TTC</span><span>[PRIX] €</span></div>
<label style="display: flex; gap: 10px; align-items: center; font-size: 15px; font-weight: 700"><input type="checkbox" style="width: 22px; height: 22px; accent-color: #3D6A8E">C'est un cadeau : ajouter une carte avec mon message</label>
<button class="btn" style="background: #3D6A8E; color: #ffffff; width: 100%">Commander</button>
<span style="font-size: 13px; text-align: center; opacity: .75">Paiement sécurisé · Retours sous 14 jours · Livraison : [délai constaté]</span>
</aside>
</div>
</sc-if>
</section>"""

PAN_JS = f"""  constructor(props) {{ super(props); this.state = {{ q: [1, 1] }}; }}
  renderVals() {{
    const s = this.state;
    const BASE = [
      {{ name: 'Nuage, l\\u2019ourson · En double', detail: 'Coloris Crème · deux doudous identiques', bg: '#EAF3FA', fill: '#EADBC6' }},
      {{ name: 'Coffret naissance', detail: 'Plume, le lapin · plaid bleu ciel · carte', bg: '#CFE3F2', fill: '#F1E9DE' }}
    ];
    const set = (i, v) => {{ const q = s.q.slice(); q[i] = v; this.setState({{ q }}); }};
    const lines = BASE.map((l, i) => ({{ ...l, qty: s.q[i], minus: () => set(i, Math.max(1, s.q[i] - 1)), plus: () => set(i, s.q[i] + 1), remove: () => set(i, 0) }})).filter((l) => l.qty > 0);
    const n = lines.reduce((a, l) => a + l.qty, 0);
    return {{
      cartCount: n, hasCart: n > 0, bumpClass: '', openCart: () => {{}},
      lines, hasLines: lines.length > 0, isEmpty: lines.length === 0
    }};
  }}"""

# ---------------------------------------------------------------- Legal
LEGAL = titre_page("Informations", "{{doc.title}}", "Dernière mise à jour : [date].", fond="#ffffff") + f"""
<section class="wrap" style="padding-top: 40px; padding-bottom: 96px">
<div class="side">
<nav aria-label="Documents" style="position: sticky; top: 100px; display: flex; flex-direction: column; gap: 6px">
<sc-for list="{{{{docs}}}}" as="d" hint-placeholder-count="4"><button onClick="{{{{d.pick}}}}" aria-pressed="{{{{d.on}}}}" style="text-align: left; background: {{{{d.bg}}}}; border: 0; border-radius: 14px; padding: 12px 16px; font-family: inherit; font-size: 16px; font-weight: 800; color: #273444; cursor: pointer">{{{{d.title}}}}</button></sc-for>
</nav>
<div class="prose" style="margin: 0">
<sc-for list="{{{{doc.parts}}}}" as="p" hint-placeholder-count="4"><h2 style="margin-top: 0">{{{{p.h}}}}</h2><p style="margin-bottom: 36px">{{{{p.t}}}}</p></sc-for>
</div>
</div>
</section>"""

LEGAL_JS = f"""  constructor(props) {{ super(props); this.state = {{ d: 0 }}; }}
  renderVals() {{
    const s = this.state;
    const DOCS = [
      {{ title: 'Mentions légales', parts: [
        {{ h: 'Éditeur du site', t: '[Raison sociale, forme juridique, adresse, SIREN, e-mail : depuis 00_CERVEAU_MERE/01_Constantes_Operateur.]' }},
        {{ h: 'Hébergement', t: 'Shopify International Limited, Victoria Buildings, 1-2 Haddington Road, Dublin 4, Irlande.' }},
        {{ h: 'Responsable de la publication', t: '[Nom du responsable.]' }}
      ] }},
      {{ title: 'Conditions générales de vente', parts: [
        {{ h: 'Prix', t: 'Les prix sont indiqués en euros, toutes taxes comprises. [Mention TVA selon le régime de l\\u2019entité.]' }},
        {{ h: 'Livraison', t: 'La livraison est offerte. Délai : [préparation + acheminement constatés].' }},
        {{ h: 'Rétractation', t: 'Vous disposez de 14 jours à compter de la réception pour exercer votre droit de rétractation.' }},
        {{ h: 'Garanties', t: '[Garantie légale de conformité et garantie des vices cachés : texte légal.]' }}
      ] }},
      {{ title: 'Confidentialité', parts: [
        {{ h: 'Données collectées', t: '[Liste des données, finalités, base légale.]' }},
        {{ h: 'Cookies', t: '[Bandeau et finalités des cookies.]' }},
        {{ h: 'Vos droits', t: 'Accès, rectification, effacement : écrivez-nous à [adresse e-mail de contact].' }}
      ] }},
      {{ title: 'Droit de rétractation', parts: [
        {{ h: 'Délai', t: '14 jours à compter de la réception de la commande.' }},
        {{ h: 'Formulaire', t: '[Modèle de formulaire de rétractation.]' }}
      ] }}
    ];
    return {{
      {CART_VALS}
      docs: DOCS.map((d, i) => ({{ title: d.title, on: s.d === i, bg: s.d === i ? '#EAF3FA' : 'transparent', pick: () => this.setState({{ d: i }}) }})),
      doc: DOCS[s.d]
    }};
  }}"""

# ---------------------------------------------------------------- 404
P404 = f"""<section style="background: #EAF3FA; position: relative; overflow: hidden">
<svg class="cloud" style="position: absolute; top: 40px; left: 8%; opacity: .9" width="180" height="70" viewBox="0 0 180 70" aria-hidden="true"><path d="M30 66h118a22 22 0 0 0 2-43.9A34 34 0 0 0 86 10a26 26 0 0 0-46 14A21 21 0 0 0 30 66z" fill="#ffffff"></path></svg>
<svg class="star" style="position: absolute; top: 120px; right: 18%" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l2.4 7.3H22l-6.2 4.5 2.4 7.2-6.2-4.5-6.2 4.5 2.4-7.2L2 9.3h7.6z" fill="#F2C14E"></path></svg>
<div class="wrap" style="position: relative; padding-top: 96px; padding-bottom: 112px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 18px">
<div class="breathe" style="width: 220px">{CLOUD.replace('{F}', '#ffffff').replace('width="70%"', 'width="220"')}</div>
<h1 class="serif h1" style="font-weight: 600">Cette page s'est envolée</h1>
<p style="margin: 0; font-size: 19px; max-width: 520px">Elle n'existe plus, ou l'adresse a changé. Les doudous, eux, sont toujours là.</p>
<div style="display: flex; gap: 14px; flex-wrap: wrap; justify-content: center"><a class="btn" href="CollectionV2.dc.html" style="background: #3D6A8E; color: #ffffff">Voir les doudous</a><a class="btn" href="AccueilV2.dc.html" style="background: #ffffff; color: #273444; border: 2px solid #E3DDD2">Retour à l'accueil</a></div>
</div>
</section>"""

P404_JS = f"""  renderVals() {{ return {{ {CART_VALS} }}; }}"""

PAGES = [
    ("CollectionV2", "Calinuage v2, collection", COLL, COLL_JS, 2900, 6200),
    ("CoffretV2", "Calinuage v2, coffret naissance", COFF, COFF_JS, 4300, 8200),
    ("SecuriteV2", "Calinuage v2, sécurité", SECU, SECU_JS, 3500, 6800),
    ("AideV2", "Calinuage v2, aide", AIDE, AIDE_JS, 2900, 5600),
    ("GuideV2", "Calinuage v2, guide", GUIDE, GUIDE_JS, 3900, 6000),
    ("PanierV2", "Calinuage v2, panier", PAN, PAN_JS, 1700, 2900),
    ("LegalV2", "Calinuage v2, pages légales", LEGAL, LEGAL_JS, 1700, 2800),
    ("Page404V2", "Calinuage v2, page 404", P404, P404_JS, 1200, 1700),
]

if __name__ == "__main__":
    canvas = json.loads((P / "canvas.json").read_text())
    y = 11500 + 11500 + 160   # sous la rangee v2 accueil/fiche
    x = 0
    nouveaux = []
    for nom, titre, corps, js, h, hm in PAGES:
        page(nom, titre, corps, js, h)
        mobile(nom, titre, hm)
        lib = titre.split(", ", 1)[1].capitalize()
        canvas["boards"][f"{nom}.dc.html"] = {"x": x, "y": y, "w": 1440, "h": h, "title": f"v2 · {lib}", "expand": "fill", "is_interactive": True}
        canvas["boards"][f"{nom}Mobile.dc.html"] = {"x": x + 1480, "y": y, "w": 390, "h": hm, "title": f"v2 · {lib} mobile", "expand": "fill", "is_interactive": True}
        nouveaux += [f"{nom}.dc.html", f"{nom}Mobile.dc.html"]
        x += 1480 + 390 + 120
        if x > 6000:
            x = 0
            y += 8400
    v2 = [o for o in canvas["order"] if o.startswith(("AccueilV2", "FicheV2"))]
    reste = [o for o in canvas["order"] if o not in v2 and o not in nouveaux]
    canvas["order"] = v2 + nouveaux + reste
    (P / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=2))
    print("\n".join(nouveaux))
