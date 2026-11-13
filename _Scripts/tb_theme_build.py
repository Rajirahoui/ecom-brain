"""Construit le thème « Le Tabouret de Bar » depuis les maquettes, puis le pousse sur Shopify.

Sources : Niches/tabouret-de-bar/maquette-src/{accueil-v2,fiche-produit-v1}.html
Sorties : Niches/tabouret-de-bar/theme-src/ (fichiers du thème, versionnés dans le vault)
Les fichiers écrits à la main vivent dans theme-src/manuel/ et sont copiés tels quels.

Usage : python -I _Scripts/tb_theme_build.py [--push]
"""
from __future__ import annotations

import html as htmlmod
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from tb_css import prefix_css  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
NICHE = RACINE / "Niches/tabouret-de-bar"
SRC = NICHE / "maquette-src"
OUT = NICHE / "theme-src"
MANUEL = OUT / "manuel"
THEME_ID = "gid://shopify/OnlineStoreTheme/211229081925"
PHOTOS = json.loads((SRC / "photos-provisoires.json").read_text(encoding="utf-8"))

# Correctifs ajoutés au CSS des maquettes (portée .tb déjà comprise).
CSS_EXTRA = """
.tb img{height:auto}
.tb .tb-vide{background:var(--creme);width:100%;height:100%;min-height:120px}
"""

# Accueil : commentaire de la maquette -> (fichier, nom affiché, liens dans l'ordre des href="#", désactivée)
ACCUEIL = [
    ("01 Héros", "tb-heros", "Héros (deux panneaux)", [], False),
    ("02 Phrase", "tb-phrase", "Phrase de marque", [], False),
    ("03 Mosaïque", "tb-mosaique", "Mosaïque de catégories",
     ["/collections/all", "/collections/chaise-de-bar", "/collections/tabouret-de-bar-reglable",
      "/collections/tabouret-de-bar-pivotant", "/collections/tabouret-de-bar-avec-dossier"], False),
    ("04 Composez", "tb-ilot", "Composez votre îlot", ["/collections/all"], False),
    ("05 Nos coups", "tb-coups-de-coeur", "Nos coups de cœur (cartes provisoires)", ["/collections/all"] * 20, False),
    ("06 Les hauteurs", "tb-hauteurs", "Les hauteurs les plus recherchées",
     ["/collections/all", "/collections/tabouret-de-bar-65-cm", "/collections/tabouret-de-bar-reglable",
      "/collections/tabouret-de-bar-avec-dossier"], False),
    ("07 Manifeste", "tb-manifeste", "Manifeste avec tampon", [], False),
    ("08 Trouvez", "tb-styles", "Trouvez votre style",
     ["/collections/tabouret-de-bar-industriel", "/collections/tabouret-de-bar-scandinave",
      "/collections/tabouret-de-bar-bois", "/collections/tabouret-de-bar-velours"], False),
    ("09 Avis", "tb-avis", "Avis (caché au lancement)", [], True),
    ("10 Annonce", "tb-annonce-marque", "Annonce de marque", ["/#hauteurs"], False),
    ("11 Notre promesse", "tb-promesse", "Notre promesse", ["/pages/contact"], False),
    ("12 Commander", "tb-zen", "Commander l'esprit tranquille",
     ["/pages/politique-d-expedition", "/pages/contact", "/pages/politique-de-retour-et-remboursement"], False),
    ("13 Chez vous", "tb-chez-vous", "Chez vous (caché au lancement)", [], True),
    ("14 FAQ", "tb-faq", "Questions fréquentes", [], False),
    ("15 Texte SEO", "tb-texte-seo", "Texte SEO",
     ["/collections/tabouret-de-bar-reglable", "/collections/tabouret-de-bar-reglable",
      "/collections/tabouret-de-bar-avec-dossier", "/collections/tabouret-de-bar-velours",
      "/collections/chaise-de-bar"], False),
    ("16 Barre", "tb-reassurance", "Barre de réassurance", [], False),
    ("17 Lettre", "tb-lettre", "Lettre d'information", [], False),
]

ATTR = re.compile(r'([\w:-]+)="([^"]*)"')


