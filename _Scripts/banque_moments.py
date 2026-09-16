#!/usr/bin/env python3
"""Fabrique la banque de moments à partir des corpus bruts.

POURQUOI : le robot Instagram écrit une publication par jour. Il lui faut un
sujet, et ce sujet doit être une scène que le lecteur a vraiment vécue — le
gate HALAL interdit d'inventer une anecdote. Ce script transforme les corpus
Reddit en une liste de moments, chacun adossé à au moins un verbatim réel.

ENTRÉE  : raw/reddit-transport-chat-<date>/fils.json
          raw/reddit-vie-de-chat-<date>/fils.json
SORTIE  : Niches/le-sac-chat/moments.json   (lu par le robot)
          Niches/le-sac-chat/Banque de moments.md   (lu par un humain)

LANCER  : python3 _Scripts/banque_moments.py
"""

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "Niches" / "le-sac-chat"
SUBS_FR = {"chats", "france", "AskFrance", "Quebec"}
# 🔴 LEÇON DU 11-09-2026, PREMIÈRE BANQUE : r/france et r/AskFrance avaient été
# interrogés sur le chat, mais leurs commentaires les mieux notés parlent de
# Macron, de grèves et d'Airbnb. Un extrait n'entre QUE s'il vient d'un sub
# consacré au chat, ou d'un fil dont le titre nomme un chat.
SUBS_CHAT = {"chats", "cats", "CatAdvice", "CatTraining", "catcare", "AskVet"}
CHAT = re.compile(
    r"(?<!\w)(chats?|chatons?|chatte|f[ée]lin[es]?|matou|minou|cats?|kitten|kitty|"
    r"feline|maine ?coon)(?!\w)", re.I)

# Les familles de sujets, avec le poids éditorial mesuré sur le compte de
# référence (73 légendes de fond). Le transport ne pèse que 11 % : la banque
# doit refléter ça, sinon le compte redevient une vitrine.
FAMILLES = {
    "lien-et-calins": (28, r"purr|ronron|cuddl|c[aâ]lin|slow ?blink|clignement|follows? me|me suit|trust|confiance|sleeps? on me|dort sur moi|head ?butt|bisou"),
    "reveil-et-nuit": (26, r"wakes? me|me r[ée]veill?|r[ée]veill?[ée] (par|à)|\b[2-6] ?a\.?m\b|\b[2-6] ?h du mat|zoomies|court partout|cavale|miaule la nuit|toute la nuit|au milieu de la nuit|le matin (à|vers)"),
    "poils-et-brossage": (20, r"brush|brosse|fur|poils?|shed|mue|matted|n[oœ]uds|groom|toilettage|hairball|boule de poils"),
    "sommeil-et-territoire": (19, r"my bed|mon lit|couch|canap[ée]|chair|fauteuil|blanket|couette|took over|prend toute la place|sleeps? in|laptop|keyboard|clavier"),
    "gamelle": (16, r"gamelle|croquette|p[aâ]t[ée]e|r[ée]clame (à|a) manger|a faim|affam|friandise|gourmandise|hungry|begs? for food|feed(s|ing)? (him|her|my cat)|food bowl|treats?"),
    "fatigue-de-l-humain": (13, r"(je )?rentre du (travail|boulot)|apr[eè]s le (travail|boulot)|[ée]puis[ée]|crev[ée]|fatigu[ée]e? (et|mais|le soir)|long day at work|after work|exhausted"),
    "veto-et-sante": (12, r"\bvet\b|v[ée]to|v[ée]t[ée]rinaire|vaccin|sick|malade|weight|poids|overweight|litter ?box|liti[eè]re|vomit|throw(s|ing)? up|pipi"),
    "meteo-et-saisons": (11, r"hot|heat|canicule|chaleur|cold|froid|winter|hiver|summer|[ée]t[ée]|rain|pluie|radiateur|window|fen[eê]tre"),
    "transport-et-sac": (8, r"carrier|caisse|cage|sac de transport|sac [àa] dos|backpack|car ride|voiture|trajet|vet visit|avion|flight|cabin|d[ée]m[ée]nag|moving|vacances|travel"),
    "betises-et-degats": (6, r"fait tomber|pousse.{0,15}(table|[ée]tag[eè]re|bord)|renvers[ée] (le|la|mon|ma|un|une)|griffe[rs]? (le|la|mon|ma) (canap|fauteuil|rideau|tapis)|b[eê]tise|d[ée]g[aâ]ts|casse tout|a cass[ée]|knocks? (it|everything|things|stuff) off|destroyed my|scratch(ing|es|ed)? (the|my) (couch|sofa|curtain|furniture)|chaos"),
}

# Ce qu'on ne raconte jamais : la mort, la maladie grave, la maltraitance.
# Un compte qui divertit ne s'installe pas là-dessus, et le gate halal
# interdit d'exploiter la détresse pour vendre.
INTERDIT = re.compile(
    r"euthanas|put (him|her|them) down|cadavre|dead|died|dying|mort|d[ée]c[ée]d|"
    r"tumeur|tumor|cancer|abus|maltrait|abuse|cruel|écras|hit by (a )?car|"
    r"suicid|depress|divorce|renvers[ée] par|incin[ée]r|urne|cendres|abattoir|derni[eè]re (soir[ée]e|nuit|fois)|"
    r"endormir|piq[uû]re|adieu|euthanas|refuge|fourri[eè]re|maltrait|"
    r"macron|gouvernement|gr[eè]ve|[ée]lection|airbnb|immobilier|loyer",
    re.I,
)
BRUIT = re.compile(r"^\s*(\[deleted\]|\[removed\]|&gt;|https?://)", re.I)


