"""Découpe a_traduire.json en lots pour les traducteurs, vérifie chaque lot, fusionne dans la mémoire.

  python3 i18n/lots.py preparer                → i18n/lots/<langue>/NNN.json (segments absents de la mémoire)
  python3 i18n/lots.py verifier de 007         → contrôle i18n/lots/de/007.trad.json
  python3 i18n/lots.py fusionner de            → lots vérifiés → i18n/memoire/de.json
"""
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import enregistrer  # noqa: E402
import glossaire  # noqa: E402

LANGUES = ("de", "nl", "en")
TAILLE = 12000
_BALISE = re.compile(r"<[^>]+>")


def preparer():
    a = json.loads((ICI / "a_traduire.json").read_text())
    for l in LANGUES:
        mem = enregistrer.memoire(l)
        reste = [(s, c) for s, c in a.items() if s not in mem]
        d = ICI / "lots" / l
        d.mkdir(parents=True, exist_ok=True)
        lots, cour, taille = [], {}, 0
        for s, c in reste:
            if cour and taille + len(s) > TAILLE:
                lots.append(cour)
                cour, taille = {}, 0
            cour[s] = c
            taille += len(s)
        if cour:
            lots.append(cour)
        for i, lot in enumerate(lots, 1):
            (d / f"{i:03d}.json").write_text(json.dumps(lot, ensure_ascii=False, indent=1))
        print(l, len(reste), "segments,", len(lots), "lots")


def fautes(l, lot, trad):
    out = [f"manque : {s[:70]}" for s in lot if s not in trad]
    out += [f"en trop : {s[:70]}" for s in trad if s not in lot]
    for s, t in trad.items():
        if s not in lot:
            continue
        if not isinstance(t, str) or not t.strip():
            out.append(f"vide : {s[:70]}")
            continue
        if sorted(_BALISE.findall(s)) != sorted(_BALISE.findall(t)):
            out.append(f"balises changées (garder les mêmes, href compris) : {s[:70]}")
        if "—" in t:
            out.append(f"tiret cadratin : {t[:70]}")
        if re.search(r"3\s*\+|ab 3 jahren|vanaf 3 jaar|3 years|36 mo", t, re.I):
            out.append(f"âge 3+ interdit : {t[:70]}")
        for ent in re.findall(r"&[a-z]+;|&#\d+;", s):
            if ent not in t:
                out.append(f"entité HTML perdue {ent} : {s[:50]}")
    out += [f"glossaire « {terme} » → « {attendu} » : {fr[:60]}" for fr, terme, attendu in
            glossaire.ecarts({s: t for s, t in trad.items() if s in lot and isinstance(t, str)}, l)]
    return out


def verifier(l, n):
    d = ICI / "lots" / l
    lot = json.loads((d / f"{n}.json").read_text())
    f = d / f"{n}.trad.json"
    if not f.exists():
        print(f"absent : {f}")
        return 1
    try:
        trad = json.loads(f.read_text())
    except ValueError as e:
        print(f"JSON invalide : {e}")
        return 1
    x = fautes(l, lot, trad)
    print("\n".join(x[:40]) if x else f"OK {l} {n} : {len(trad)} segments")
    return 1 if x else 0


def fusionner(l):
    d = ICI / "lots" / l
    mem = enregistrer.memoire(l)
    refus = []
    for f in sorted(d.glob("[0-9][0-9][0-9].json")):
        lot = json.loads(f.read_text())
        t = f.with_suffix(".trad.json")
        if not t.exists():
            refus.append(f"{f.name} : non traduit")
            continue
        trad = json.loads(t.read_text())
        x = fautes(l, lot, trad)
        if x:
            refus.append(f"{f.name} : {len(x)} fautes")
            continue
        mem.update({s: trad[s] for s in lot})
    (ICI / "memoire").mkdir(exist_ok=True)
    (ICI / "memoire" / f"{l}.json").write_text(json.dumps(dict(sorted(mem.items())), ensure_ascii=False, indent=1))
    print(f"{l} : mémoire {len(mem)} segments ; refus : {refus or 'aucun'}")
    return 1 if refus else 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    sys.exit({"preparer": lambda: preparer(), "verifier": lambda: verifier(sys.argv[2], sys.argv[3]),
              "fusionner": lambda: fusionner(sys.argv[2])}[cmd]() or 0)