def blocs(page: str) -> dict[str, str]:
    corps = page[page.find("<body"):]
    morceaux = re.split(r"(<!--.*?-->)", corps, flags=re.S)
    out, cle = {}, "(début)"
    for m in morceaux:
        if m.startswith("<!--"):
            cle = m[4:-3].strip()
            continue
        out[cle] = out.get(cle, "") + m
    return out


def css_de(page: str) -> str:
    return "\n".join(re.findall(r"<style>(.*?)</style>", page, re.S))


def sprite(pages: list[str]) -> str:
    vus, symboles = set(), []
    for p in pages:
        for s in re.findall(r"<symbol id=\"([\w-]+)\".*?</symbol>", p, re.S):
            pass
        for m in re.finditer(r"(<symbol id=\"([\w-]+)\".*?</symbol>)", p, re.S):
            sid = m.group(2)
            if sid in vus or "tiktok" in sid:
                continue
            vus.add(sid)
            symboles.append(m.group(1))
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">\n  '
            + "\n  ".join(symboles) + "\n</svg>\n")


def liquid_str(v: str) -> str:
    return '"' + v.replace('"', "&quot;") + '"'


def images_en_reglages(frag: str, prefixe_label: str = "Photo") -> tuple[str, list[dict], dict]:
    reglages, defauts, n = [], {}, [0]

    def rempl(m):
        attrs = dict(ATTR.findall(m.group(1)))
        src = htmlmod.unescape(attrs.pop("src", ""))
        n[0] += 1
        rid = f"img_{n[0]}"
        alt = attrs.get("alt", "")
        label = f"{prefixe_label} {n[0]}" + (f" — {alt}" if alt else "")
        reglages.append({"type": "image_picker", "id": rid, "label": label[:70]})
        info = PHOTOS.get(src)
        if info:
            defauts[rid] = f"shopify://shop_images/{info['nom']}"
        opts = [f"alt: {liquid_str(alt)}"]
        opts.append(f"loading: {liquid_str(attrs.get('loading', 'lazy'))}")
        if "fetchpriority" in attrs:
            opts.append(f"fetchpriority: {liquid_str(attrs['fetchpriority'])}")
        if "style" in attrs:
            opts.append(f"style: {liquid_str(attrs['style'])}")
        opts.append('widths: "400, 700, 1000, 1400, 1800"')
        return ("{%- if section.settings." + rid + " != blank -%}{{ section.settings." + rid
                + " | image_url: width: 1800 | image_tag: " + ", ".join(opts)
                + " }}{%- else -%}<div class=\"tb-vide\"></div>{%- endif -%}")

    frag = re.sub(r"<img\b([^>]*)>", rempl, frag)
    return frag, reglages, defauts


def remplacer_liens(frag: str, liens: list[str]) -> str:
    it = iter(liens)

    def r(m):
        try:
            return f'href="{next(it)}"'
        except StopIteration:
            return m.group(0)

    return re.sub(r'href="#"', r, frag)


def section(nom_fichier: str, nom: str, corps: str, reglages: list[dict], js: str = "") -> str:
    schema = {"name": nom[:25], "settings": reglages, "presets": [{"name": nom[:25]}]}
    script = f"\n<script>{js}</script>\n" if js else ""
    return (f"{{%- comment -%}} {nom} — généré par _Scripts/tb_theme_build.py depuis accueil-v2.html. "
            f"Le texte est celui de la maquette ; les photos se changent dans l'éditeur. {{%- endcomment -%}}\n"
            f"{corps.strip()}\n{script}\n{{% schema %}}\n{json.dumps(schema, ensure_ascii=False, indent=2)}\n{{% endschema %}}\n")


def formulaire_lettre(frag: str) -> str:
    """Le faux formulaire de la maquette devient le vrai formulaire client Shopify (tag newsletter)."""
    debut, fin = frag.find("<form"), frag.find("</form>") + len("</form>")
    vrai = ("{%- form 'customer', class: 'tb-form-lettre' -%}"
            "<input type=\"hidden\" name=\"contact[tags]\" value=\"newsletter,guide-hauteurs\">"
            "{%- if form.posted_successfully? -%}<p class=\"legal\">Merci, c'est noté.</p>{%- endif -%}"
            "<label for=\"email\">Votre adresse e-mail</label>"
            "<input id=\"email\" type=\"email\" name=\"contact[email]\" placeholder=\"Votre adresse e-mail\" autocomplete=\"email\" required>"
            "<button class=\"btn btn-noir\" type=\"submit\">Je m'inscris</button>"
            "<p class=\"legal\">Désinscription en un clic, à tout moment.</p>{%- endform -%}")
    return frag[:debut] + vrai + frag[fin:] if debut != -1 else frag


