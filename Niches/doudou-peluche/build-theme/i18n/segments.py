"""Découpe un HTML en segments à traduire et le recompose depuis une mémoire de traduction.

Un segment = le texte d'un bloc avec ses balises en ligne (<strong>, <a>…) : la phrase reste entière,
le traducteur garde les balises. Les attributs alt et title des balises de bloc sont des segments à part.
Un texte sans balise est un seul segment."""
import re

_JETON = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)", re.S | re.I)
_EN_LIGNE = {"a", "b", "strong", "em", "i", "u", "span", "small", "sup", "sub", "br", "mark", "s", "abbr", "code"}
_ATTR = re.compile(r'\b(alt|title)="([^"]*)"')
_LETTRE = re.compile(r"[A-Za-zÀ-ÿ]")


class SegmentManquant(KeyError):
    pass


def _nom(balise):
    m = re.match(r"<\s*/?\s*([a-zA-Z0-9]+)", balise)
    return m.group(1).lower() if m else ""


def _a_du_texte(s):
    return bool(_LETTRE.search(re.sub(r"<[^>]+>", "", s)))


def _parcours(html, f):
    """Recompose html en passant chaque segment par f ; les blancs autour d'un segment sont conservés."""
    def morceau(brut):
        coeur = brut.strip()
        if not _a_du_texte(coeur):
            return brut
        debut = brut[:len(brut) - len(brut.lstrip())]
        fin = brut[len(brut.rstrip()):]
        return debut + f(coeur) + fin

    if "<" not in html:
        return morceau(html)
    sortie, suite = [], []

    def vider():
        if suite:
            sortie.append(morceau("".join(suite)))
            suite.clear()

    for jeton in _JETON.split(html):
        if not jeton:
            continue
        if _JETON.fullmatch(jeton):
            if _nom(jeton) in _EN_LIGNE:
                suite.append(jeton)
                continue
            vider()
            if jeton.lower().startswith(("<script", "<style", "<!--")):
                sortie.append(jeton)
            else:
                sortie.append(_ATTR.sub(lambda m: f'{m.group(1)}="{f(m.group(2)) if _a_du_texte(m.group(2)) else m.group(2)}"', jeton))
        else:
            suite.append(jeton)
    vider()
    return "".join(sortie)


def segmenter(html):
    vus = []
    _parcours(html, lambda s: vus.append(s) or s)
    return list(dict.fromkeys(vus))


def recomposer(html, memoire):
    def trad(s):
        if s not in memoire:
            raise SegmentManquant(s)
        return memoire[s]
    return _parcours(html, trad)
