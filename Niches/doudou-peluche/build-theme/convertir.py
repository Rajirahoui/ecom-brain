"""Maquette Calinuage (canvas Claude Design, figée le 2026-10-11) vers sections Liquid.

Deux temps :
1. rendre la maquette telle quelle (logique JS exécutée par node, boucles
   <sc-for>/<sc-if> déroulées, trous {{...}} remplis, palette « ciel ») ;
2. brancher Shopify là où la maquette portait des emplacements entre crochets
   (produits, prix, âge du certificat, matière, entretien, délai).

La copy de la maquette est validée par Raji : elle est reprise mot pour mot.
Usage : python3 convertir.py   (écrit sections/ et assets/calinuage.css)
"""
import html as htmlmod
import json
import re
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parent
MAQUETTE = RACINE / "maquette"
SECTIONS = RACINE / "sections"
ASSETS = RACINE / "assets"

# Repères de maquette qui ne sont pas de la copy.
EXCLUES = {"Visuel produit à venir"}

# Clés de palette exportées en variables CSS, dans l'ordre de priorité.
VARIABLES = ["bg", "soft", "sky", "deep", "ink", "line", "star", "bear", "bearIn", "blush",
             "c1", "c2", "c3", "c4", "cta", "shadow"]

LIENS = [  # (motif dans le texte du lien, url Liquid), premier qui matche
    (r"Calinuage, accueil|^Calinuage$", "{{ routes.root_url }}"),
    (r"[Cc]offret", "{{ routes.collections_url }}/coffrets-naissance"),
    (r"Tout voir", "{{ routes.all_products_collection_url }}"),
    (r"Doudous|Découvrir les doudous|mois|ans", "{{ routes.collections_url }}/doudous"),
    (r"Peluches", "{{ routes.collections_url }}/peluches"),
    (r"Sécurité", "{{ routes.root_url }}pages/securite-de-nos-doudous"),
    (r"Livraison", "{{ shop.shipping_policy.url }}"),
    (r"Retours", "{{ shop.refund_policy.url }}"),
    (r"Contact|Aide", "{{ routes.root_url }}pages/contact"),
    (r"Mentions légales", "{{ routes.root_url }}policies/legal-notice"),
    (r"CGV", "{{ shop.terms_of_service.url }}"),
    (r"Confidentialité", "{{ shop.privacy_policy.url }}"),
    (r"guide|Bien choisir|Sommeil|Entretien", "{{ routes.root_url }}blogs/conseils"),
]


# ---------------------------------------------------------------- lecture

def _entre(texte, ouvrant, fermant):
    i = texte.index(ouvrant)
    j = texte.index(fermant, i)
    return texte[i:j + len(fermant)]


def logique(html):
    m = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', html, re.S)
    return m.group(1)


def markup(html):
    corps = _entre(html, "<x-dc>", "</x-dc>")[len("<x-dc>"):-len("</x-dc>")]
    return re.sub(r"<helmet>.*?</helmet>", "", corps, flags=re.S)


def styles(html):
    return re.search(r"<helmet>.*?<style>(.*?)</style>", html, re.S).group(1)


