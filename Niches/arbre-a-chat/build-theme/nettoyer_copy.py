# -*- coding: utf-8 -*-
"""Nettoyage de la copy publique, decide par Raji le 2026-09-02.

Deux gestes, appliques partout ou la copy sort (maquettes, metachamps,
descriptions, fiche du Massif) :

  1. les phrases de la famille « pas encore verifie / des qu'on mesure /
     nous ne l'annoncerons pas » sont retirees. Le fait verifiable qui les
     precede reste (« annonce par le fabricant », « non publie »).
  2. tous les asterisques tombent : leur legende n'existe plus depuis le
     31/08, une etoile qui ne renvoie a rien est du bruit.

L'encart livraison (« des qu'il est constate sur une commande reelle »)
est GARDE sur decision de Raji : promesse de methode, pas aveu.

Les annotations de canvas ne passent PAS par ici : ce sont des notes de
gate internes, pas de la copy publique.

Garde-fou du 2026-09-10 : `nettoyer` refuse tout texte qui ressemble a du
code. Passe a la main sur `sections/ch-fiche.liquid`, le retrait des etoiles
avait transforme deux `/* ... */` en `/ ... /` (le navigateur avale alors la
regle CSS qui suit), mange un selecteur universel `*` et deux `*=` de
selecteurs d'attribut. Resultat live : barre d'achat jamais fixee sur le
Massif, case du bump invisible, CTA cache sous le bandeau cookies.
"""
import re

# Un texte qui contient l'un de ces marqueurs est du code, pas de la copy.
_MARQUEURS_CODE = ("<style", "<script", "/*", "*/", "{%", "{{")

_MORTES = [
    # « ..., pas encore verifiees par nous sur piece. » : la clause tombe
    re.compile(r",?\s*pas encore v[ée]rifi[ée]?e?s? par nous(?: sur pi[èe]ce)?"),
    # phrases entieres qui promettent une mesure future ou refusent un chiffre
    re.compile(r"\s*(?:Les cotes[^.]*|Elles)\s+arrivent ici d[èe]s qu'on les mesure sur pi[èe]ce\s*\.?"),
    re.compile(r"\s*Nous ne (?:les|l')avons pas (?:encore )?mesur[ée]e?s?[^.]*\."),
    re.compile(r",?\s*et nous ne l'avons pas mesur[ée]e"),
    re.compile(r"\s*Nous ne l'annoncerons pas (?:avant|tant)[^.]*\.\s*"),
    re.compile(r"\s*Nous n'annoncerons[^.]*\."),
    re.compile(r"\s*Aucun d[ée]lai chiffr[ée][^.]*\."),
    re.compile(r"\s*d[èe]s que nous aurons l'article en main"),
    re.compile(r",?\s*[àa] reconfirmer"),
]

# les questions de FAQ dont la reponse ETAIT le refus : elles sautent
FAQ_MORTES = {
    "Quel poids de chat supporte-t-il ?",
    "Il tient combien de temps à monter ?",
}


def nettoyer(t):
    """Rend le texte public sans etoiles ni aveux de non-verification."""
    if not isinstance(t, str):
        return t
    if any(m in t for m in _MARQUEURS_CODE):
        raise ValueError(
            "nettoyer() a recu du code, pas de la copy : le retrait des etoiles "
            "casserait /* */, un selecteur * ou un *=. Ne passer que des chaines de contenu.")
    for m in _MORTES:
        t = m.sub("", t)
    t = t.replace("*", "")
    t = re.sub(r"\s+([.,])", r"\1", t)  # jamais ?!:; la typo francaise garde son espace
    t = re.sub(r"\.\.+", ".", t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    t = re.sub(r"\s+»", " »", t)
    return t.strip()


def nettoyer_bande(b):
    """Nettoie une bande de spec en place, structures comprises."""
    for k in ("kicker", "titre", "chapo", "note"):
        if k in b:
            b[k] = nettoyer(b[k])
    if "colonnes" in b:
        b["colonnes"] = [(nettoyer(a), nettoyer(c)) for a, c in b["colonnes"]]
    if "specs" in b:
        b["specs"] = [(nettoyer(a), nettoyer(c)) for a, c in b["specs"]]
    if "paras" in b:
        b["paras"] = [nettoyer(x) for x in b["paras"]]
    if "questions" in b:
        b["questions"] = [(nettoyer(q), nettoyer(r)) for q, r in b["questions"]
                          if q.strip() not in FAQ_MORTES]
    if b.get("note") == "":
        del b["note"]
    return b


def nettoyer_spec(s):
    """Nettoie une spec de maquette entiere, en place. Le canvas est intact."""
    s["bullets"] = [(nettoyer(g), nettoyer(su)) for g, su in s["bullets"]]
    s["bullets_mob"] = [(nettoyer(g), nettoyer(su)) for g, su in s["bullets_mob"]]
    s["carton"] = [(nettoyer(a), nettoyer(b_), c) for a, b_, c in s["carton"]]
    s["garantie"] = (nettoyer(s["garantie"][0]), nettoyer(s["garantie"][1]))
    s["bump"] = tuple(nettoyer(x) for x in s["bump"])
    if s.get("source_prix"):
        s["source_prix"] = nettoyer(s["source_prix"])
    s["bandes"] = [nettoyer_bande(dict(b)) for b in s["bandes"]]
    return s
