#!/usr/bin/env python3
"""Vérifie les textes d'une maquette de store et capture ses pages en webp.

  python3 _Scripts/maquette_store.py verifier <dossier>
  python3 _Scripts/maquette_store.py capturer <dossier> --sortie <dir>
  python3 _Scripts/maquette_store.py controler <dossier>
  python3 _Scripts/maquette_store.py perf --accueil <lh.json> --produit <lh.json> --apercu <url> --sortie <perf.json>

Deux formes de version : la toile (canvas.json v3, une planche par .dc.html, autant que le store en demande, 60 au plus),
ou l'ancienne forme à 5 pages fixes en ordinateur et téléphone, gardée pour les versions déjà faites.
"""

import argparse
import base64
import json
import functools
import http.server
import re
import shutil
import socket
import sys
import tempfile
import threading
import time
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regles_copy import REGLES, fautes  # noqa: E402,F401

PAGES = ("accueil", "collection", "produit", "panier", "contenu")
LARGEURS = {"ordinateur": 1440, "telephone": 390}
MAX_OCTETS = 10 * 1024 * 1024
RUNTIME = Path(__file__).resolve().parent / "dc-runtime.js"
# Toile : planches exigées par nom de fichier (recette « maquette store », § 2), plafond technique par version.
REQUISES_ORDINATEUR = tuple(f"{p.capitalize()}.dc.html" for p in PAGES)
REQUISES_TELEPHONE = tuple(f"{p.capitalize()}Mobile.dc.html" for p in PAGES)
REQUISES_AUTRES = ("MenuOuvert.dc.html", "TiroirPanier.dc.html", "Cgv.dc.html", "MentionsLegales.dc.html", "Confidentialite.dc.html", "Retractation.dc.html")
PLANCHES_MAX = 60
NOM_PLANCHE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_.-]*\.dc\.html$")


def lire_canvas(dossier: Path) -> dict | None:
    """canvas.json v3 de la version ; None s'il n'y en a pas ; ValueError s'il est illisible."""
    f = Path(dossier) / "canvas.json"
    if not f.exists():
        return None
    try:
        c = json.loads(f.read_text(encoding="utf-8"))
    except (ValueError, OSError) as e:
        raise ValueError("illisible") from e
    if not isinstance(c, dict) or c.get("v") != 3 or not isinstance(c.get("boards"), dict):
        raise ValueError("illisible")
    return c


def planches(dossier: Path) -> list[tuple[str, int]]:
    """(fichier, largeur) de chaque planche, dans l'ordre du canvas."""
    c = lire_canvas(dossier) or {"boards": {}, "order": []}
    boards = c["boards"]
    ordre = [f for f in c.get("order") or [] if f in boards] + [f for f in boards if f not in (c.get("order") or [])]
    return [(f, int(boards[f].get("w") or 1440)) for f in ordre]


def fautes_rendu(nom: str, texte: str) -> list[str]:
    """Fautes du texte rendu par le navigateur (couvre le contenu venu des scripts)."""
    trouvees = fautes(texte)
    if "{{" in texte or "}}" in texte:  # liaison non résolue visible à l'écran
        trouvees.append("texte provisoire")
    return [f"{nom}: {f}" for f in dict.fromkeys(trouvees)]


def nom_capture(page: str, largeur: str) -> str:
    return f"{page}-{largeur}.webp"


def pages_attendues(dossier: Path) -> dict[str, tuple[Path | None, Path | None]]:
    def un(nom):
        p = Path(dossier) / nom
        return p if p.is_file() else None
    return {p: (un(f"{p.capitalize()}.dc.html"), un(f"{p.capitalize()}Mobile.dc.html")) for p in PAGES}


class _Texte(HTMLParser):
    """Texte visible avec sa ligne ; alt, title et placeholder inclus."""

    def __init__(self):
        super().__init__()
        self.morceaux, self._saut = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self._saut += 1
        for k, v in attrs:
            if k in ("alt", "title", "placeholder") and v:
                self.morceaux.append((self.getpos()[0], v))

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._saut:
            self._saut -= 1

    def handle_data(self, data):
        if not self._saut and data.strip():
            self.morceaux.append((self.getpos()[0], data))


