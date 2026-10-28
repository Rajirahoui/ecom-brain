"""Passe SEO format Jotaro (plan du 28/10) : marquage, rendu HTML et rich text, gate avant écriture.

Marquage des blocs : ("h2"|"h3"|"p", texte) ou ("ul", [puces]).
Dans un texte : **mot-clé** -> <strong> (poids SEO), __caractéristique__ -> <b> (visuel seul),
[ancre](/collections/x) -> lien interne.

Les générateurs (fiches_*, trio_naissance, arborescence, catalogue) passent par description_fiche()
et seo_texte_collection() : le texte Jotaro gagne quand il existe, sinon leur texte d'origine.
"""
import html as _html
import json
import re

from seo_jotaro_collections import COLLECTIONS
from seo_jotaro_fiches import FICHES

_JETON = re.compile(r"\*\*(.+?)\*\*|__(.+?)__|\[(.+?)\]\((.+?)\)")


def _inline_html(t):
    out, i = [], 0
    for m in _JETON.finditer(t):
        out.append(_html.escape(t[i:m.start()], quote=False))
        if m.group(1):
            out.append(f"<strong>{_html.escape(m.group(1), quote=False)}</strong>")
        elif m.group(2):
            out.append(f"<b>{_html.escape(m.group(2), quote=False)}</b>")
        else:
            out.append(f'<a href="{m.group(4)}">{_html.escape(m.group(3), quote=False)}</a>')
        i = m.end()
    out.append(_html.escape(t[i:], quote=False))
    return "".join(out)


def html(blocs):
    out = []
    for genre, contenu in blocs:
        if genre == "ul":
            out.append("<ul>" + "".join(f"<li>{_inline_html(x)}</li>" for x in contenu) + "</ul>")
        else:
            out.append(f"<{genre}>{_inline_html(contenu)}</{genre}>")
    return "".join(out)


def _inline_rich(t):
    out, i = [], 0
    for m in _JETON.finditer(t):
        if m.start() > i:
            out.append({"type": "text", "value": t[i:m.start()]})
        if m.group(1) or m.group(2):
            out.append({"type": "text", "value": m.group(1) or m.group(2), "bold": True})
        else:
            out.append({"type": "link", "url": m.group(4), "children": [{"type": "text", "value": m.group(3)}]})
        i = m.end()
    if i < len(t):
        out.append({"type": "text", "value": t[i:]})
    return out


def rich(blocs):
    enfants = []
    for genre, contenu in blocs:
        if genre == "ul":
            enfants.append({"type": "list", "listType": "unordered", "children": [
                {"type": "list-item", "children": _inline_rich(x)} for x in contenu]})
        elif genre == "p":
            enfants.append({"type": "paragraph", "children": _inline_rich(contenu)})
        else:
            enfants.append({"type": "heading", "level": int(genre[1]), "children": _inline_rich(contenu)})
    return json.dumps({"type": "root", "children": enfants}, ensure_ascii=False)


def _nu(t):
    return _JETON.sub(lambda m: m.group(1) or m.group(2) or m.group(3), t)


def texte(blocs):
    return " ".join(" ".join(map(_nu, c)) if g == "ul" else _nu(c) for g, c in blocs)


def _communes(blocs, mini, maxi, n_strong):
    fautes = []
    mots = len(texte(blocs).split())
    if not mini <= mots <= maxi:
        fautes.append(f"{mots} mots, attendu {mini}-{maxi}")
    paras = " ".join(c for g, c in blocs if g == "p")
    strong = len(re.findall(r"\*\*(.+?)\*\*", paras))
    if not n_strong[0] <= strong <= n_strong[1]:
        fautes.append(f"{strong} strong dans les paragraphes, attendu {n_strong[0]}-{n_strong[1]}")
    if any(g in ("h2", "h3") and ("**" in c or "__" in c) for g, c in blocs):
        fautes.append("gras dans un titre")
    brut = json.dumps(blocs, ensure_ascii=False)
    if "—" in brut or "–" in brut:
        fautes.append("tiret cadratin ou demi-cadratin")
    return fautes


def _liens(blocs):
    return re.findall(r"\]\((/collections/[a-z0-9-]+)\)", json.dumps(blocs, ensure_ascii=False))


def gate_fiche(blocs, source, h1, mini=150, maxi=200):
    fautes = _communes(blocs, mini, maxi, (2, 4))
    nombres_source = set(re.findall(r"\d+(?:[.,]\d+)?", source))
    for n in sorted(set(re.findall(r"\d+(?:[.,]\d+)?", texte(blocs)))):
        if n not in nombres_source:
            fautes.append(f"chiffre absent : {n}")
    if not _liens(blocs):
        fautes.append("aucun lien vers une collection")
    h2 = [_nu(c) for g, c in blocs if g == "h2"]
    if len(h2) != 1:
        fautes.append(f"{len(h2)} H2, attendu 1")
    elif h2[0].strip().lower() == h1.strip().lower():
        fautes.append("H2 = H1")
    return fautes


def gate_meta(title, desc):
    fautes = []
    if len(title) > 70:
        fautes.append(f"title {len(title)} caractères, 70 au plus")
    if len(desc) > 155:
        fautes.append(f"meta {len(desc)} caractères, 155 au plus")
    premier = re.split(r"[\s,']", desc.strip(), 1)[0].lower()
    if not re.search(r"(er|ir|re)$", premier):
        fautes.append(f"meta sans infinitif en tête : {premier}")
    if "—" in title + desc or "–" in title + desc:
        fautes.append("tiret cadratin dans les metas")
    return fautes


def gate_collection(blocs, vues, mini=250, maxi=600):
    """vues : questions H3 déjà prises ailleurs sur le site (normalisées) ; complété au passage."""
    fautes = _communes(blocs, mini, maxi, (2, 4))
    h3 = [_nu(c) for g, c in blocs if g == "h3"]
    if not 3 <= len(h3) <= 4:
        fautes.append(f"{len(h3)} H3, attendu 3 ou 4")
    for q in h3:
        cle = q.strip().lower()
        if cle in vues:
            fautes.append(f"question déjà utilisée : {q}")
        vues.add(cle)
    if len(set(_liens(blocs))) < 2:
        fautes.append(f"{len(set(_liens(blocs)))} liens vers des collections, attendu 2 ou plus")
    return fautes


def description_fiche(handle, defaut):
    f = FICHES.get(handle)
    return html(f["blocs"]) if f else defaut


def seo_texte_collection(handle, defaut):
    c = COLLECTIONS.get(handle)
    return rich(c["blocs"]) if c else defaut


def seo(handle, title, desc):
    """Title et meta d'une fiche ou d'une collection : ceux de la passe Jotaro quand ils existent."""
    src = FICHES.get(handle) or COLLECTIONS.get(handle)
    return {"title": src.get("title") or title, "description": src["desc"]} if src else {"title": title, "description": desc}
