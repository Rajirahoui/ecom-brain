"""Textes SEO des 58 collections (Le Tabouret de Bar) : contrôle puis envoi sur Shopify.

Source : une fiche Markdown par collection dans Niches/tabouret-de-bar/collections-seo/<handle>.md
    ---
    seo_titre: "…"          (title, 60 caractères au plus)
    seo_description: "…"    (meta description, 110 à 155 caractères)
    intro: "…"              (texte sous le H1, Markdown réduit)
    bouton: "…"             (libellé du bouton « Voir + » du texte du bas)
    ---
    ## H2 / ### H3 / paragraphes / **gras** / [ancre](/collections/…)

Envoi : descriptionHtml (intro), seo, metafields tbar.texte_bas (HTML) et tbar.texte_bas_bouton.
Design : docs/superpowers/specs/2026-11-13-tabouret-collections-seo-design.md

Usage : python -I _Scripts/tb_collections_seo.py [handle …] [--push]
"""
from __future__ import annotations

import html
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import shopify_admin as sa  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "Niches/tabouret-de-bar/collections-seo"
BUILD_SECTIONS = RACINE / "Niches/tabouret-de-bar/theme-src/build/sections"
XLSX = RACINE / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx"

INTERDITS = ["livraison", "gratuit", "garantie", "fait main", "[", "data-start"]
BASES = {"tabouret-de-bar": r"\btabourets?( hauts?)? de bar\b", "chaise-de-bar": r"\bchaises?( hautes?)? de bar\b"}
MOTS_VIDES = {"et", "en", "avec", "cm"}
MARQUE = "Le Tabouret de Bar"  # layout/tb.liquid ajoute « · Le Tabouret de Bar » au title qui ne le contient pas


@dataclass(frozen=True)
class Source:
    handle: str
    seo_titre: str
    seo_description: str
    intro: str
    bouton: str
    corps: str


# --- lecture -----------------------------------------------------------------

def lire_source(p: Path) -> Source:
    texte = p.read_text(encoding="utf-8")
    _, entete, corps = texte.split("---", 2)
    champs = {}
    for ligne in entete.strip().splitlines():
        cle, _, valeur = ligne.partition(":")
        champs[cle.strip()] = json.loads(valeur.strip())
    return Source(handle=p.stem, corps=corps.strip(), **champs)


@lru_cache(maxsize=1)
def _menu() -> tuple[tuple[str, str], ...]:
    import tb_collections_menu as menu
    return tuple((col, sa.slug(titre)) for col, titre in menu.lire_collections())


def handles_connus() -> set[str]:
    return {h for _, h in _menu()} | {"all"}


def suivante(handle: str) -> str:
    """Collection suivante dans la même colonne du méga-menu, en boucle fermée."""
    col = next(c for c, h in _menu() if h == handle)
    soeurs = [h for c, h in _menu() if c == col]
    return soeurs[(soeurs.index(handle) + 1) % len(soeurs)]


@lru_cache(maxsize=1)
def _semantique() -> dict[str, list[str]]:
    import openpyxl
    ws = openpyxl.load_workbook(XLSX, read_only=True)["Sémantique"]
    out = {}
    for r in ws.iter_rows(values_only=True):
        if r and isinstance(r[0], int) and r[2] and r[3]:
            out[sa.slug(r[2])] = [m.strip() for m in r[3].split("·") if m.strip()]
    return out


def lire_semantique() -> dict[str, list[str]]:
    return _semantique()


def hn_accueil() -> list[str]:
    """Titres H1-H4 des sections construites de l'accueil et des fiches (hors section collection)."""
    hn = []
    for f in sorted(BUILD_SECTIONS.glob("*.liquid")):
        if f.name == "tb-collection.liquid":
            continue
        for _, t in re.findall(r"<h([1-4])[^>]*>(.*?)</h\1>", f.read_text(encoding="utf-8"), re.S):
            hn.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip())
    return hn


# --- conversion --------------------------------------------------------------