SECTION_ID = re.compile(r"^[a-z0-9-]{1,40}$")
VARIABLES = ("fond", "texte", "bouton", "accent", "police-titre", "police-texte", "rayon")
VARIANTES = ("A.dc.html", "B.dc.html", "C.dc.html")
VIDES = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class _Sections(HTMLParser):
    """Sections data-section dans l'ordre du document (id, nom, dans une autre section ?) et texte des <style>."""

    def __init__(self):
        super().__init__()
        self.sections, self.styles, self._pile, self._style = [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self._style += 1
        sec = "data-section" in a
        if sec:
            self.sections.append((a["data-section"] or "", a.get("data-section-nom"), any(s for _, s in self._pile)))
        if tag not in VIDES:
            self._pile.append((tag, sec))

    def handle_endtag(self, tag):
        if tag == "style" and self._style:
            self._style -= 1
        if any(t == tag for t, _ in self._pile):  # balise non fermée dedans : on dépile jusqu'à elle
            while self._pile and self._pile.pop()[0] != tag:
                pass

    def handle_data(self, data):
        if self._style:
            self.styles.append(data)


def _sections_et_styles(html: str) -> _Sections:
    p = _Sections()
    p.feed(html)
    return p


def fautes_contrat(nom: str, html: str, exiger_sections: bool) -> list[str]:
    """Contrats de planche (spec Sites v2, lot 2) : sections repérées, et les 7 variables de marque déclarées sur :root et utilisées."""
    if nom.endswith("Mobile.dc.html"):  # la page téléphone importe sa page ordinateur
        return []
    p = _sections_et_styles(html)
    f = ["aucune section repérée (data-section)"] if exiger_sections and not p.sections else []
    vus = set()
    for ident, libelle, dedans in p.sections:
        if not SECTION_ID.match(ident):
            f.append(f"data-section « {ident} » refusé")
            continue
        if ident in vus:
            f.append(f"data-section « {ident} » en double")
        vus.add(ident)
        if not (libelle or "").strip():
            f.append(f"section « {ident} » sans data-section-nom")
        if dedans:
            f.append(f"section « {ident} » dans une autre section")
    racine = " ".join(re.findall(r":root\s*\{([^}]*)\}", " ".join(p.styles)))
    for v in VARIABLES:
        if not re.search(rf"--cx-{v}\s*:", racine):
            f.append(f"variable --cx-{v} absente de :root")
        elif not re.search(rf"var\(\s*--cx-{v}\s*[,)]", html):
            f.append(f"variable --cx-{v} déclarée mais jamais utilisée")
    return [f"{nom}: {x}" for x in f]


def _verifier_variantes(dossier: Path, ident: str) -> list[str]:
    """Toile des variantes d'une section : A, B et C seulement, chacune portant cette seule section, au contrat."""
    if not SECTION_ID.match(ident):
        return [f"--variantes: id « {ident} » refusé"]
    try:
        lire_canvas(dossier)
    except ValueError:
        return ["canvas.json: illisible"]
    noms = [f for f, _ in planches(dossier)]
    sorties = [f"{v}: variante absente du canvas" for v in VARIANTES if v not in noms]
    sorties += [f"{f}: seules A, B et C sont permises" for f in noms if f not in VARIANTES]
    for f in VARIANTES:
        chemin = Path(dossier) / f
        if f not in noms:
            continue
        if not chemin.is_file():
            sorties.append(f"{f}: planche absente")
            continue
        html = chemin.read_text(encoding="utf-8")
        sorties += _fautes_planche(chemin, f) + fautes_contrat(f, html, True)
        if [s for s, _, dedans in _sections_et_styles(html).sections if not dedans] != [ident]:
            sorties.append(f"{f}: une seule section « {ident} » attendue")
    return sorties


def _fautes_planche(chemin: Path, nom: str) -> list[str]:
    p = _Texte()
    p.feed(chemin.read_text(encoding="utf-8"))
    return [f"{nom}:{ligne}: {f}" for ligne, txt in p.morceaux for f in fautes(txt)]


def _verifier_toile(dossier: Path) -> list[str]:
    try:
        lire_canvas(dossier)
    except ValueError:
        return ["canvas.json: illisible"]
    liste = planches(dossier)
    sorties = []
    if len(liste) > PLANCHES_MAX:
        sorties.append(f"canvas.json: {len(liste)} planches, {PLANCHES_MAX} au plus")
    noms = {f for f, _ in liste}
    sorties += [f"{r}: planche requise absente du canvas" for r in REQUISES_ORDINATEUR + REQUISES_TELEPHONE + REQUISES_AUTRES if r not in noms]
    for f, _ in liste:
        if not NOM_PLANCHE.match(f):
            sorties.append(f"{f}: nom de planche refusé")
            continue
        chemin = Path(dossier) / f
        if not chemin.is_file():
            sorties.append(f"{f}: planche absente")
            continue
        sorties += _fautes_planche(chemin, f) + fautes_contrat(f, chemin.read_text(encoding="utf-8"), f in REQUISES_ORDINATEUR)
    return sorties


def cibles_capture(dossier: Path) -> list[tuple[str, int, str]]:
    """(fichier, largeur, nom du webp) à capturer : chaque planche de la toile, plus les 10 noms historiques des 5 pages."""
    historiques = [(f"{p.capitalize()}{'' if cote == 'ordinateur' else 'Mobile'}.dc.html", l, nom_capture(p, cote)) for p in PAGES for cote, l in LARGEURS.items()]
    if lire_canvas(dossier) is None:
        return historiques
    toile = [(f, l, f.removesuffix(".dc.html") + ".webp") for f, l in planches(dossier) if NOM_PLANCHE.match(f)]
    noms = {f for f, _, _ in toile}
    return toile + [c for c in historiques if c[0] in noms]


CALQUE_MOTS = 8  # spec maquette vivante § 6.2 : 8 mots de suite identiques au relevé = faute


def _mots(texte: str) -> list[str]:
    """Comparaison normalisée : casse, ponctuation et espaces ignorés."""
    return re.findall(r"[^\W_]+", texte.lower())


def _suites(mots: list[str]) -> set[tuple[str, ...]]:
    return {tuple(mots[i:i + CALQUE_MOTS]) for i in range(len(mots) - CALQUE_MOTS + 1)}


def _chaines(x) -> list[str]:
    if isinstance(x, str):
        return [x]
    if isinstance(x, dict):
        x = list(x.values())
    return [c for v in x for c in _chaines(v)] if isinstance(x, list) else []


def lire_releve(releve: Path) -> tuple[set[tuple[str, ...]], list[str]] | None:
    """Suites de 8 mots du relevé et noms interdits (domaine, marque) ; None si textes.json manque ou ne se lit pas."""
    try:
        textes = json.loads((releve / "textes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    try:
        sections = json.loads((releve / "sections.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        sections = None
    marque = sections.get("marque") if isinstance(sections, dict) else None
    # une promesse ou un angle cité mot à mot dans sections.json se recopie aussi
    suites = set().union(set(), *(_suites(_mots(t)) for t in _chaines(textes) + _chaines(sections)))
    return suites, [n for n in (releve.parent.name.lower(), marque) if isinstance(n, str) and n.strip()]


ATTRIBUTS_CALQUE = ("aria-label", "value", "content")
CHAINE = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'|`((?:[^`\\]|\\.)*)`')


def textes_de_scripts(brut: str) -> list[str]:
    """Le texte porté par le code de la planche (scripts x-dc, data-props) : les chaînes littérales, chacune à part."""
    import html as _html
    codes = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", brut, re.I)
    codes += [_html.unescape(a or b) for a, b in re.findall(r"""\sdata-props\s*=\s*(?:"([^"]*)"|'([^']*)')""", brut, re.I)]
    attributs = [_html.unescape(a or b) for a, b in re.findall(r"""\s(?:%s)\s*=\s*(?:"([^"]*)"|'([^']*)')""" % "|".join(ATTRIBUTS_CALQUE), brut, re.I)]
    return [_html.unescape(next(g for g in m if g is not None)) for code in codes for m in CHAINE.findall(code) if any(m)] + attributs


def _fautes_calque(chemin: Path, nom: str, suites: set, interdits: list[str]) -> list[str]:
    brut = chemin.read_text(encoding="utf-8")
    p = _Texte()
    p.feed(brut)
    segments = [_mots(" ".join(t for _, t in p.morceaux))] + [_mots(t) for t in textes_de_scripts(brut)]
    mots = [m for seg in segments for m in seg + ["|"]]
    sorties = []
    reprise = next((s for seg in segments for s in _suites(seg) if s in suites), None)
    if reprise:
        sorties.append(f"{nom}: 8 mots repris du concurrent : « {' '.join(reprise)} »")
    if "teardown/" in brut:
        sorties.append(f"{nom}: référence à un fichier de teardown/")
    texte = " " + " ".join(mots) + " "
    for n in interdits:
        domaine = "." in n  # un domaine se cherche partout (liens compris), une marque en mots entiers du texte visible
        if (n.lower() in brut.lower()) if domaine else (" " + " ".join(_mots(n)) + " " in texte):
            sorties.append(f"{nom}: nom ou domaine du concurrent ({n})")
    return sorties


def verifier(dossier: Path, calque: Path | None = None, variantes: str | None = None) -> list[str]:
    if variantes is not None:
        return _verifier_variantes(Path(dossier), variantes)
    if (Path(dossier) / "canvas.json").exists():
        sorties = _verifier_toile(dossier)
        if calque is None:
            return sorties
        lu = lire_releve(Path(calque))
        if lu is None:
            return sorties + ["textes.json: relevé illisible ou absent, contrôle de calque impossible"]
        if not lu[0]:
            sorties.append("textes.json: relevé vide, contrôle de calque impossible")
        for f, _ in planches(dossier):
            chemin = Path(dossier) / f
            if NOM_PLANCHE.match(f) and chemin.is_file():
                sorties += _fautes_calque(chemin, f, *lu)
        return sorties
    sorties = []
    for page, couple in pages_attendues(dossier).items():
        for chemin, nom in zip(couple, (f"{page.capitalize()}.dc.html", f"{page.capitalize()}Mobile.dc.html")):
            if chemin is None:
                sorties.append(f"{nom}: page absente")
                continue
            p = _Texte()
            p.feed(chemin.read_text(encoding="utf-8"))
            for ligne, txt in p.morceaux:
                sorties += [f"{nom}:{ligne}: {f}" for f in fautes(txt)]
    return sorties


TEXTES_THEME = {".liquid", ".json", ".css", ".js", ".html", ".svg", ".txt", ".md"}


# Relevé d'une boutique à calquer (recette Teardown § 6 bis) : schéma fixe de sections.json, relu tel quel par Cortex.
PAGES_RELEVE = ("accueil", "collection", "produit", "panier")
ROLES_RELEVE = ("accroche", "produits", "benefices", "preuve", "avis", "offre", "reassurance", "faq", "histoire", "contenu", "navigation", "autre")
CLES_SECTION_RELEVE = ("id", "nom", "role", "angle", "promesse", "mecanique")


def verifier_releve(dossier: Path) -> list[str]:
    """Fautes de sections.json d'un relevé, une par ligne, préfixées « sections.json: » ; [] s'il est au format."""
    try:
        d = json.loads((dossier / "sections.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ["sections.json: sections.json absent ou illisible"]
    if not isinstance(d, dict):
        return ["sections.json: le fichier doit être un objet { marque, pages }"]
    f = []
    if not isinstance(d.get("marque"), str) or not d["marque"].strip():
        f.append("marque absente")
    pages = d.get("pages")
    if not isinstance(pages, dict):
        f.append("pages doit être un objet { accueil, collection, produit, panier }")
        pages = {}
    elif not pages:
        f.append("aucune page")
    for page, sections in pages.items():
        if page not in PAGES_RELEVE:
            f.append(f"page inconnue « {page} » ({', '.join(PAGES_RELEVE)})")
            continue
        if not isinstance(sections, list) or not sections:
            f.append(f"{page} : aucune section")
            continue
        if len(sections) > 40:
            f.append(f"{page} : plus de 40 sections")
        vus = set()
        for i, s in enumerate(sections):
            o = f"{page}[{i}]"
            if not isinstance(s, dict) or set(s) != set(CLES_SECTION_RELEVE):
                f.append(f"{o} : clés attendues {', '.join(CLES_SECTION_RELEVE)}")
                continue
            ident = s["id"]
            if not isinstance(ident, str) or not SECTION_ID.match(ident):
                f.append(f"{o} : id « {ident} » hors format (a-z, 0-9, tiret, 40 au plus)")
            elif ident in vus:
                f.append(f"{o} : id « {ident} » en double")
            else:
                vus.add(ident)
            if not isinstance(s["nom"], str) or not s["nom"].strip():
                f.append(f"{o} : nom vide")
            elif len(s["nom"]) > 60:
                f.append(f"{o} : nom de plus de 60 caractères")
            if s["role"] not in ROLES_RELEVE:
                f.append(f"{o} : rôle « {s['role']} » hors liste ({', '.join(ROLES_RELEVE)})")
            for k in ("angle", "promesse", "mecanique"):
                if not isinstance(s[k], str):
                    f.append(f"{o} : {k} doit être un texte")
                elif len(s[k]) > 300:
                    f.append(f"{o} : {k} de plus de 300 caractères")
    return [f"sections.json: {x}" for x in f]


def verifier_theme(theme: Path, calque: Path | None = None) -> list[str]:
    """Avant tout push d'un thème tiré d'une maquette calquée : rien du relevé ne sort vers un thème (spec maquette vivante § 6.3)."""
    import hashlib
    empreintes = {}
    interdits: list[str] = []
    suites_releve: set = set()
    if calque is not None:
        empreintes = {hashlib.sha256(f.read_bytes()).hexdigest(): f.name for f in Path(calque).iterdir() if f.is_file() and f.suffix != ".json"}
        lu = lire_releve(Path(calque))
        interdits = lu[1] if lu else [Path(calque).parent.name.lower()]
        suites_releve = lu[0] if lu else set()
    sorties = []
    for f in sorted(p for p in Path(theme).rglob("*") if p.is_file()):
        rel = f.relative_to(theme).as_posix()
        if "teardown" in rel.lower():
            sorties.append(f"{rel}: fichier de teardown dans le thème")
            continue
        octets = f.read_bytes()
        source = empreintes.get(hashlib.sha256(octets).hexdigest())
        if source:
            sorties.append(f"{rel}: capture du concurrent ({source})")
        if f.suffix.lower() not in TEXTES_THEME:
            continue
        texte = octets.decode("utf-8", errors="replace")
        if "teardown/" in texte:
            sorties.append(f"{rel}: référence à teardown/")
        if suites_releve:
            reprise = next((x for x in _suites(_mots(texte)) if x in suites_releve), None)
            if reprise:
                sorties.append(f"{rel}: 8 mots repris du concurrent : « {' '.join(reprise)} »")
        mots = " " + " ".join(_mots(texte)) + " "
        for n in interdits:
            if (n.lower() in texte.lower()) if "." in n else (" " + " ".join(_mots(n)) + " " in mots):
                sorties.append(f"{rel}: nom ou domaine du concurrent ({n})")
    return sorties


# --- Contrôles (spec Sites v2, lot 4) : la partie mesurable du SHIP GATE sur une version, et la Perf de l'aperçu codé ---

PORTES_RAPPORT = ("halal", "brand", "cro", "seo")
PORTES_JUGEES = ("halal", "brand", "cro")
REGLES_HALAL = ("avis ou note chiffrée", "fausse rareté", "fausse urgence", "avis clients")
DELAI_MAX_J = 30
H1_MIN, H1_MAX = 10, 70
INTRO_MOTS = 20
FAUTES_MAX = 100
COMPOSANTS = ("MenuOuvert.dc.html", "TiroirPanier.dc.html")
CLES_FAUTE = ("id", "regle", "planche", "cible", "texte")
ID_JUGE = re.compile(r"^j\d{1,3}$")
CIBLE = re.compile(r"^body(?: > [a-z][a-z0-9-]*:nth-of-type\(\d{1,4}\))*$")  # = CIBLE de Cortex (src/lib/maquette/retravail.ts)
DELAI = re.compile(r"livr|exp[ée]di|d[ée]lai", re.I)
JOURS = re.compile(r"(\d{1,3})\s*(?:jours?|j)\b", re.I)
LCP_MAX_MS = 2500
POIDS_PRODUIT_MAX = 2 * 1024 * 1024


class Element:
    __slots__ = ("tag", "attrs", "chemin", "propre", "tout")

    def __init__(self, tag, attrs, chemin):
        self.tag, self.attrs, self.chemin, self.propre, self.tout = tag, attrs, chemin, [], []


class _Elements(HTMLParser):
    """Chaque élément du corps avec son chemin CSS, à la règle de cheminDe du cadre (body > tag:nth-of-type(rang)…)."""

    def __init__(self):
        super().__init__()
        self.liste, self._pile, self._racine, self._tete, self._saut = [], [], {}, 0, 0

    def handle_starttag(self, tag, attrs):
        if tag == "html":
            return
        if tag == "head":
            self._tete += 1
            return
        if tag == "body":
            self._racine = {}
            return
        if self._tete:
            return
        haut = self._pile[-1] if self._pile else None
        freres = haut[1] if haut else self._racine
        freres[tag] = freres.get(tag, 0) + 1
        el = Element(tag, dict(attrs), f"{haut[0].chemin if haut else 'body'} > {tag}:nth-of-type({freres[tag]})")
        self.liste.append(el)
        if tag in ("script", "style"):
            self._saut += 1
        if tag not in VIDES:
            self._pile.append((el, {}))

    def handle_endtag(self, tag):
        if tag == "head" and self._tete:
            self._tete -= 1
            return
        if tag in ("script", "style") and self._saut:
            self._saut -= 1
        if any(e.tag == tag for e, _ in self._pile):  # balise non fermée dedans : on dépile jusqu'à elle
            while self._pile and self._pile.pop()[0].tag != tag:
                pass

    def handle_data(self, data):
        if self._saut or self._tete or not self._pile:
            return
        self._pile[-1][0].propre.append(data)
        for e, _ in self._pile:
            e.tout.append(data)


def elements(html: str) -> list[Element]:
    p = _Elements()
    p.feed(html)
    return p.liste


def _un(t) -> str:
    return re.sub(r"\s+", " ", "".join(t)).strip()


def _mesures(nom: str, html: str) -> tuple[list[dict], list[dict]]:
    """Fautes mesurées d'une planche ordinateur : (halal, seo), sans id."""
    halal, seo = [], []
    faute = lambda regle, texte, cible: {"regle": regle, "planche": nom, "cible": cible, "texte": texte}  # noqa: E731
    els = elements(html)
    for e in els:
        t = _un(e.propre)
        if not t:
            continue
        cite = f"« {t[:200]} »"
        halal += [faute(r, cite, e.chemin) for r, motif in REGLES if r in REGLES_HALAL and re.search(motif, t, re.I)]
        if DELAI.search(t) and any(int(n) > DELAI_MAX_J for n in JOURS.findall(t)):
            halal.append(faute(f"délai de plus de {DELAI_MAX_J} jours", cite, e.chemin))
    if nom not in COMPOSANTS:
        h1 = [e for e in els if e.tag == "h1"]
        if len(h1) != 1:
            seo.append(faute("un seul H1", "Aucun H1" if not h1 else f"{len(h1)} H1", h1[1].chemin if len(h1) > 1 else None))
        for e in h1[:1]:
            n = len(_un(e.tout))
            if not H1_MIN <= n <= H1_MAX:
                seo.append(faute("longueur du H1", f"H1 de {n} caractères : de {H1_MIN} à {H1_MAX}", e.chemin))
    seo += [faute("alt", "Image sans texte alternatif", e.chemin) for e in els if e.tag == "img" and not (e.attrs.get("alt") or "").strip()]
    if nom == "Collection.dc.html" and not any(e.tag == "p" and len(re.findall(r"\w+", _un(e.tout))) >= INTRO_MOTS for e in els):
        seo.append(faute("intro de collection", f"Pas de texte d'introduction de {INTRO_MOTS} mots au moins", None))
    return halal, seo


def _faute_jugee(f, noms: set) -> str | None:
    if not isinstance(f, dict) or sorted(f) != sorted(CLES_FAUTE):
        return f"clés attendues {', '.join(CLES_FAUTE)}"
    if not isinstance(f["id"], str) or not ID_JUGE.match(f["id"]):
        return f"id « {f['id']} » : j1, j2… pour une faute jugée"
    if not isinstance(f["regle"], str) or not 1 <= len(f["regle"].strip()) <= 80 or len(f["regle"]) > 80:
        return f"{f['id']} : regle de 1 à 80 caractères"
    if f["planche"] not in noms:
        return f"{f['id']} : planche « {f['planche']} » absente de la version"
    if f["cible"] is not None and (not isinstance(f["cible"], str) or len(f["cible"]) > 500 or not CIBLE.match(f["cible"])):
        return f"{f['id']} : cible hors motif (body > tag:nth-of-type(n)…) ou null"
    if not isinstance(f["texte"], str) or not f["texte"].strip() or len(f["texte"]) > 300:
        return f"{f['id']} : texte de 1 à 300 caractères"
    return None


def controler(dossier: Path) -> tuple[dict, list[str]]:
    """controles.json d'une version : fautes mesurées m1… recalculées, fautes jugées j1… et « fait » des portes jugées gardés."""
    dossier = Path(dossier)
    v = re.fullmatch(r"v(\d+)", dossier.name)
    if not v:
        return {}, ["controles.json: dossier v<N> attendu"]
    try:
        lire_canvas(dossier)
    except ValueError:
        return {}, ["canvas.json: illisible"]
    noms = {f for f, _ in planches(dossier) if NOM_PLANCHE.match(f) and (dossier / f).is_file()}
    mesurees = {"halal": [], "brand": [], "cro": [], "seo": []}
    for f, _ in planches(dossier):
        if f in noms and not f.endswith("Mobile.dc.html"):
            h, s = _mesures(f, (dossier / f).read_text(encoding="utf-8"))
            mesurees["halal"] += h
            mesurees["seo"] += s
    ancien = {}
    if (dossier / "controles.json").exists():
        try:
            ancien = json.loads((dossier / "controles.json").read_text(encoding="utf-8"))
            if not isinstance(ancien, dict) or not isinstance(ancien.get("portes", {}), dict):
                raise ValueError
        except (ValueError, OSError):
            return {}, ["controles.json: illisible"]
    refus, portes = [], {}
    for porte in PORTES_RAPPORT:
        avant = ancien.get("portes", {}).get(porte) or {}
        if not isinstance(avant, dict) or not isinstance(avant.get("fautes", []), list):
            refus.append(f"controles.json: {porte} illisible")
            continue
        juges, vus = [], set()
        for f in avant.get("fautes", []):
            if isinstance(f, dict) and isinstance(f.get("id"), str) and re.fullmatch(r"m\d+", f["id"]):
                continue  # mesurée : recalculée
            err = _faute_jugee(f, noms)
            if not err and f["id"] in vus:
                err = f"{f['id']} en double"
            if err:
                refus.append(f"controles.json: {porte} : {err}")
            else:
                vus.add(f["id"])
                juges.append(f)
        fautes = [{"id": f"m{i}", **f} for i, f in enumerate(mesurees[porte], 1)] + juges
        if len(fautes) > FAUTES_MAX:
            refus.append(f"controles.json: {porte} : plus de {FAUTES_MAX} fautes")
        fait = True if porte == "seo" else avant.get("fait") is True
        portes[porte] = {"fait": fait, "fautes": [{k: f[k] for k in CLES_FAUTE} for f in fautes]}
    return ({"version": int(v.group(1)), "portes": portes} if not refus else {}), refus


def _lighthouse(p: Path):
    try:
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        a = d["audits"]
        erreurs = ((a["errors-in-console"] or {}).get("details") or {}).get("items") or []
        return str(d.get("finalDisplayedUrl") or d.get("finalUrl") or ""), float(a["largest-contentful-paint"]["numericValue"]), float(a["total-byte-weight"]["numericValue"]), len(erreurs)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def _virgule(x: float) -> str:
    return f"{x:.1f}".replace(".", ",")


def perf(accueil: Path, produit: Path, apercu: str) -> dict:
    """perf.json de l'aperçu codé, depuis deux rapports Lighthouse mobile ; a_mesurer dit pourquoi rien n'est mesuré."""
    from urllib.parse import urlparse
    rapports = {"accueil": _lighthouse(accueil), "produit": _lighthouse(produit)}
    for page, r in rapports.items():
        if r is None:
            return {"apercu": apercu, "a_mesurer": f"rapport Lighthouse illisible ({page})", "fautes": []}
    if any(urlparse(r[0]).path.startswith("/password") for r in rapports.values()):
        return {"apercu": apercu, "a_mesurer": "l'aperçu s'ouvre sur la page de mot de passe", "fautes": []}
    planche = {"accueil": "Accueil.dc.html", "produit": "Produit.dc.html"}
    f = lambda i, regle, page, texte: {"id": i, "regle": regle, "planche": planche[page], "cible": None, "texte": texte}  # noqa: E731
    fautes = [f(f"{p}-lcp", "LCP", p, f"LCP de {_virgule(r[1] / 1000)} s sur l'aperçu téléphone : 2,5 s au plus.") for p, r in rapports.items() if r[1] >= LCP_MAX_MS]
    if rapports["produit"][2] > POIDS_PRODUIT_MAX:
        fautes.append(f("produit-poids", "poids", "produit", f"Page produit de {_virgule(rapports['produit'][2] / 1024 / 1024)} Mo : 2 Mo au plus."))
    fautes += [f(f"{p}-console", "console", p, f"{r[3]} erreur{'s' if r[3] > 1 else ''} dans la console.") for p, r in rapports.items() if r[3]]
    return {"apercu": apercu, "a_mesurer": None, "fautes": fautes}


def _port_libre() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


HAUTEUR_MAX = 16000


def _hauteur(chrome) -> int:
    return int(chrome.js("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)"))


def _webp(chrome, largeur: int, h: int, qualite: int) -> bytes:
    chrome.emulate(largeur, h, dpr=1, mobile=False)
    r = chrome.cmd("Page.captureScreenshot", format="webp", quality=qualite,
                   captureBeyondViewport=True, clip=dict(x=0, y=0, width=largeur, height=h, scale=1))
    return base64.b64decode(r["data"])


def _attendre_rendu(chrome) -> None:
    taille, stable = -1, 0
    for _ in range(40):  # jusqu'à ~10 s : on attend que le rendu client se stabilise
        t = chrome.js("document.body.innerText.length") or 0
        stable = stable + 1 if t == taille and t > 0 else 0
        taille = t
        if stable >= 3:
            break
        time.sleep(0.25)


SITE_LARGEUR, SITE_HAUTEUR = 1440, 900
SITE_MAX_OCTETS = 1024 * 1024
PORT_RELAIS = 9444
# Bandeau de cookies Shopify (Customer Privacy) masqué, jamais accepté : Clarity ne compte pas la visite.
MASQUER_BANDEAU = """document.querySelectorAll('[id^="shopify-pc__"]').forEach(e => e.style.setProperty('display', 'none', 'important')); scrollTo(0, 0);"""
_HOTE = re.compile(r"^[a-z0-9.-]+$")


def url_site(url: str) -> str | None:
    """L'accueil https d'un domaine (« https://<hôte>/ »), sinon None : aucun chemin, aucun autre schéma, rien à échapper."""
    u = url.strip().lower()
    if not u.startswith("https://"):
        return None
    hote = u[len("https://"):].removesuffix("/")
    return f"https://{hote}/" if _HOTE.fullmatch(hote) else None


def est_mot_de_passe(chemin: str) -> bool:
    return chemin.rstrip("/") == "/password"


def capturer_site(url: str, sortie: Path, port: int = PORT_RELAIS) -> int:
    """Le haut de l'accueil vu sur ordinateur, pris dans le Chrome du relais (session admin Shopify) ; code de sortie."""
    from cdp_headless import Chrome

    sortie.unlink(missing_ok=True)  # jamais une image périmée
    propre = url_site(url)
    if propre is None:
        print("URL refusée : https seulement.")
        return 2
    try:
        chrome = Chrome.attacher(port)
    except ConnectionError:
        print(f"Chrome du relais absent sur le port {port}.")
        return 4
    try:
        chrome.emulate(SITE_LARGEUR, SITE_HAUTEUR, dpr=1, mobile=False)
        nav = chrome.goto(propre, wait=1.0) or {}
        _attendre_rendu(chrome)
        if est_mot_de_passe(chrome.js("location.pathname") or ""):
            print("Page de mot de passe : tape le mot de passe du store dans ce Chrome, puis relance.")
            return 3
        # jamais l'image d'une page d'erreur : domaine introuvable, store fermé, réseau coupé
        statut = chrome.js("performance.getEntriesByType('navigation')[0]?.responseStatus || 0") or 0
        erreur = nav.get("errorText") or ("page d'erreur de Chrome" if chrome.js("location.protocol") == "chrome-error:" else f"HTTP {statut}" if statut >= 400 else None)
        if erreur:
            print(f"Site injoignable : {erreur}.")
            return 6
        chrome.js(MASQUER_BANDEAU)
        for q in (80, 70, 60, 50):
            data = _webp(chrome, SITE_LARGEUR, SITE_HAUTEUR, q)
            if len(data) <= SITE_MAX_OCTETS:
                sortie.parent.mkdir(parents=True, exist_ok=True)
                sortie.write_bytes(data)
                print(f"{sortie.name} : {SITE_LARGEUR}×{SITE_HAUTEUR}, {len(data) // 1024} Ko")
                return 0
        print("Image trop lourde : plus de 1 Mo même en qualité 50.")
        return 5
    finally:
        chrome.close()


def capturer(dossier: Path, sortie: Path, variantes: str | None = None) -> tuple[list[str], list[str]]:
    from cdp_headless import Chrome

    statiques = [l for l in verifier(dossier, variantes=variantes) if not l.endswith(("page absente", "planche absente"))]
    if statiques:  # aucune capture tant que les sources ont des fautes
        return [], statiques
    support = Path(dossier) / "support.js"
    if not support.exists():
        if not RUNTIME.exists():
            raise FileNotFoundError(f"support.js introuvable et {RUNTIME} absent : récupérer dc-runtime.js (voir la recette)")
        shutil.copy(RUNTIME, support)
    sortie.mkdir(parents=True, exist_ok=True)
    manques, rendues = [], []
    serveur = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(_Silencieux, directory=str(dossier)))
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{serveur.server_address[1]}"
    profil = tempfile.mkdtemp(prefix="maquette-chrome-")
    chrome = None
    try:
        chrome = Chrome(port=_port_libre(), profile=profil)
        for fichier, largeur, nom in cibles_capture(dossier):
                chemin = Path(dossier) / fichier
                chemin = chemin if chemin.is_file() else None
                court = nom.removesuffix(".webp")
                (sortie / nom).unlink(missing_ok=True)  # jamais de capture périmée
                if chemin is None:
                    manques.append(nom)
                    continue
                chrome.emulate(largeur, 900, dpr=1, mobile=False)
                chrome.goto(f"{base}/{chemin.name}", wait=1.0)
                _attendre_rendu(chrome)
                texte = chrome.js("document.body.innerText") or ""
                fautes_page = fautes_rendu(court, texte)
                if not texte.strip():
                    fautes_page.append(f"{court}: texte rendu vide")
                for src in chrome.js("[...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src)") or []:
                    fautes_page.append(f"{court}: image non chargée {src}")
                h = _hauteur(chrome)
                if h > HAUTEUR_MAX:
                    fautes_page.append(f"{court}: page trop haute ({h} px)")
                rendues += fautes_page
                if fautes_page:
                    manques.append(nom)
                    continue
                for q in (80, 60):
                    data = _webp(chrome, largeur, h, q)
                    if len(data) <= MAX_OCTETS:
                        (sortie / nom).write_bytes(data)
                        break
                else:
                    manques.append(nom)
    finally:
        if chrome is not None:
            chrome.close()
        serveur.shutdown()
        shutil.rmtree(profil, ignore_errors=True)
    return manques, rendues


class _Silencieux(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verifier")
    v.add_argument("dossier", type=Path)
    v.add_argument("--calque", type=Path, help="dossier du relevé teardown/<domaine>/<date>/ : contrôles de copie du calque")
    v.add_argument("--variantes", help="id de la section : toile des variantes A, B et C de cette section")
    t = sub.add_parser("verifier-theme")
    t.add_argument("theme", type=Path)
    t.add_argument("--calque", type=Path, help="dossier du relevé teardown/<domaine>/<date>/")
    r = sub.add_parser("verifier-releve")
    r.add_argument("dossier", type=Path, help="dossier du relevé Niches/<niche>/teardown/<domaine>/<date>/")
    k = sub.add_parser("controler")
    k.add_argument("dossier", type=Path, help="version Niches/<niche>/maquette/v<N>/ : écrit controles.json")
    pf = sub.add_parser("perf")
    pf.add_argument("--accueil", type=Path, required=True, help="rapport Lighthouse JSON de l'accueil de l'aperçu")
    pf.add_argument("--produit", type=Path, required=True, help="rapport Lighthouse JSON d'une page produit de l'aperçu")
    pf.add_argument("--apercu", required=True)
    pf.add_argument("--sortie", type=Path, required=True)
    cs = sub.add_parser("capturer-site", help="le haut de l'accueil d'un store, pris dans le Chrome du relais")
    cs.add_argument("url")
    cs.add_argument("--port", type=int, default=PORT_RELAIS)
    cs.add_argument("--sortie", type=Path, required=True)
    c = sub.add_parser("capturer")
    c.add_argument("dossier", type=Path)
    c.add_argument("--sortie", type=Path, required=True)
    c.add_argument("--variantes", help="id de la section : toile des variantes A, B et C de cette section")
    a = ap.parse_args(argv)
    if a.cmd == "capturer-site":
        return capturer_site(a.url, a.sortie, a.port)
    if a.cmd == "controler":
        rapport, refus = controler(a.dossier)
        if refus:
            print("\n".join(refus))
            return 1
        (a.dossier / "controles.json").write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"controles.json : {sum(len(p['fautes']) for p in rapport['portes'].values())} fautes")
        return 0
    if a.cmd == "perf":
        a.sortie.parent.mkdir(parents=True, exist_ok=True)
        a.sortie.write_text(json.dumps(perf(a.accueil, a.produit, a.apercu), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0
    if a.cmd == "verifier":
        lignes = verifier(a.dossier, a.calque, a.variantes)
    elif a.cmd == "verifier-releve":
        lignes = verifier_releve(a.dossier)
    elif a.cmd == "verifier-theme":
        lignes = verifier_theme(a.theme, a.calque)
    else:
        try:
            manques, rendues = capturer(a.dossier, a.sortie, a.variantes)
            lignes = rendues + [f"manque: {n}" for n in manques]
        except FileNotFoundError as e:
            print(e)
            return 1
    print("\n".join(lignes))
    return 1 if lignes else 0


if __name__ == "__main__":
    sys.exit(main())