def donnees_maquette(html, palette="ciel"):
    prog = ("class DCLogic{constructor(p){this.props=p||{};this.state={};}setState(){}}\n"
            + logique(html)
            + "\nconst c=new Component({palette:%s});" % json.dumps(palette)
            + "process.stdout.write(JSON.stringify(c.renderVals(),(k,v)=>typeof v==='function'?undefined:v));")
    out = subprocess.run(["node", "-e", prog], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def textes_donnees(data, exclure_listes=()):
    """Textes visibles portés par les listes JS de la maquette."""
    cles = ("title", "sub", "label", "q", "a", "tag", "name")
    out = []
    for nom, val in data.items():
        if nom in exclure_listes or not isinstance(val, list):
            continue
        for item in val:
            if isinstance(item, dict):
                out += [item[k] for k in cles if isinstance(item.get(k), str)]
    return out


def phrases_maquette(html):
    """Textes littéraux du balisage (hors trous, hors svg)."""
    m = re.sub(r"<svg\b.*?</svg>", "", markup(html), flags=re.S)
    vus, out = set(), []
    for morceau in re.split(r"<[^>]+>", m):
        p = htmlmod.unescape(morceau).strip()
        if not p or "{{" in p or not re.search(r"\w", p):
            continue
        if p not in vus:
            vus.add(p)
            out.append(p)
    return out


# ---------------------------------------------------------------- rendu

def _valeur(chemin, ctx):
    chemin = chemin.strip()
    if chemin in ("true", "false"):
        return chemin == "true"
    cur = ctx
    for part in chemin.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


def _fermeture(texte, debut, tag):
    """Index de la balise fermante qui équilibre <tag ...> ouverte à `debut`."""
    profondeur, i = 0, debut
    motif = re.compile(r"<(/?)%s\b" % tag)
    for m in motif.finditer(texte, debut):
        profondeur += -1 if m.group(1) else 1
        if profondeur == 0:
            return m.start()
    raise ValueError(f"<{tag}> non fermée")


def rendre(m, ctx):
    while True:
        prochain = re.search(r"<(sc-for|sc-if)\b([^>]*)>", m)
        if not prochain:
            break
        tag, attrs = prochain.group(1), prochain.group(2)
        fin = _fermeture(m, prochain.start(), tag)
        corps = m[prochain.end():fin]
        if tag == "sc-for":
            liste = _valeur(re.search(r'list="\{\{(.*?)\}\}"', attrs).group(1), ctx) or []
            nom = re.search(r'as="(\w+)"', attrs).group(1)
            rendu = "".join(rendre(corps, {**ctx, nom: it, "$index": i}) for i, it in enumerate(liste))
        else:
            cond = _valeur(re.search(r'value="\{\{(.*?)\}\}"', attrs).group(1), ctx)
            rendu = rendre(corps, ctx) if cond else ""
        m = m[:prochain.start()] + rendu + m[fin + len(f"</{tag}>"):]

    def trou(mt):
        v = _valeur(mt.group(1), ctx)
        if v is None:
            return ""
        return htmlmod.escape(str(v), quote=True) if not isinstance(v, bool) else str(v).lower()
    m = re.sub(r"\{\{\s*([^{}]+?)\s*\}\}", trou, m)
    m = re.sub(r'\s+onClick=""', "", m)
    return m


# ---------------------------------------------------------------- Shopify

def _vars_css(t):
    return ":root{" + "".join(f"--cl-{k}:{t[k]};" for k in VARIABLES if k in t) + "}"


def _vers_variables(texte, t):
    for k in VARIABLES:
        if k in t:
            texte = re.sub(re.escape(t[k]), f"var(--cl-{k})", texte, flags=re.I)
    return texte


def _liens(texte):
    def remplace(m):
        attrs, inner = m.group(1) + m.group(2), m.group(3)
        visible = re.sub(r"<[^>]+>", " ", inner) + " " + (re.search(r'aria-label="([^"]*)"', attrs) or [None, ""])[1]
        for motif, url in LIENS:
            if re.search(motif, visible.strip()):
                return f'<a{m.group(1)}href="{url}"{m.group(2)}>{inner}</a>'
        return f'<a{m.group(1)}href="{{{{ routes.root_url }}}}"{m.group(2)}>{inner}</a>'
    return re.sub(r'<a([^>]*?)href="#"([^>]*)>(.*?)</a>', remplace, texte, flags=re.S)


def _sans_badge(texte):
    for e in EXCLUES:
        texte = re.sub(r"<span[^>]*>\s*%s\s*</span>" % re.escape(e), "", texte)
    return texte


def _schema(nom):
    return '\n{% schema %}\n' + json.dumps({"name": nom, "settings": []}, ensure_ascii=False) + '\n{% endschema %}\n'


def _enveloppe(contenu, nom):
    return ('<div class="cn" style="background: var(--cl-bg); color: var(--cl-ink)">\n'
            + contenu.strip() + "\n</div>" + _schema(nom))


OURSON = ('<svg width="62%" viewBox="0 0 200 200" aria-hidden="true">'
          '<circle cx="58" cy="52" r="22" fill="var(--cl-bear)"></circle><circle cx="142" cy="52" r="22" fill="var(--cl-bear)"></circle>'
          '<circle cx="58" cy="52" r="11" fill="var(--cl-bearIn)"></circle><circle cx="142" cy="52" r="11" fill="var(--cl-bearIn)"></circle>'
          '<ellipse cx="100" cy="150" rx="56" ry="44" fill="var(--cl-bear)"></ellipse><circle cx="100" cy="88" r="52" fill="var(--cl-bear)"></circle>'
          '<ellipse cx="100" cy="104" rx="22" ry="17" fill="var(--cl-bearIn)"></ellipse>'
          '<circle cx="82" cy="82" r="5" fill="var(--cl-ink)"></circle><circle cx="118" cy="82" r="5" fill="var(--cl-ink)"></circle>'
          '<ellipse cx="100" cy="98" rx="7" ry="5" fill="var(--cl-ink)"></ellipse></svg>')

PRODUITS = """{%- assign coll = collections['doudous'] -%}
{%- for product in coll.products limit: 4 -%}
<a href="{{ product.url }}" style="display: flex; flex-direction: column; gap: 12px">
<div class="card" style="aspect-ratio: 4 / 5; background: var(--cl-c{{ forloop.index }}); display: flex; align-items: center; justify-content: center; position: relative">
{%- if product.featured_image -%}{{ product.featured_image | image_url: width: 600 | image_tag: loading: 'lazy', style: 'width: 100%; height: 100%; object-fit: cover', alt: product.title }}{%- else -%}""" + OURSON + """{%- endif -%}
{%- if product.metafields.cl.age_certificat != blank -%}<span style="position: absolute; top: 14px; left: 14px; background: #ffffff; font-size: 12px; font-weight: 800; padding: 6px 12px; border-radius: 999px; color: var(--cl-deep)">{{ product.metafields.cl.age_certificat }}</span>{%- endif -%}
</div>
<div style="display: flex; justify-content: space-between; gap: 8px; align-items: baseline"><strong style="font-size: 17px">{{ product.title }}</strong><span style="font-weight: 800">{{ product.price | money }}</span></div>
</a>
{%- endfor -%}"""

DELAI_FAQ = ("{%- if shop.metafields.cl.delai_constate != blank -%}{{ shop.metafields.cl.delai_constate }}"
             "{%- else -%}Le délai exact s'affiche dès qu'il est constaté sur une commande reçue.{%- endif -%}")

COFFRET_PRIX = ("{%- assign coffret = all_products['coffret-naissance'] -%}"
                "{%- if coffret.id -%}à partir de {{ coffret.price | money }}{%- endif -%}")

BURGER = """<details class="burger" style="position: relative">
<summary aria-label="Ouvrir le menu" style="width: 44px; height: 44px; list-style: none; display: flex; align-items: center; justify-content: center; cursor: pointer"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></summary>
<nav aria-label="Menu mobile" style="position: absolute; right: 0; top: 52px; background: #ffffff; border-radius: 20px; padding: 16px 22px; display: flex; flex-direction: column; gap: 12px; font-weight: 700; box-shadow: 0 20px 50px rgba(0,0,0,.12); z-index: 20; min-width: 220px">
<a href="{{ routes.collections_url }}/doudous">Doudous</a><a href="{{ routes.collections_url }}/peluches">Peluches</a><a href="{{ routes.collections_url }}/coffrets-naissance">Coffrets naissance</a><a href="{{ routes.root_url }}pages/securite-de-nos-doudous">Sécurité</a><a href="{{ routes.root_url }}pages/contact">Aide</a>
</nav>
</details>"""


def _entete(rendu):
    debut = rendu.index('<div style="background: var(--cl-deep)')
    fin = rendu.index("</header>") + len("</header>")
    h = rendu[debut:fin]
    h = re.sub(r'<button aria-label="Rechercher"(.*?)</button>',
               r'<a href="{{ routes.search_url }}" aria-label="Rechercher"\1</a>', h, flags=re.S)
    h = re.sub(r'<button aria-label="Panier"(.*?)</button>',
               r'<a href="{{ routes.cart_url }}" aria-label="Panier"\1</a>', h, flags=re.S)
    h = re.sub(r'<button class="burger".*?</button>', BURGER, h, flags=re.S)
    return "{{ 'calinuage.css' | asset_url | stylesheet_tag }}\n" + h


def _pied(rendu):
    return rendu[rendu.index("<footer"):rendu.index("</footer>") + len("</footer>")]


def accueil(html):
    data = donnees_maquette(html)
    m = markup(html)
    debut = m.index('<sc-for list="{{products}}"')
    fin = _fermeture(m, debut, "sc-for") + len("</sc-for>")
    m = m[:debut] + "@@PRODUITS@@" + m[fin:]
    rendu = rendre(m, data)
    rendu = rendu.replace("[Délai constaté sur commande test, décomposé : préparation + acheminement]", "@@DELAI@@")
    rendu = rendu.replace("à partir de [PRIX] €", "@@COFFRET@@")
    rendu = _sans_badge(_vers_variables(rendu, data["t"]))
    rendu = _liens(rendu)
    entete, pied = _entete(rendu), _pied(rendu)
    milieu = rendu[rendu.index("</header>") + len("</header>"):rendu.index("<footer")]
    milieu = milieu.replace("@@PRODUITS@@", PRODUITS).replace("@@DELAI@@", DELAI_FAQ).replace("@@COFFRET@@", COFFRET_PRIX)
    return {
        "cl-header.liquid": _enveloppe(entete, "Calinuage en-tête"),
        "cl-accueil.liquid": _enveloppe(milieu, "Calinuage accueil"),
        "cl-footer.liquid": _enveloppe(pied, "Calinuage pied de page"),
    }, data["t"]


ACCORDEONS = """{%- assign mf = product.metafields.cl -%}
<details open style="border-bottom: 1px solid var(--cl-line)"><summary style="min-height: 60px; display: flex; justify-content: space-between; align-items: center; font-size: 17px; font-weight: 800; cursor: pointer; list-style: none">Sa preuve de sécurité<span style="font-size: 22px; color: var(--cl-deep)">+</span></summary><p style="margin: 0 0 18px; font-size: 15px">Norme CE et EN 71, certificat du fabricant {{ mf.certificat_reference }}. Âge minimum : {{ mf.age_certificat }}.</p></details>
<details style="border-bottom: 1px solid var(--cl-line)"><summary style="min-height: 60px; display: flex; justify-content: space-between; align-items: center; font-size: 17px; font-weight: 800; cursor: pointer; list-style: none">Matière et dimensions<span style="font-size: 22px; color: var(--cl-deep)">+</span></summary><p style="margin: 0 0 18px; font-size: 15px">{{ mf.matiere }}{% if mf.dimensions != blank %}. {{ mf.dimensions }}{% endif %}</p></details>
<details style="border-bottom: 1px solid var(--cl-line)"><summary style="min-height: 60px; display: flex; justify-content: space-between; align-items: center; font-size: 17px; font-weight: 800; cursor: pointer; list-style: none">Entretien<span style="font-size: 22px; color: var(--cl-deep)">+</span></summary><p style="margin: 0 0 18px; font-size: 15px">{{ mf.entretien }}</p></details>
<details style="border-bottom: 1px solid var(--cl-line)"><summary style="min-height: 60px; display: flex; justify-content: space-between; align-items: center; font-size: 17px; font-weight: 800; cursor: pointer; list-style: none">Livraison et retours<span style="font-size: 22px; color: var(--cl-deep)">+</span></summary><p style="margin: 0 0 18px; font-size: 15px">""" + DELAI_FAQ + """ Retours sous 14 jours.</p></details>"""

FORMULAIRE = """{%- form 'product', product -%}
{%- assign v = product.selected_or_first_available_variant -%}
{%- unless product.has_only_default_variant -%}
<div style="display: flex; flex-direction: column; gap: 10px">
<strong style="font-size: 15px">Coloris : {{ v.title }}</strong>
<div style="display: flex; gap: 12px; flex-wrap: wrap">
{%- for variante in product.variants -%}
<label style="display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 16px; border-radius: 999px; border: 2px solid var(--cl-line); background: #ffffff; cursor: pointer; font-weight: 700"><input type="radio" name="id" value="{{ variante.id }}" {% if variante.id == v.id %}checked{% endif %} {% unless variante.available %}disabled{% endunless %}>{{ variante.title }}</label>
{%- endfor -%}
</div>
</div>
{%- else -%}<input type="hidden" name="id" value="{{ v.id }}">{%- endunless -%}
<div style="display: flex; gap: 12px; align-items: stretch; flex-wrap: wrap; margin-top: 20px" class="sticky-m">
<div style="display: flex; align-items: center; border: 2px solid var(--cl-line); border-radius: 999px; background: #ffffff; height: 56px">
<button type="button" aria-label="Retirer un" onclick="this.parentNode.querySelector('input').stepDown()" style="width: 48px; height: 52px; border: 0; background: transparent; font-size: 22px; cursor: pointer; color: var(--cl-ink)">−</button>
<label class="visually-hidden" for="cl-qte" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Quantité</label>
<input id="cl-qte" type="number" name="quantity" value="1" min="1" style="width: 40px; border: 0; text-align: center; font-weight: 800; font-size: 16px; background: transparent; font-family: inherit">
<button type="button" aria-label="Ajouter un" onclick="this.parentNode.querySelector('input').stepUp()" style="width: 48px; height: 52px; border: 0; background: transparent; font-size: 22px; cursor: pointer; color: var(--cl-ink)">+</button>
</div>
<button type="submit" name="add" class="btn" style="flex: 1 1 220px; background: var(--cl-cta); color: #ffffff" {% unless v.available %}disabled{% endunless %}>Ajouter au panier</button>
</div>
{%- endform -%}"""


def fiche(html, t):
    data = donnees_maquette(html)
    m = markup(html)
    # zone produit : du fil d'Ariane à la fin de la section « Avis des parents »
    debut = m.index('<div class="wrap" style="padding-top: 12px')
    fin = m.index("<footer")
    m = m[debut:fin]
    # galerie : image produit ou illustration
    g0 = m.index('<div class="card" style="position: relative; aspect-ratio: 1 / 1')
    g1 = _fermeture(m, g0, "div") + len("</div>")
    image = ("<div class=\"card\" style=\"position: relative; aspect-ratio: 1 / 1; background: var(--cl-soft); display: flex; align-items: center; justify-content: center; overflow: hidden\">"
             "{%- if product.featured_image -%}{{ product.featured_image | image_url: width: 1200 | image_tag: style: 'width: 100%; height: 100%; object-fit: cover', alt: product.featured_image.alt | default: product.title }}"
             "{%- else -%}" + OURSON + "{%- endif -%}</div>")
    m = m[:g0] + image + m[g1:]
    vignettes = ('<div class="thumbs">{%- for image in product.images offset: 1 limit: 4 -%}'
                 "{{ image | image_url: width: 300 | image_tag: loading: 'lazy', style: 'width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 18px', alt: image.alt | default: product.title }}"
                 "{%- endfor -%}</div>")
    t0 = m.index('<div class="thumbs">')
    m = m[:t0] + vignettes + m[_fermeture(m, t0, "div") + len("</div>"):]
    # coloris + quantité + panier remplacés par le formulaire produit
    c0 = m.index('<div style="display: flex; flex-direction: column; gap: 10px">\n<strong style="font-size: 15px">Coloris')
    c1 = m.index('<div style="display: flex; flex-direction: column; gap: 10px; font-size: 15px">')
    m = m[:c0] + "@@FORM@@\n" + m[c1:]
    # accordéons
    a0 = m.index('<div style="display: flex; flex-direction: column; border-top: 1px solid {{t.line}}">')
    a1 = _fermeture(m, a0, "div") + len("</div>")
    m = m[:a0] + '<div style="display: flex; flex-direction: column; border-top: 1px solid var(--cl-line)">@@ACC@@</div>' + m[a1:]
    rendu = rendre(m, {**data, "t": t})
    rempl = {
        "Nuage, l'ourson tout doux": "{{ product.title }}",
        "Nuage, l'ourson": "{{ product.title }}",
        "Un petit ourson à serrer fort pour s'endormir, avec une frimousse qui rassure dès le premier câlin.": "@@DESC@@",
        "[âge du certificat] · Norme CE et EN 71": "{% if product.metafields.cl.age_certificat != blank %}{{ product.metafields.cl.age_certificat }} · {% endif %}Norme CE et EN 71",
        "[PRIX] €</span>": "{{ product.selected_or_first_available_variant.price | money }}</span>",
        "Livraison : [délai constaté, préparation + acheminement]": "Livraison : " + DELAI_FAQ,
        "Avec le plaid bébé assorti et votre carte, + [PRIX] €": "Avec le plaid bébé assorti et votre carte{%- assign coffret = all_products['coffret-naissance'] -%}{%- if coffret.id -%}, {{ coffret.price | money }}{%- endif -%}",
        "Certificat du fabricant : [référence du certificat]. Consultable sur demande.": "Certificat du fabricant : {{ product.metafields.cl.certificat_reference }}. Consultable sur demande.",
        "[âge écrit sur le certificat]. Nous n'affichons jamais un âge plus bas.": "{{ product.metafields.cl.age_certificat }}. Nous n'affichons jamais un âge plus bas.",
        "[composition et dimensions du fabricant, mot pour mot].": "{{ product.metafields.cl.matiere }}{% if product.metafields.cl.dimensions != blank %}. {{ product.metafields.cl.dimensions }}{% endif %}",
        "Nuage vient d'arriver chez nous.": "{{ product.title | split: ',' | first }} vient d'arriver chez nous.",
    }
    for a, b in rempl.items():
        rendu = rendu.replace(htmlmod.escape(a, quote=True), b).replace(a, b)
    rendu = rendu.replace("@@DESC@@", "{{ product.description | strip_html | truncatewords: 40 }}")
    rendu = rendu.replace('<p style="margin: 0; font-size: 18px">{{ product.description', '<p style="margin: 0; font-size: 18px">{{ product.description')
    # bouton coffret : lien vers le coffret
    rendu = re.sub(r'<button aria-pressed="[^"]*"[^>]*>[^<]*</button>',
                   '<a href="{{ routes.collections_url }}/coffrets-naissance" style="min-height: 44px; padding: 0 18px; border-radius: 999px; border: 2px solid var(--cl-ink); background: #ffffff; color: var(--cl-ink); font-weight: 800; display: inline-flex; align-items: center">Voir le coffret</a>',
                   rendu)
    rendu = rendu.replace("@@FORM@@", FORMULAIRE).replace("@@ACC@@", ACCORDEONS)
    rendu = rendu.replace('href="Main.dc.html"', 'href="{{ routes.root_url }}"')
    rendu = _vers_variables(_liens(rendu), t)
    return {"cl-fiche.liquid": _enveloppe(rendu, "Calinuage fiche produit")}


def css(html, t):
    s = styles(html)
    s += ".floaty,.cloud,.star,.cloud2{will-change:transform}"
    return _vars_css(t) + "\n" + s.strip() + "\n"


def construire():
    main_html = (MAQUETTE / "Main.dc.html").read_text()
    fiche_html = (MAQUETTE / "Fiche.dc.html").read_text()
    fichiers, t = accueil(main_html)
    fichiers.update(fiche(fiche_html, t))
    SECTIONS.mkdir(exist_ok=True)
    ASSETS.mkdir(exist_ok=True)
    for nom, contenu in fichiers.items():
        (SECTIONS / nom).write_text(contenu)
    (ASSETS / "calinuage.css").write_text(css(main_html, t) + css(fiche_html, t))
    return sorted(fichiers)


if __name__ == "__main__":
    for nom in construire():
        print("écrit", nom)
