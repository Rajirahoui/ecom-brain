"""Avis du modèle en bas de chaque fiche du store tabouret de bar : metafield JSON `tbar.avis`.

Raji (2026-11-27) : « mets les avis aussi en bas pour chaque produit, les avis des produits, produit par
produit, tout en bas », présentés comme la section avis de Tildane. Design :
`docs/superpowers/specs/2026-11-27-tabouret-avis-par-produit-design.md`.

Source : `Niches/tabouret-de-bar/refs/temu-<id>/avis.json` du modèle de la fiche (les copies partagent le
`temu` de leur original). Avis retenus : 4-5 étoiles avec texte, sans mention de la plateforme ni d'une autre
couleur que celle de la fiche, 30 au plus. Français d'origine mot pour mot, les autres traduits une fois pour
toutes dans `Niches/tabouret-de-bar/avis-fiches/traductions.json` (clé = id de l'avis).

    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python3 -I _Scripts/tb_avis_fiches.py                 # bilan + a-traduire.json
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python3 -I _Scripts/tb_avis_fiches.py --fusionner lot.json...
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python3 -I _Scripts/tb_avis_fiches.py --verdicts lot.json...  # {id: ok|exclu}
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python3 -I _Scripts/tb_avis_fiches.py --push          # metafieldsSet

Verdicts (`avis-fiches/verdicts.json`) : chaque avis affiché est relu une fois. « ok » = 100 % positif ; « exclu » = réserve,
défaut, conseil d'usage inquiétant, comparaison de prix ou de site. --push refuse tant qu'un avis affiché n'a pas de verdict.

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
    if not nom or _INTERDITS.search(_plat(nom)):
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
    "it": {"molto", "bello", "belli", "bella", "sono", "buona", "qualita", "sgabelli", "ottimo", "ottima",
           "comodi", "comoda", "comode", "comodissimi", "comodissime", "da", "montare", "bellissima", "bellissime",
           "bellissimi", "bellissimo", "robusta", "robusti", "robuste", "consiglio", "perfetti", "perfette", "sedie"},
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

_INTERDITS = re.compile(r"\b(temu|temo|timo|aliexpress|ali express|amazon|shein|vendeur|vendeuse|vendedor|vendedora|"
                        r"verkaufer\w*|seller|vendor|venditor\w*|sprzedaj\w*|sprzedawc\w*|продав\w*|fornecedor\w*|"
                        r"fournisseur\w*|proveedor\w*|lieferant\w*|plateforme|plataforma|plattform|platform)\b")


# Casse, défaut, retour, regret : un avis 4-5 étoiles qui en parle reste hors de la fiche (Tildane : 100 % positifs).
_NEGATIFS = re.compile(r"\b(cass[eé]e?s?|fissur\w*|abim\w*|endommag\w*|ray[eé]e?s?|manqu\w*|defaut\w*|defectu\w*|"
                       r"bancal\w*|branlant\w*|explos\w*|retourn\w*|rembours\w*|dommage|malheureusement|decu\w*|"
                       r"agrietad\w*|roto|rota|rotos|rotas|danad\w*|defect\w*|devolver|devolucion|cojea\w*|lastima|"
                       r"lamentablemente|kaputt|beschadigt|defekt|wackel\w*|leider|schade|zuruck\w*|fehlt|fehlen|"
                       r"rott[oaie]|danneggiat\w*|difett\w*|dondol\w*|traball\w*|peccato|purtroppo|orribil\w*|"
                       r"broken|damaged|cracked|missing|wobbl\w*|unfortunately|refund\w*|horrible|schrecklich|lamentable|"
                       r"miserabl\w*|hin und her|par contre|en revanche|bemol|seul hic|petit hic|allerdings|sin embargo|"
                       r"lo unico|tuttavia|unico difetto|however|only downside|dpd|dhl|ups|gls|hermes|colissimo|chronopost|correos|seur|brt|inpost)\b")


# Ce que la fiche ne peut pas reprendre à son compte : un prix payé ailleurs, l'origine, un délai chiffré
# (la boutique annonce le sien), un défaut qui apparaît à l'usage.
_HORS_FICHE = re.compile(r"\d+\s*(€|eur|zl|lei|\$|chf|kc)|\b(euros?|dollars?|chin\w*|made in|"
                         r"\d+\s*(jours?|j|dias?|tage?n?|giorni|days?|semaines?|wochen?|semanas?|settimane?|weeks?)|"
                         r"(une|un|deux|trois|1|2|3|meme|cette) semaines?|non respect\w*|pas respect\w*|perd\w*)\b")


def familles_couleur(texte: str) -> set[str]:
    return {_MOT_COULEUR[m] for m in _mots(texte) if m in _MOT_COULEUR}


def ecarte(texte: str, couleur_fiche: str) -> bool:
    plat = _plat(texte)
    if _INTERDITS.search(plat) or _NEGATIFS.search(plat) or _HORS_FICHE.search(plat):
        return True
    return bool(familles_couleur(texte) - familles_couleur(couleur_fiche or ""))


def repartition(avis: list[dict]) -> dict[str, int]:
    total = len(avis)
    out = {}
    for e in (5, 4, 3, 2, 1):
        n = sum(1 for a in avis if int(a.get("score") or 0) == e)
        out[str(e)] = int(n * 100 / total + 0.5) if total else 0
    return out


def selection(avis: list[dict], couleur_fiche: str, maxi: int = MAXI, exclus=frozenset()) -> list[dict]:
    fiche = familles_couleur(couleur_fiche or "")
    gardes = [a for a in avis if int(a.get("score") or 0) >= 4 and (a.get("texte") or "").strip()
              and str(a.get("id")) not in exclus and not ecarte(a["texte"], couleur_fiche)]

    def cle(a: dict) -> tuple:
        meme = bool(familles_couleur(a.get("variante") or "") & fiche)
        return (not est_francais(a["texte"]), not meme, -min(len(a["texte"].strip()), 400))

    return sorted(gardes, key=cle)[:maxi]


def _propre(texte: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", texte.strip())


def _exclus(verdicts: dict | None) -> set[str]:
    return {i for i, v in (verdicts or {}).items() if v == "exclu"}


def _texte_fr(a: dict, traductions: dict[str, str], couleur_fiche: str) -> str | None:
    t = a["texte"] if est_francais(a["texte"]) else traductions.get(str(a["id"]))
    return _propre(t) if t and t.strip() and not ecarte(t, couleur_fiche) else None


def valeur_metafield(fiche: dict, donnees: dict | None, traductions: dict[str, str],
                     verdicts: dict[str, str] | None = None) -> dict | None:
    """verdicts : id -> "ok" | "exclu" (relecture au cas par cas : 100 % positif, sans réserve ni comparaison de prix)."""
    if not donnees or not donnees.get("avis"):
        return None
    cartes = []
    for a in selection(donnees["avis"], fiche.get("couleur", ""), exclus=_exclus(verdicts)):
        t = _texte_fr(a, traductions, fiche.get("couleur", ""))
        if t:
            cartes.append({"e": int(a["score"]), "t": t, "n": nom_affiche(a.get("nom", ""))})
    if not cartes:
        return None
    return {"repartition": repartition(donnees["avis"]), "avis": cartes}


def a_traduire(fiches: list[dict], charger: Callable[[str], dict | None], traductions: dict,
               verdicts: dict | None = None) -> dict[str, str]:
    out = {}
    for f in fiches:
        d = charger(str(f.get("temu", "")))
        if not d:
            continue
        for a in selection(d.get("avis") or [], f.get("couleur", ""), exclus=_exclus(verdicts)):
            i = str(a["id"])
            if not est_francais(a["texte"]) and i not in traductions:
                out[i] = a["texte"].strip()
    return out


def a_juger(fiches: list[dict], charger: Callable[[str], dict | None], traductions: dict,
            verdicts: dict) -> dict[str, str]:
    out = {}
    for f in fiches:
        d = charger(str(f.get("temu", "")))
        if not d:
            continue
        for a in selection(d.get("avis") or [], f.get("couleur", ""), exclus=_exclus(verdicts)):
            i = str(a["id"])
            t = _texte_fr(a, traductions, f.get("couleur", ""))
            if t and i not in verdicts:
                out[i] = t
    return out


def controle_traductions(traductions: dict[str, str], demandes: dict[str, str]) -> list[str]:
    erreurs = []
    for i, t in traductions.items():
        if i not in demandes:
            erreurs.append(f"{i} : id inconnu")
        elif not (t or "").strip():
            erreurs.append(f"{i} : traduction vide")
        elif _INTERDITS.search(_plat(t)):
            erreurs.append(f"{i} : mention interdite")
    return erreurs


# --- Ligne de commande -------------------------------------------------------------------------------------

def _chemins():
    from pathlib import Path
    racine = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar"
    return racine / "refs", racine / "avis-fiches"


def _charger(temu: str) -> dict | None:
    import json
    p = _chemins()[0] / f"temu-{temu}" / "avis.json"
    return json.loads(p.read_text(encoding="utf-8")) if temu and p.exists() else None


def _json(p, defaut):
    import json
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else defaut


def _ecrire(p, valeur) -> None:
    import json
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(valeur, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def _fiches_boutique() -> tuple[list[dict], dict[str, str]]:
    from tb_copies import toutes_les_fiches
    from tb_produit_du_jour import produits_shopify
    ids = {p["handle"]: p["id"] for p in produits_shopify()}
    return [f for f in toutes_les_fiches() if f.get("handle") in ids], ids


def main(argv: list[str]) -> int:
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    sys.stdout.reconfigure(encoding="utf-8")
    import shopify_admin as sa
    sa.assert_shop()
    dossier = _chemins()[1]
    trad_p, demande_p = dossier / "traductions.json", dossier / "a-traduire.json"
    verd_p, juger_p = dossier / "verdicts.json", dossier / "a-juger.json"
    traductions, verdicts = _json(trad_p, {}), _json(verd_p, {})
    fiches, ids = _fiches_boutique()
    if "--fusionner" in argv:
        demandes = _json(demande_p, {})
        for f in argv[argv.index("--fusionner") + 1:]:
            lot = _json(__import__("pathlib").Path(f), {})
            erreurs = controle_traductions(lot, demandes)
            if erreurs:
                print(f"{f} refusé :", *erreurs, sep="\n  ")
                return 1
            traductions.update({k: v.strip() for k, v in lot.items()})
        _ecrire(trad_p, dict(sorted(traductions.items())))
        print(f"{len(traductions)} traductions")
    if "--verdicts" in argv:
        demandes = _json(juger_p, {})
        for f in argv[argv.index("--verdicts") + 1:]:
            lot = _json(__import__("pathlib").Path(f), {})
            faux = [i for i, v in lot.items() if i not in demandes or v not in ("ok", "exclu")]
            if faux:
                print(f"{f} refusé (id inconnu ou verdict hors ok/exclu) :", *faux[:20])
                return 1
            verdicts.update(lot)
        _ecrire(verd_p, dict(sorted(verdicts.items())))
        print(f"{len(verdicts)} verdicts, dont {len(_exclus(verdicts))} exclus")
    restant = a_traduire(fiches, _charger, traductions, verdicts)
    _ecrire(demande_p, restant)
    juger = a_juger(fiches, _charger, traductions, verdicts)
    _ecrire(juger_p, juger)
    valeurs = {f["handle"]: valeur_metafield(f, _charger(str(f.get("temu", ""))), traductions, verdicts) for f in fiches}
    avec = {h: v for h, v in valeurs.items() if v}
    print(f"{len(fiches)} fiches dans la boutique, {len(avec)} avec avis, {len(restant)} avis à traduire, "
          f"{len(juger)} avis à juger")
    if "--push" not in argv:
        return 0
    if restant or juger:
        print("Traductions ou verdicts manquants : rien n'est envoyé.")
        return 1
    import json
    m = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors { field message } } }"""
    lot = [{"ownerId": ids[h], "namespace": "tbar", "key": "avis", "type": "json", "value": json.dumps(v, ensure_ascii=False)}
           for h, v in sorted(avec.items())]
    for i in range(0, len(lot), 24):
        err = sa.gql(m, {"m": lot[i:i + 24]})["metafieldsSet"]["userErrors"]
        if err:
            print(err)
            return 1
    sans = [{"ownerId": ids[h], "namespace": "tbar", "key": "avis"} for h, v in valeurs.items() if not v]
    d = """mutation($m:[MetafieldIdentifierInput!]!){ metafieldsDelete(metafields:$m){ userErrors { field message } } }"""
    for i in range(0, len(sans), 24):
        sa.gql(d, {"m": sans[i:i + 24]})
    print(f"poussé : {len(lot)} fiches avec avis ; {len(sans)} fiches sans avis nettoyées")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))
