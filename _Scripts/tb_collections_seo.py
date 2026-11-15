"""Textes SEO des 58 collections (Le Tabouret de Bar) : contrôle puis envoi sur Shopify.

Source : une fiche Markdown par collection dans Niches/tabouret-de-bar/collections-seo/<handle>.md
    ---
    seo_titre: "…"          (title, 60 caractères affichés au plus)
    seo_description: "…"    (meta description, 110 à 155 caractères)
    intro: "…"              (texte sous le H1, Markdown réduit)
    bouton: "…"             (libellé du bouton du texte du bas)
    ---
    ## H2 / ### H3 / #### H4 / paragraphes / **gras** / [ancre](/collections/…)   ← texte du bas, replié

    <!-- faq -->

    ## Titre de la FAQ (H2)
    ### Question (H3)
    Réponse.

Règles de Raji (14/11) : 4 H2 ou plus dans le texte, des H4 (toujours sous un H3), puis une FAQ propre
à chaque page, titre en H2 et questions en H3. Le mot-clé de la collection dans chaque Hn.

Envoi : descriptionHtml (intro), seo, metafields tbar.texte_bas (HTML), tbar.texte_bas_bouton,
tbar.faq_titre et tbar.faq (lignes « question|réponse », comme les fiches produits).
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
FICHES = RACINE / "Niches/tabouret-de-bar/fiches-produits"
XLSX = RACINE / "04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx"

INTERDITS = ["livraison", "gratuit", "garantie", "fait main", "[", "data-start"]
BASES = {"tabouret-de-bar": r"\btabourets?( hauts?)? de bar\b", "chaise-de-bar": r"\bchaises?( hautes?)? de bar\b"}
MOTS_VIDES = {"et", "en", "avec", "cm"}
MARQUE = "Le Tabouret de Bar"  # layout/tb.liquid ajoute « · Le Tabouret de Bar » au title qui ne le contient pas
MARQUEUR_FAQ = "<!-- faq -->"

# Bornes (14/11) : texte du bas et FAQ
H2_MIN, H2_MAX = 4, 6
MOTS_MIN, MOTS_MAX = 400, 900
GRAS_MIN, GRAS_MAX = 14, 26          # intro + texte du bas + FAQ (règle de Raji : 2 à 3 par grande section)
GRAS_PAR_SECTION = 2                  # chaque section H2 du texte du bas
GRAS_FAQ_MIN = 3
GABARIT_MAX_PAGES = 4                 # un même squelette de titre (mot-clé retiré) sur 4 pages au plus
FAQ_MIN, FAQ_MAX = 4, 6
REPONSE_MIN, REPONSE_MAX = 15, 90


@dataclass(frozen=True)
class Source:
    handle: str
    seo_titre: str
    seo_description: str
    intro: str
    bouton: str
    corps: str
    faq_titre: str = ""
    faq: tuple = ()  # ((question, réponse), …)


# --- lecture -----------------------------------------------------------------

def _lire_faq(bloc: str) -> tuple[str, tuple]:
    titre, faq, q, rep = "", [], None, []
    for morceau in re.split(r"\n\s*\n", bloc.strip()):
        morceau = " ".join(morceau.split())
        if morceau.startswith("### "):
            if q is not None:
                faq.append((q, " ".join(rep)))
            q, rep = morceau[4:], []
        elif morceau.startswith("## "):
            titre = morceau[3:]
        elif morceau:
            rep.append(morceau)
    if q is not None:
        faq.append((q, " ".join(rep)))
    return titre, tuple(faq)


def lire_source(p: Path) -> Source:
    texte = p.read_text(encoding="utf-8")
    _, entete, corps = texte.split("---", 2)
    champs = {}
    for ligne in entete.strip().splitlines():
        cle, _, valeur = ligne.partition(":")
        champs[cle.strip()] = json.loads(valeur.strip())
    corps, _, bloc_faq = corps.partition(MARQUEUR_FAQ)
    faq_titre, faq = _lire_faq(bloc_faq) if bloc_faq else ("", ())
    return Source(handle=p.stem, corps=corps.strip(), faq_titre=faq_titre, faq=faq, **champs)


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


def questions_ailleurs() -> list[str]:
    """Questions déjà posées ailleurs sur le site : FAQ de l'accueil et FAQ des fiches produits."""
    q = []
    faq_accueil = BUILD_SECTIONS / "tb-faq.liquid"
    if faq_accueil.exists():
        q += [re.sub(r"<[^>]+>", "", s).strip()
              for s in re.findall(r"<summary[^>]*>(.*?)</summary>", faq_accueil.read_text(encoding="utf-8"), re.S)]
    for f in sorted(FICHES.glob("*.json")):
        for ligne in json.loads(f.read_text(encoding="utf-8")).get("faq", []):
            q.append(ligne.split("|")[0].strip())
    return [x for x in q if x]


