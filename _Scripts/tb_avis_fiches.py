"""Avis du modèle en bas de chaque fiche du store tabouret de bar : metafield JSON `tbar.avis`.

Raji (2026-11-27) : « mets les avis aussi en bas pour chaque produit, les avis des produits, produit par
produit, tout en bas », présentés comme la section avis de Tildane. Design :
`docs/superpowers/specs/2026-11-27-tabouret-avis-par-produit-design.md`.

Source : `Niches/tabouret-de-bar/refs/temu-<id>/avis.json` du modèle de la fiche (les copies partagent le
`temu` de leur original). Avis retenus : 4-5 étoiles avec texte, sans mention de la plateforme ni d'une autre
couleur que celle de la fiche, 30 au plus. Français d'origine mot pour mot, les autres traduits une fois pour
toutes dans `Niches/tabouret-de-bar/avis-fiches/traductions.json` (clé = id de l'avis).

Valeur du metafield : {"repartition": {"5": 83, ...}, "avis": [{"e": 5, "t": "texte", "n": "Mariam H."}]}
"""
from __future__ import annotations

import re
import unicodedata
from typing import Callable

MAXI = 30


def _plat(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def _mots(s: str) -> list[str]:
    return re.findall(r"[a-zß]+", _plat(s))


def nom_affiche(nom: str) -> str:
    nom = (nom or "").strip()
    if not nom:
        return "Client"
    if "*" in nom:
        return nom
    parties = nom.split()
    if len(parties) >= 2 and parties[1][:1].isalpha():
        return f"{parties[0]} {parties[1][0].upper()}."
    return nom


_LANGUES = {
    "fr": {"tres", "bien", "qualite", "tabouret", "tabourets", "montage", "facile", "conforme", "je", "sont", "est",
           "avec", "pour", "les", "des", "une", "joli", "jolis", "jolie", "parfait", "parfaits", "bon", "bonne", "et",
           "du", "au", "sur", "pas", "mais", "tres", "beau", "beaux", "rapide", "solide", "chaises", "recommande"},
    "es": {"muy", "bueno", "buena", "calidad", "taburete", "taburetes", "montaje", "facil", "perfecto", "los", "las",
           "con", "para", "es", "y", "el", "son", "pero", "todo", "precio", "comodo", "comodos", "bonito", "bonitos"},
    "de": {"sehr", "gut", "und", "die", "der", "das", "ist", "nicht", "schon", "leicht", "qualitat", "hocker", "ich",
           "sie", "mit", "zu", "auch", "aufbau", "bequem", "toll", "preis"},
    "en": {"very", "good", "the", "and", "is", "with", "they", "stools", "chairs", "great", "nice", "easy"},
    "it": {"molto", "bello", "belli", "sono", "buona", "qualita", "sgabelli", "ottimo", "ottima", "comodi"},
}


def est_francais(texte: str) -> bool:
    mots = _mots(texte)
    score = {lg: sum(1 for m in mots if m in v) for lg, v in _LANGUES.items()}
    fr = score.pop("fr")
    return fr >= 1 and fr > max(score.values())


_COULEURS = {
    "noir": "noir noire noirs noires negro negra negros negras schwarz schwarze schwarzen schwarzer black nero nera",
    "blanc": "blanc blanche blancs blanches blanco blanca blancos blancas weiss weiß weisse weiße weissen weißen white bianco bianca",
    "gris": "gris grise grises grau graue grauen grauer grey gray grigio grigia",
    "beige": "beige beiges",
    "vert": "vert verte verts vertes verde verdes grun grune grunen gruner green",
    "bleu": "bleu bleue bleus bleues azul azules blau blaue blauen blue blu",
    "rouge": "rouge rouges rojo roja rojos rojas rot rote roten roter red rosso rossa",
    "marron": "marron marrons brun brune bruns brunes braun braune braunen brown marrone",
    "rose": "rose roses rosa pink",
    "jaune": "jaune jaunes amarillo amarilla gelb gelbe yellow giallo",
    "orange": "orange oranges naranja arancione",
    "creme": "creme cremes crema cream",
    "bordeaux": "bordeaux burdeos",
    "dore": "dore doree dores dorees dorado dorada gold golden",
}
_MOT_COULEUR = {m: fam for fam, mots in _COULEURS.items() for m in mots.split()}

_INTERDITS = re.compile(r"\b(temu|aliexpress|ali express|amazon|shein|vendeur|vendeuse|vendedor|vendedora|verkaufer|"
                        r"seller|venditore|plateforme|plataforma|plattform|platform)\b")


def familles_couleur(texte: str) -> set[str]:
    return {_MOT_COULEUR[m] for m in _mots(texte) if m in _MOT_COULEUR}


def ecarte(texte: str, couleur_fiche: str) -> bool:
    if _INTERDITS.search(_plat(texte)):
        return True
    return bool(familles_couleur(texte) - familles_couleur(couleur_fiche or ""))


def repartition(avis: list[dict]) -> dict[str, int]:
    total = len(avis)
    out = {}
    for e in (5, 4, 3, 2, 1):
        n = sum(1 for a in avis if int(a.get("score") or 0) == e)
        out[str(e)] = int(n * 100 / total + 0.5) if total else 0
    return out


def selection(avis: list[dict], couleur_fiche: str, maxi: int = MAXI) -> list[dict]:
    fiche = familles_couleur(couleur_fiche or "")
    gardes = [a for a in avis if int(a.get("score") or 0) >= 4 and (a.get("texte") or "").strip()
              and not ecarte(a["texte"], couleur_fiche)]

    def cle(a: dict) -> tuple:
        meme = bool(familles_couleur(a.get("variante") or "") & fiche)
        return (not est_francais(a["texte"]), not meme, -min(len(a["texte"].strip()), 400))

    return sorted(gardes, key=cle)[:maxi]


def _propre(texte: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", texte.strip())


def valeur_metafield(fiche: dict, donnees: dict | None, traductions: dict[str, str]) -> dict | None:
    if not donnees or not donnees.get("avis"):
        return None
    cartes = []
    for a in selection(donnees["avis"], fiche.get("couleur", "")):
        t = a["texte"] if est_francais(a["texte"]) else traductions.get(str(a["id"]))
        if t and t.strip():
            cartes.append({"e": int(a["score"]), "t": _propre(t), "n": nom_affiche(a.get("nom", ""))})
    if not cartes:
        return None
    return {"repartition": repartition(donnees["avis"]), "avis": cartes}


def a_traduire(fiches: list[dict], charger: Callable[[str], dict | None], traductions: dict) -> dict[str, str]:
    out = {}
    for f in fiches:
        d = charger(str(f.get("temu", "")))
        if not d:
            continue
        for a in selection(d.get("avis") or [], f.get("couleur", "")):
            i = str(a["id"])
            if not est_francais(a["texte"]) and i not in traductions:
                out[i] = a["texte"].strip()
    return out