def faq_jsonld(frag: str) -> str:
    """Données structurées FAQPage tirées des accordéons ; une réponse encore entre [crochets] n'y entre pas."""
    def propre(x: str) -> str:
        return " ".join(htmlmod.unescape(re.sub(r"<[^>]+>", "", x)).split())

    questions = []
    for q, r in re.findall(r"<details\b[^>]*>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>", frag, re.S):
        if "[" in r:
            continue
        questions.append({"@type": "Question", "name": propre(q),
                          "acceptedAnswer": {"@type": "Answer", "text": propre(r)}})
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": questions}
    corps = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{corps}</script>'


def construire() -> dict[str, str]:
    accueil = (SRC / "accueil-v2.html").read_text(encoding="utf-8")
    fiche = (SRC / "fiche-produit-v1.html").read_text(encoding="utf-8")
    fichiers: dict[str, str] = {}

    fichiers["assets/tb-accueil.css"] = prefix_css(css_de(accueil)) + CSS_EXTRA
    fichiers["assets/tb-fiche.css"] = prefix_css(css_de(fiche)) + CSS_EXTRA
    fichiers["snippets/tb-icones.liquid"] = sprite([accueil, fiche])

    b = blocs(accueil)
    js_onglets = re.findall(r"<script>(.*?)</script>", accueil, re.S)
    index = {"layout": "tb", "sections": {}, "order": []}
    for prefixe, fichier, nom, liens, desactive in ACCUEIL:
        cle = next(k for k in b if k.startswith(prefixe))
        frag = b[cle].replace("<main>", "").replace("</main>", "")
        frag = remplacer_liens(frag, liens)
        if fichier == "tb-faq":
            frag = frag.replace('<section class="faq">', '<section class="faq" id="faq">', 1)
            frag = frag + "\n" + faq_jsonld(frag)
        if fichier == "tb-lettre":
            frag = formulaire_lettre(frag)
        frag, reglages, defauts = images_en_reglages(frag)
        js = js_onglets[0] if fichier == "tb-coups-de-coeur" and js_onglets else ""
        fichiers[f"sections/{fichier}.liquid"] = section(fichier, nom, frag, reglages, js)
        cle_json = fichier.replace("-", "_")
        entree = {"type": fichier, "settings": defauts}
        if desactive:
            entree["disabled"] = True
        index["sections"][cle_json] = entree
        index["order"].append(cle_json)
    fichiers["templates/index.json"] = json.dumps(index, ensure_ascii=False, indent=2)

    # fichiers écrits à la main (en-tête, pied, mise en page, fiche produit…)
    if MANUEL.exists():
        for f in MANUEL.rglob("*"):
            if f.is_file():
                fichiers[f.relative_to(MANUEL).as_posix()] = f.read_text(encoding="utf-8")
    return fichiers


def ecrire(fichiers: dict[str, str]) -> None:
    for chemin, contenu in fichiers.items():
        p = OUT / "build" / chemin
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(contenu, encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    f = construire()
    if (OUT / "build").exists():
        shutil.rmtree(OUT / "build")
    ecrire(f)
    print(len(f), "fichiers ->", OUT / "build")
    if "--push" in sys.argv:
        import shopify_admin as sa
        sa.assert_shop()
        rang = {"assets": 0, "snippets": 1, "layout": 2, "sections": 3, "templates": 4}
        ordre = sorted(f, key=lambda k: rang.get(k.split("/")[0], 5))
        for groupe in range(6):
            lot = {k: f[k] for k in ordre if rang.get(k.split("/")[0], 5) == groupe}
            if lot:
                sa.upsert_theme_files(THEME_ID, lot)
        print("poussé sur", THEME_ID)