def _en_ligne(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)


def md_vers_html(md: str) -> str:
    out = []
    for bloc in re.split(r"\n\s*\n", md.strip()):
        bloc = " ".join(bloc.split())
        if bloc.startswith("### "):
            out.append(f"<h3>{_en_ligne(bloc[4:])}</h3>")
        elif bloc.startswith("## "):
            out.append(f"<h2>{_en_ligne(bloc[3:])}</h2>")
        else:
            out.append(f"<p>{_en_ligne(bloc)}</p>")
    return "".join(out)


def normaliser(t: str) -> str:
    t = t.lower().replace("’", "'").replace("œ", "oe").replace("æ", "ae")
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip()


def _visible(h: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()


# --- règles ------------------------------------------------------------------

def porte_mot_cle(texte: str, handle: str) -> bool:
    """Le texte porte-t-il le mot-clé de la collection (accordé, accents ignorés) ?"""
    t = normaliser(texte)
    base = next(b for b in BASES if handle == b or handle.startswith(b + "-"))
    if not re.search(BASES[base], t):
        return False
    mots = [m for m in handle[len(base):].split("-") if m and m not in MOTS_VIDES]
    if "sans" in mots:
        if "sans dossier" not in t:
            return False
        mots = [m for m in mots if m not in ("sans", "dossier")]
    for m in mots:
        racine = m[:-1] if m.endswith("s") and len(m) > 3 else m
        racine = racine[:-1] if racine.endswith("e") and len(racine) > 3 else racine
        if not re.search(r"\b" + re.escape(racine), t):
            return False
    return True


def mots_semantiques_presents(src: Source, sem: list[str]) -> list[str]:
    t = normaliser(_visible(md_vers_html(src.intro) + md_vers_html(src.corps)))
    return [m for m in sem if normaliser(m) in t]


def controler(src: Source, sem: list[str]) -> list[str]:
    err = []
    h = src.handle
    intro_html, corps_html = md_vers_html(src.intro), md_vers_html(src.corps)

    intro_txt = _visible(intro_html)
    if not 140 <= len(intro_txt) <= 260:
        err.append(f"intro : {len(intro_txt)} caractères (140 à 260)")
    if not porte_mot_cle(re.split(r"(?<=[.!?])\s", intro_txt)[0], h):
        err.append("intro : mot-clé absent de la 1re phrase")
    n_strong_intro = intro_html.count("<strong>")
    if not 1 <= n_strong_intro <= 2:
        err.append(f"intro : {n_strong_intro} <strong> (1 à 2)")

    n_mots = len(_visible(corps_html).split())
    if not 220 <= n_mots <= 400:
        err.append(f"corps : {n_mots} mots (220 à 400)")
    titres = re.findall(r"<h([1-6])>(.*?)</h\1>", corps_html)
    niveaux = [n for n, _ in titres]
    if niveaux.count("2") != 1 or not 2 <= niveaux.count("3") <= 4 or set(niveaux) - {"2", "3"}:
        err.append(f"corps : structure Hn {niveaux} (1 H2, 2 à 4 H3)")
    for _, t in titres:
        if not porte_mot_cle(_visible(t), h):
            err.append(f"Hn sans mot-clé : {_visible(t)}")

    gras = [normaliser(_visible(g)) for g in re.findall(r"<strong>(.*?)</strong>", intro_html + corps_html)]
    if not 5 <= len(gras) <= 9:
        err.append(f"<strong> : {len(gras)} (5 à 9)")
    for g in sorted({g for g in gras if gras.count(g) > 1}):
        err.append(f"<strong> en double : {g}")

    liens = re.findall(r'href="([^"]+)"', corps_html)
    if not 1 <= len(liens) <= 4:
        err.append(f"liens : {len(liens)} (1 à 4)")
    for u in liens:
        m = re.fullmatch(r"/collections/([a-z0-9-]+)", u)
        if not m or m.group(1) not in handles_connus():
            err.append(f"lien inconnu : {u}")
    if f"/collections/{suivante(h)}" not in liens:
        err.append(f"collection suivante non liée : /collections/{suivante(h)}")

    tout = normaliser(" ".join([intro_txt, _visible(corps_html), src.seo_titre, src.seo_description, src.bouton]))
    for mot in INTERDITS:
        if normaliser(mot) in tout or mot in corps_html:
            err.append(f"texte interdit : {mot}")

    affiche = len(src.seo_titre) + (0 if MARQUE in src.seo_titre else len(f" · {MARQUE}"))
    if affiche > 60 or not porte_mot_cle(src.seo_titre, h):
        err.append(f"titre SEO : {affiche} caractères affichés (60 au plus) ou mot-clé absent")
    if not 110 <= len(src.seo_description) <= 155:
        err.append(f"meta description : {len(src.seo_description)} caractères (110 à 155)")
    if "<" in src.bouton or not porte_mot_cle(src.bouton, h):
        err.append("bouton : mot-clé absent ou balise")

    presents = mots_semantiques_presents(src, sem)
    if len(presents) < min(6, len(sem)):
        err.append(f"sémantique : {len(presents)}/{len(sem)} placés (6 minimum)")
    return err


def controler_site(srcs: list[Source], hn_accueil: list[str]) -> list[str]:
    err, vus = [], {}
    accueil = {normaliser(t) for t in hn_accueil}
    for s in srcs:
        for _, t in re.findall(r"<h([1-6])>(.*?)</h\1>", md_vers_html(s.corps)):
            n = normaliser(_visible(t))
            if n in accueil:
                err.append(f"{s.handle} : Hn déjà sur l'accueil : {_visible(t)}")
            elif n in vus:
                err.append(f"{s.handle} : Hn déjà sur {vus[n]} : {_visible(t)}")
            else:
                vus[n] = s.handle
    return err


# --- envoi -------------------------------------------------------------------

def pousser(srcs: list[Source]) -> None:
    q = """query($c:String){ collections(first:250, after:$c){ nodes { id handle } pageInfo { hasNextPage endCursor } } }"""
    ids, c = {}, None
    while True:
        d = sa.gql(q, {"c": c})["collections"]
        ids.update({n["handle"]: n["id"] for n in d["nodes"]})
        if not d["pageInfo"]["hasNextPage"]:
            break
        c = d["pageInfo"]["endCursor"]
    maj = """mutation($input: CollectionInput!){ collectionUpdate(input:$input){ collection { id } userErrors { field message } } }"""
    mf = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ metafields { id } userErrors { field message } } }"""
    for s in srcs:
        cid = ids[s.handle]
        sa.gql(maj, {"input": {"id": cid, "descriptionHtml": md_vers_html(s.intro),
                               "seo": {"title": s.seo_titre, "description": s.seo_description}}})
        sa.gql(mf, {"m": [
            {"ownerId": cid, "namespace": "tbar", "key": "texte_bas", "type": "multi_line_text_field",
             "value": md_vers_html(s.corps)},
            {"ownerId": cid, "namespace": "tbar", "key": "texte_bas_bouton", "type": "single_line_text_field",
             "value": s.bouton},
        ]})
        print("poussé", s.handle)


def main(argv: list[str]) -> int:
    handles = [a for a in argv if not a.startswith("--")]
    tous = [lire_source(p) for p in sorted(SOURCES.glob("*.md"))]
    choisis = [s for s in tous if not handles or s.handle in handles]
    sem = lire_semantique()
    erreurs = []
    for s in choisis:
        erreurs += [f"{s.handle} : {e}" for e in controler(s, sem.get(s.handle, []))]
    erreurs += controler_site(tous, hn_accueil())
    for e in erreurs:
        print(e)
    print(f"{len(choisis)} source(s), {len(erreurs)} erreur(s)")
    if erreurs:
        return 1
    if "--push" in argv:
        sa.assert_shop()
        pousser(choisis)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