# --- conversion --------------------------------------------------------------

def _insecables(t: str) -> str:
    """Espace insécable devant ? ! : ; (typographie française) : la ponctuation ne passe jamais seule à la ligne."""
    return re.sub(r" ([?!:;])", " \\1", t)


def _en_ligne(t: str) -> str:
    t = _insecables(html.escape(t, quote=False))
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)


def md_vers_html(md: str) -> str:
    out = []
    for bloc in re.split(r"\n\s*\n", md.strip()):
        bloc = " ".join(bloc.split())
        if not bloc:
            continue
        m = re.match(r"(#{2,4}) (.*)", bloc)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{_en_ligne(m.group(2))}</h{n}>")
        else:
            out.append(f"<p>{_en_ligne(bloc)}</p>")
    return "".join(out)


def faq_en_lignes(src: Source) -> str:
    """Valeur du metafield tbar.faq : une ligne « question|réponse » par question."""
    return "\n".join(f"{_insecables(q)}|{_gras(_insecables(r))}" for q, r in src.faq)


def _gras(t: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)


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
    faq = " ".join(f"{q} {r}" for q, r in src.faq)
    t = normaliser(_visible(md_vers_html(src.intro) + md_vers_html(src.corps)) + " " + faq)
    return [m for m in sem if normaliser(m) in t]


def _hierarchie(niveaux: list[str]) -> list[str]:
    """Pas de niveau sauté : le texte commence par un H2, un H4 suit toujours un H3 de la même section."""
    err, courant = [], 1
    for n in map(int, niveaux):
        if n > courant + 1:
            err.append(f"hiérarchie : H{n} sans H{n - 1} au-dessus")
        courant = n
    return err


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
    if not MOTS_MIN <= n_mots <= MOTS_MAX:
        err.append(f"corps : {n_mots} mots ({MOTS_MIN} à {MOTS_MAX})")
    titres = re.findall(r"<h([1-6])>(.*?)</h\1>", corps_html)
    niveaux = [n for n, _ in titres]
    if not H2_MIN <= niveaux.count("2") <= H2_MAX:
        err.append(f"corps : {niveaux.count('2')} H2 ({H2_MIN} à {H2_MAX})")
    if "3" not in niveaux:
        err.append("corps : aucun H3")
    if "4" not in niveaux:
        err.append("corps : aucun H4")
    if set(niveaux) - {"2", "3", "4"}:
        err.append(f"corps : niveaux interdits {sorted(set(niveaux) - {'2', '3', '4'})}")
    err += _hierarchie(niveaux)
    for _, t in titres:
        if not porte_mot_cle(_visible(t), h):
            err.append(f"Hn sans mot-clé : {_visible(t)}")

    faq_html = faq_en_lignes(src)
    gras = [normaliser(_visible(g)) for g in re.findall(r"<strong>(.*?)</strong>", intro_html + corps_html + faq_html)]
    if not GRAS_MIN <= len(gras) <= GRAS_MAX:
        err.append(f"<strong> : {len(gras)} ({GRAS_MIN} à {GRAS_MAX}, FAQ comprise)")
    for g in sorted({g for g in gras if gras.count(g) > 1}):
        err.append(f"<strong> en double : {g}")
    for section in re.split(r"(?=<h2>)", corps_html):
        m = re.match(r"<h2>(.*?)</h2>", section)
        if m and section.count("<strong>") < GRAS_PAR_SECTION:
            err.append(f"section « {_visible(m.group(1))} » : {section.count('<strong>')} <strong> ({GRAS_PAR_SECTION} minimum)")
    if src.faq and faq_html.count("<strong>") < GRAS_FAQ_MIN:
        err.append(f"FAQ : {faq_html.count('<strong>')} <strong> ({GRAS_FAQ_MIN} minimum)")

    liens = re.findall(r'href="([^"]+)"', corps_html)
    if len(liens) != 1:   # Raji, 15/11 : un seul lien, vers la collection fille suivante
        err.append(f"liens : {len(liens)} (un seul lien : la collection suivante)")
    for u in liens:
        m = re.fullmatch(r"/collections/([a-z0-9-]+)", u)
        if not m or m.group(1) not in handles_connus():
            err.append(f"lien inconnu : {u}")
    if f"/collections/{suivante(h)}" not in liens:
        err.append(f"collection suivante non liée : /collections/{suivante(h)}")

    # FAQ : titre H2 et questions H3, chacun avec le mot-clé
    if not porte_mot_cle(src.faq_titre, h):
        err.append(f"FAQ : titre sans mot-clé : {src.faq_titre!r}")
    if not FAQ_MIN <= len(src.faq) <= FAQ_MAX:
        err.append(f"FAQ : {len(src.faq)} questions ({FAQ_MIN} à {FAQ_MAX})")
    for q, r in src.faq:
        if not porte_mot_cle(q, h) or not q.rstrip().endswith("?"):
            err.append(f"FAQ : question sans mot-clé ou sans « ? » : {q}")
        n = len(r.split())
        if not REPONSE_MIN <= n <= REPONSE_MAX:
            err.append(f"FAQ : réponse de {n} mots ({REPONSE_MIN} à {REPONSE_MAX}) : {q}")
        if "|" in q + r or "*" in q or "*" in re.sub(r"\*\*(.+?)\*\*", "", r):
            err.append(f"FAQ : caractère interdit (| ou * hors **gras**) : {q}")

    faq_txt = " ".join(f"{q} {r.replace('**', '')}" for q, r in src.faq)
    tout = normaliser(" ".join([intro_txt, _visible(corps_html), src.seo_titre, src.seo_description, src.bouton,
                                src.faq_titre, faq_txt]))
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