def normaliser(texte: str) -> str:
    texte = re.sub(r"\s+", " ", texte).strip()
    texte = texte.replace("&gt;", "").replace("&amp;", "&").replace("&#39;", "'")
    return texte


def cle(texte: str) -> str:
    """Signature d'un texte, pour écarter les quasi-doublons."""
    t = unicodedata.normalize("NFKD", texte.lower())
    return re.sub(r"[^a-z0-9]+", "", t)[:120]


def charger(motif: str) -> list:
    fils = []
    for dossier in sorted(RACINE.glob(f"raw/{motif}")):
        f = dossier / "fils.json"
        if f.exists():
            fils.extend(json.loads(f.read_text())["fils"])
    return fils


def classer(texte):  # -> nom de famille, ou None (python 3.9 : pas de "str | None")
    for nom, (_, motif) in FAMILLES.items():
        if re.search(motif, texte, re.I):
            return nom
    return None


def extraits(fils: list) -> list:
    """Un extrait = un texte court, concret, propre, classable."""
    vus, sortie = set(), []
    for f in fils:
        # Le fil doit parler de chat, pas seulement l'avoir croisé.
        if f["sub"] not in SUBS_CHAT and not CHAT.search(f["titre"]):
            continue
        langue = "fr" if f["sub"] in SUBS_FR else "en"
        # le corps du fil : c'est le propriétaire qui raconte sa scène
        candidats = [(f.get("texte", ""), f["score"], "fil")]
        candidats += [(c["texte"], c["score"], "commentaire") for c in f.get("fil", [])]
        for texte, score, genre in candidats:
            t = normaliser(texte)
            if not (60 <= len(t) <= 400) or BRUIT.match(t) or INTERDIT.search(t):
                continue
            # et l'extrait lui-même doit nommer un chat : sinon c'est un
            # commentaire de fil, pas une scène.
            if not CHAT.search(t):
                continue
            k = cle(t)
            if k in vus:
                continue
            famille = classer(t)
            if not famille:
                continue
            vus.add(k)
            sortie.append({
                "famille": famille,
                "langue": langue,
                "genre": genre,
                "score": score,
                "texte": t,
                "sub": f["sub"],
                "fil": f["titre"],
                "url": f["url"],
            })
    return sortie


def main() -> None:
    fils = charger("reddit-transport-chat-*") + charger("reddit-vie-de-chat-*")
    tous = extraits(fils)
    tous.sort(key=lambda x: -x["score"])

    # Quota par famille, calé sur le poids éditorial mesuré. Le français passe
    # devant à score égal : nos posts s'écrivent en français.
    TOTAL = 300
    poids_total = sum(p for p, _ in FAMILLES.values())
    par_famille = defaultdict(list)
    for e in tous:
        par_famille[e["famille"]].append(e)

    banque = []
    for nom, (poids, _) in FAMILLES.items():
        quota = max(6, round(TOTAL * poids / poids_total))
        lot = sorted(par_famille[nom], key=lambda x: (x["langue"] != "fr", -x["score"]))
        banque.extend(lot[:quota])

    SORTIE.mkdir(parents=True, exist_ok=True)
    (SORTIE / "moments.json").write_text(json.dumps({
        "genere": "2026-09-11",
        "source": "raw/reddit-transport-chat-2026-09-11, raw/reddit-vie-de-chat-2026-09-11",
        "regle": "un moment = une scene reelle. Ne jamais presenter ces verbatims comme vecus par nous.",
        "familles": {k: v[0] for k, v in FAMILLES.items()},
        "moments": banque,
    }, ensure_ascii=False, indent=1))

    lignes = [
        "---",
        "type: banque",
        "title: Banque de moments — matière à publications Instagram",
        "niche: le-sac-chat",
        "cerveau: CREATION",
        "created: 2026-09-11",
        "updated: 2026-09-11",
        "tags: [instagram, verbatims, chat, contenu]",
        "---",
        "",
        "# Banque de moments",
        "",
        "> Chaque ligne est une scène **réellement vécue par quelqu'un**, avec sa source.",
        "> Elles servent de sujet de publication. Le gate HALAL interdit de les présenter",
        "> comme vécues par nous : on raconte le moment que **le lecteur** reconnaît.",
        "> Version lisible de `moments.json`, que le robot consomme.",
        "",
        f"> {len(banque)} moments retenus sur {len(tous)} extraits propres.",
        "> Répartition calée sur le poids éditorial mesuré du compte de référence.",
        "",
    ]
    for nom, (poids, _) in FAMILLES.items():
        lot = [e for e in banque if e["famille"] == nom]
        fr = sum(1 for e in lot if e["langue"] == "fr")
        lignes += [f"## {nom.replace('-', ' ')} — {len(lot)} moments ({fr} FR) · poids éditorial {poids}", ""]
        for e in lot:
            drapeau = "🇫🇷" if e["langue"] == "fr" else "🇬🇧"
            lignes.append(f"- {drapeau} **{e['score']}** — {e['texte']}")
            lignes.append(f"  <sub>r/{e['sub']} · {e['fil'][:70]} · {e['url']}</sub>")
        lignes.append("")
    (SORTIE / "Banque de moments.md").write_text("\n".join(lignes))

    print(f"{len(tous)} extraits propres · {len(banque)} retenus")
    for nom, (poids, _) in FAMILLES.items():
        lot = [e for e in banque if e["famille"] == nom]
        print(f"  {nom:24} {len(lot):3} dont FR {sum(1 for e in lot if e['langue'] == 'fr'):3}")


if __name__ == "__main__":
    main()