def squelette(titre: str, handle: str) -> str:
    """Le titre sans son mot-clé : sert à repérer un même gabarit recopié d'une collection à l'autre."""
    t = normaliser(titre)
    base = next(b for b in BASES if handle == b or handle.startswith(b + "-"))
    t = re.sub(BASES[base], " ", t)
    racines = [m.rstrip("s").rstrip("e") or m for m in handle[len(base):].split("-") if m and m not in MOTS_VIDES]
    mots = [w for w in re.split(r"[\s']+", t) if w and w not in {"en", "de", "d", "du", "des"}
            and not any(w.startswith(r) for r in racines if len(r) > 1)]
    return " ".join(mots)


def controler_site(srcs: list[Source], hn_accueil: list[str], questions_ailleurs: list[str] = ()) -> list[str]:
    """Aucun titre ni question de FAQ en double sur le site, aucun gabarit de titre recopié partout."""
    err, vus = [], {}
    gabarits: dict[str, set[str]] = {}
    for s in srcs:
        titres = [_visible(t) for _, t in re.findall(r"<h([1-6])>(.*?)</h\1>", md_vers_html(s.corps))]
        for t in titres + [q for q, _ in s.faq]:
            gabarits.setdefault(squelette(t, s.handle), set()).add(s.handle)
    for sq, pages in sorted(gabarits.items()):
        if len(pages) > GABARIT_MAX_PAGES:
            err.append(f"gabarit répété sur {len(pages)} pages (max {GABARIT_MAX_PAGES}) : « {sq} » — {', '.join(sorted(pages))}")
    accueil = {normaliser(t) for t in hn_accueil}
    ailleurs = {normaliser(t) for t in questions_ailleurs}
    for s in srcs:
        titres = [_visible(t) for _, t in re.findall(r"<h([1-6])>(.*?)</h\1>", md_vers_html(s.corps))]
        for t in titres:
            n = normaliser(t)
            if n in accueil:
                err.append(f"{s.handle} : Hn déjà sur l'accueil : {t}")
            elif n in vus:
                err.append(f"{s.handle} : Hn déjà sur {vus[n]} : {t}")
            else:
                vus[n] = s.handle
        for q, _ in s.faq:
            n = normaliser(q)
            if n in ailleurs:
                err.append(f"{s.handle} : question de FAQ déjà posée ailleurs (accueil ou fiche) : {q}")
            elif n in accueil or n in vus:
                err.append(f"{s.handle} : question de FAQ déjà sur {vus.get(n, 'accueil')} : {q}")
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
        champs = [("texte_bas", "multi_line_text_field", md_vers_html(s.corps)),
                  ("texte_bas_bouton", "single_line_text_field", s.bouton)]
        if s.faq:
            champs += [("faq_titre", "single_line_text_field", s.faq_titre),
                       ("faq", "multi_line_text_field", faq_en_lignes(s))]
        sa.gql(mf, {"m": [{"ownerId": cid, "namespace": "tbar", "key": k, "type": t, "value": v} for k, t, v in champs]})
        print("poussé", s.handle)


def erreurs_site_pour(handles: list[str], erreurs: list[str]) -> list[str]:
    """Erreurs du contrôle de site qui concernent les pages envoyées (toutes si aucun handle n'est donné)."""
    if not handles:
        return erreurs
    return [e for e in erreurs if any(re.search(rf"(?<![\w-]){re.escape(h)}(?![\w-])", e) for h in handles)]


def main(argv: list[str]) -> int:
    handles = [a for a in argv if not a.startswith("--")]
    tous = [lire_source(p) for p in sorted(SOURCES.glob("*.md"))]
    choisis = [s for s in tous if not handles or s.handle in handles]
    sem = lire_semantique()
    erreurs = []
    for s in choisis:
        erreurs += [f"{s.handle} : {e}" for e in controler(s, sem.get(s.handle, []))]
    erreurs += erreurs_site_pour(handles, controler_site(tous, hn_accueil(), questions_ailleurs()))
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
