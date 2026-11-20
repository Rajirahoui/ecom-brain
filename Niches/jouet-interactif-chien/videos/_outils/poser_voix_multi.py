r"""
Voix de Max (ElevenLabs) posée sur les créas ardoise 3 à 8, phrase par phrase, aux fenêtres de la source.

Chaque ligne du script a une ou deux versions (prise 1 courte, prise « patch » rallongée). Le planificateur choisit
la combinaison qui remplit le mieux les fenêtres de la source (blancs courts, aucun débordement), place chaque phrase
au plus près de l'instant où la source dit la sienne (jamais d'accélération, jamais d'étirement), et cale les phrases
dites face caméra sur la bouche (mot repère -> instant de la bouche).

    python -I -X utf8 poser_voix_multi.py B003 [--rendu]

Sorties dans B00N-ardoise/_travail/voix/ : placement-final.json, script-final.txt, voix-calee.wav (-14 LUFS).
"""
from __future__ import annotations

import itertools
import json
import re
import subprocess
import sys
from pathlib import Path

VIDEOS = Path(__file__).resolve().parent.parent
GAP_CIBLE, RALENTI_MAX, FIN_LIBRE = 0.22, 1.08, 0.30   # blancs NOMINAUX : chaque morceau garde ~0,15 s de souffle, le blanc entendu est plus long
GAP_MIN, GAP_BON, AVANCE = 0.12, 0.30, 0.80     # Raji 17-11 : « ça doit tout le temps parler, être dynamique »     # blanc mini, blanc au-delà duquel ça « traîne », avance permise sur la source


# 19-11 : voix de femme « Lucie - Support Agent » (Raji, « la 3 ») : prises lucie-bNNN dans _travail/voix-lucie/, sorties
# (placement, voix calée) dans _travail/<VOIX>/ (VOIX=voix-lucie) ; les fichiers de Max (_travail/voix/) ne sont pas touchés.
import os
VOIX = os.environ.get("VOIX", "voix")


def dossier(prise: str) -> Path:
    """La prise « max-b003-patch » vit dans B003-ardoise/_travail/voix (B007 réutilise celles de B003 et B004)."""
    return VIDEOS / f"B{prise.split('-')[1][1:]}-ardoise/_travail/" / ("voix-lucie" if prise.startswith("lucie") else "voix")


def morceaux(creat: str, prise: str) -> list:
    return json.loads((dossier(prise) / f"{prise}-prise1-morceaux.json").read_text(encoding="utf-8"))


def mots(creat: str, prise: str) -> list:
    return json.loads((dossier(prise) / f"{prise}-prise1-mots.json").read_text(encoding="utf-8"))


def offset_mot(creat, prise, ligne, mot):
    """Écart entre le début du morceau et le début du mot repère (bouche) dans la prise."""
    t0, t1, _ = morceaux(creat, prise)[ligne]
    for a, b, w in mots(creat, prise):
        if a >= t0 - 0.05 and a <= t1 and re.sub(r"\W", "", w.lower()) == mot:
            return a - t0
    raise SystemExit(f"mot repère « {mot} » introuvable dans {prise} ligne {ligne}")


def L(creat, clip, a, b, depuis=None, texte=None):
    """Phrase dite face caméra : calée sur les lèvres du clip Grok (caler_levres.py), plan [a, b] de la vidéo.
    depuis/texte : phrase raccourcie (Raji 17-11 : « si elle est trop longue pour ses lèvres, raccourcis-la ») ; le
    morceau commence au mot `depuis` de la prise et le sous-titre dit `texte`."""
    return dict(clip=VIDEOS / f"{creat}-ardoise/_travail/{clip}-plan.mp4", a=a, b=b, depuis=depuis, texte=texte)


_LEVRES = {}


def levres(creat, prise, idx, fx):
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from caler_levres import caler
    cle = (creat, prise, idx, str(fx["clip"]), fx["a"], fx["b"])
    if cle not in _LEVRES:
        t0, t1, _ = morceaux(creat, prise)[idx]
        if fx.get("depuis"):
            t0 = next(a for a, b, w in mots(creat, prise) if a >= t0 - 0.05 and re.sub(r"\W", "", w.lower()) == fx["depuis"]) - 0.04
        sortie = VIDEOS / f"{creat}-ardoise/_travail/{VOIX}/levres-{idx:02d}-{fx['clip'].stem}.wav"
        debut, fin, fac = caler(dossier(prise) / f"{prise}-prise1.mp3", mots(creat, prise), t0, t1, fx["clip"], fx["a"], fx["b"], sortie)
        _LEVRES[cle] = (debut, fin, str(sortie), fac)
    return _LEVRES[cle]


# ligne = (source_debut, [versions], fixe)  ; version = (prise, index de ligne dans la prise) ; fixe = instant imposé
# du début du morceau, ou (mot repère, instant de la bouche) pour une phrase dite face caméra.
P = "max-b00{}-prise1"
CREAS = {
    "B003": dict(duree=41.833, lignes=[
        (0.08, [("max-b003", 0)], L("B003", "v3homme/clips/S01", 0, 120)),                                   # S01 face caméra : Grok parle de 0,56 à 3,64
        (4.16, [("max-b003", 1), ("max-b003-patch", 0)], None),
        (8.72, [("max-b003", 2), ("max-b003-patch", 1)], None),
        (13.44, [("max-b003", 3), ("max-b003-patch", 2)], None),
        (17.88, [("max-b003", 4), ("max-b003-patch", 3)], None),
        (22.92, [("max-b003", 5), ("max-b003-patch", 4)], None),
        (26.34, [("max-b003", 6), ("max-b003-patch", 5)], None),
        (30.96, [("max-b003", 7), ("max-b003-patch", 6)], None),
        (35.78, [("max-b003", 8), ("max-b003-l9", 0)], None),
        (38.06, [("max-b003", 9)], L("B003", "v3homme/clips/S20", 1131, 1254)),                                  # S20 face caméra : Grok parle dès 37,70
    ]),
    # B007 = plan P21 de la créa 4 (0 -> 2,17 s) puis la créa 3 depuis son image 121 (4,033 s) : B003 décalée de -1,863 s.
    "B007": dict(duree=39.967, lignes=[
        (0.00, [("max-b007-l1", 0)], None),          # 17-11 : accroche refaite, langue « French » (Raji : accent canadien)
        (2.30, [("max-b003", 1), ("max-b003-patch", 0)], None),
        (6.86, [("max-b003", 2), ("max-b003-patch", 1)], None),
        (11.58, [("max-b003", 3), ("max-b003-patch", 2)], None),
        (16.02, [("max-b003", 4), ("max-b003-patch", 3)], None),
        (21.06, [("max-b003", 5), ("max-b003-patch", 4)], None),
        (24.48, [("max-b003", 6), ("max-b003-patch", 5)], None),
        (29.10, [("max-b003", 7), ("max-b003-patch", 6)], None),
        (33.92, [("max-b003", 8), ("max-b003-l9", 0)], None),
        (36.20, [("max-b003", 9)], L("B003", "v3homme/clips/S20", 1075, 1198)),                                  # S20 face caméra (37,74 - 1,863)
    ]),
    "B004": dict(duree=41.833, lignes=[
        (0.36, [("max-b004", 0)], None),
        (2.40, [("max-b004", 1), ("max-b004-patch", 0)], None),
        (4.20, [("max-b004", 2), ("max-b004-patch", 1)], None),
        (7.22, [("max-b004", 3), ("max-b004-patch", 2)], None),
        (9.18, [("max-b004", 4)], L("B004", "clips/P11", 277, 372)),                                    # P11 bouche 9,23 -> 12,21
        (12.56, [("max-b004", 5), ("max-b004-patch", 3)], None),
        (16.10, [("max-b004", 6)], L("B004", "clips/P13", 509, 549)),                        # P13 : « pour petits et grands » 16,97
        (18.54, [("max-b004", 7), ("max-b004-patch", 4)], None),
        (20.60, [("max-b004", 8)], L("B004", "clips/P15", 618, 691)),                                  # P15 bouche 20,60 -> 23,03
        (23.06, [("max-b004", 9)], None),
        (25.20, [("max-b004", 10)], L("B004", "clips/P18", 752, 795)),                                 # P18 bouche 25,07
        (26.66, [("max-b004", 11)], L("B004", "clips/P20", 828, 868, "et", "Et tu recommences.")),   # « Un coup de chiffon, » chevauchait P18                         # P20 « et tu recommences » 27,60
        (28.86, [("max-b004", 12), ("max-b004-patch", 5)], None),
        (31.13, [("max-b004-patch", 6)], L("B004", "clips/P22", 934, 1006)),                            # P22 bouche 31,13 -> 33,0
        (33.57, [("max-b004-patch", 7)], L("B004", "clips/P23", 1007, 1111)),                            # P23 bouche 33,57 -> 37,0
        (36.64, [("max-b004", 15)], None),
        (40.17, [("max-b004", 16)], L("B004", "clips/P26", 1205, 1254)),                                 # P26 bouche 40,17
    ]),
    "B005": dict(duree=22.367, lignes=[
        (0.00, [("max-b005", 0)], None),
        (3.52, [("max-b005", 1)], None),
        (6.08, [("max-b005", 2), ("max-b005-patch", 0)], None),
        (9.30, [("max-b005", 3), ("max-b005-patch", 1)], None),
        (13.62, [("max-b005", 4), ("max-b005-patch", 2)], None),
        (17.92, [("max-b005", 5), ("max-b005-patch", 3)], None),
    ]),
    "B006": dict(duree=35.533, lignes=[
        (0.00, [("max-b006-v2", 0)], None),
        (3.32, [("max-b006-v2", 1), ("max-b006", 1)], None),
        (7.38, [("max-b006-v2", 2), ("max-b006", 2)], None),
        (11.54, [("max-b006-v2", 3)], None),
        (14.94, [("max-b006-v2", 4), ("max-b006", 4)], None),
        (21.64, [("max-b006-v2", 5), ("max-b006", 5)], None),
        (25.30, [("max-b006-v2", 6), ("max-b006", 6)], None),
        (29.78, [("max-b006-v2", 7), ("max-b006", 7)], None),
    ]),
    "B008": dict(duree=34.066, lignes=[
        (0.00, [("max-b008-v2", 0), ("max-b008", 0)], None),
        (3.84, [("max-b008-v2", 1), ("max-b008", 1)], None),
        (9.80, [("max-b008-v2", 2), ("max-b008", 2)], None),
        (14.00, [("max-b008-v2", 3), ("max-b008", 3)], None),
        (18.00, [("max-b008-v2", 4), ("max-b008", 4)], None),
        (24.68, [("max-b008-v2", 5), ("max-b008", 5)], None),
        (27.40, [("max-b008-v2", 6), ("max-b008", 6)], None),
        (31.20, [("max-b008-v2", 7), ("max-b008", 7)], None),
    ]),
}


# Voix de Lucie : mêmes fenêtres de la source ; plans face caméra = clips de la FEMME (_travail/femme/clips).
# B004 : prise « patch » = 5 phrases plus proches des mots de la bouche / plus courtes ; « c » = phrase 15 sans « tu vois »
# (la bouche de P23 ne le dit pas) ; « p2 » ligne 12 = « Et hop, tu recommences. » (« Tu effaces, » chevauchait « zéro saleté » de P18).
_LU = lambda c, i: [(f"lucie-{c.lower()}", i)]
CREAS_LUCIE = {
    "B004": dict(duree=41.833, lignes=[
        (0.36, _LU("B004", 0), None), (2.40, _LU("B004", 1), None), (4.20, _LU("B004", 2), None), (7.22, _LU("B004", 3), None),
        (9.18, _LU("B004", 4), L("B004", "femme/clips/P11", 277, 372)),
        (12.56, _LU("B004", 5), None),
        (16.10, [("lucie-b004-patch", 0), ("lucie-b004", 6)], L("B004", "femme/clips/P13", 509, 549)),
        (18.54, _LU("B004", 7), None),
        (20.60, [("lucie-b004-patch", 1), ("lucie-b004", 8)], L("B004", "femme/clips/P15", 618, 691)),
        (23.06, _LU("B004", 9), None),
        (25.20, _LU("B004", 10), L("B004", "femme/clips/P18", 752, 795)),
        (26.66, [("lucie-b004-p2", 1)], L("B004", "femme/clips/P20", 828, 868)),
        (28.86, _LU("B004", 12), None),
        (31.13, [("lucie-b004-patch", 3), ("lucie-b004", 13)], L("B004", "femme/clips/P22", 934, 1006)),
        (33.57, [("lucie-b004-c", 0)], L("B004", "femme/clips/P23", 1007, 1111)),
        (36.64, [("lucie-b004-patch", 4), ("lucie-b004", 15)], None),
        (40.17, _LU("B004", 16), L("B004", "femme/clips/P26", 1205, 1254)),
    ]),
    "B003": dict(duree=41.833, lignes=[
        (0.08, _LU("B003", 0), L("B003", "ziad-femme/v3/clips/S01", 0, 120)),     # S01 v3 (20-11, femme de la créa 4)
        (4.16, _LU("B003", 1), None), (8.72, _LU("B003", 2), None), (13.44, _LU("B003", 3), None), (17.88, _LU("B003", 4), None),
        (22.92, _LU("B003", 5), None), (26.34, _LU("B003", 6), None), (30.96, _LU("B003", 7), None), (35.78, _LU("B003", 8), None),
        (38.06, _LU("B003", 9), L("B003", "ziad-femme/v2/clips/S20", 1131, 1254)),
    ]),
    # B007 = P21 de la créa 4 (0 -> 2,17 s) puis la créa 3 depuis son image 121 : 1re phrase = 1re phrase de Lucie en créa 4.
    # 21-11 (Raji : « entre le hook et la suite ça se suit pas ») : hook + 2e phrase dans UNE prise (lucie-b007), même ton,
    # 2e phrase reliée au hook (« Et pour les grands aussi ! ») ; l'ancienne pose = lucie-b004 ligne 0 + lucie-b003 ligne 1.
    "B007": dict(duree=39.967, lignes=[
        (0.00, [("lucie-b007", 0)], None),
        (2.30, [("lucie-b007", 1)], None), (6.86, _LU("B003", 2), None), (11.58, _LU("B003", 3), None), (16.02, _LU("B003", 4), None),
        (21.06, _LU("B003", 5), None), (24.48, _LU("B003", 6), None), (29.10, _LU("B003", 7), None), (33.92, _LU("B003", 8), None),
        (36.20, _LU("B003", 9), L("B003", "ziad-femme/v2/clips/S20", 1075, 1198)),
    ]),
    "B005": dict(duree=22.367, lignes=[(s, _LU("B005", i), None) for i, s in enumerate((0.00, 3.52, 6.08, 9.30, 13.62, 17.92))]),
    "B006": dict(duree=35.533, lignes=[(s, _LU("B006", i), None) for i, s in enumerate((0.00, 3.32, 7.38, 11.54, 14.94, 21.64, 25.30, 29.78))]),
    "B008": dict(duree=34.066, lignes=[(s, _LU("B008", i), None) for i, s in enumerate((0.00, 3.84, 9.80, 14.00, 18.00, 24.68, 27.40, 31.20))]),
}
if VOIX == "voix-lucie":
    CREAS.update(CREAS_LUCIE)


def placer(creat, choix):
    c = CREAS[creat]; fin_prec = 0.0; out = []; cout = 0.0
    for (src, versions, fixe), k in zip(c["lignes"], choix):
        prise, idx = versions[k]
        t0, t1, txt = morceaux(creat, prise)[idx]
        d = t1 - t0
        wav = None
        if isinstance(fixe, dict):
            pos, fin, wav, fac = levres(creat, prise, idx, fixe); d = fin - pos
            txt = fixe.get("texte") or txt
        elif isinstance(fixe, tuple):
            pos = fixe[1] - offset_mot(creat, prise, idx, fixe[0])
        elif fixe is not None:
            pos = fixe
        else:
            pos = max(src - AVANCE, fin_prec + GAP_MIN) if out else max(0.05, src - AVANCE)
        gap = pos - fin_prec if out else pos
        if out and gap < GAP_MIN - 0.02:
            cout += 100 * (GAP_MIN - gap)              # chevauchement : interdit
        if out and gap > GAP_BON:
            cout += 8.0 * (gap - GAP_BON)              # blanc qui traîne
        cout += 0.6 * max(0.0, pos - src)              # retard sur la source
        cout -= 0.15 * k * (versions[k][0].endswith(("patch", "v2")))  # préférer la version plus fidèle à égalité
        out.append([prise, t0, t1, round(pos, 3), txt] + ([wav, round(d, 3)] if wav else [])); fin_prec = pos + d
    if fin_prec > c["duree"] - 0.15:
        cout += 100 * (fin_prec - c["duree"] + 0.15)
    return cout, out


def meilleur(creat):
    opts = [range(len(v)) for _, v, _ in CREAS[creat]["lignes"]]
    return min((placer(creat, ch) for ch in itertools.product(*opts)), key=lambda r: r[0])


def etaler(creat, pieces):
    """Entre deux phrases calées sur les lèvres, la série de phrases libres remplit tout le temps (Raji 17-11 : « ça doit
    tout le temps parler, être dynamique ») : ralenti léger (8 % au plus, inaudible) puis blancs égaux, visés à 0,30 s."""
    dur = lambda p: p[6] if len(p) > 5 else p[2] - p[1]
    levre = lambda p: len(p) > 5 and p[5]
    fixes = [i for i, p in enumerate(pieces) if levre(p)] + [len(pieces)]
    prec = -1
    for k in fixes:
        serie = [i for i in range(prec + 1, k) if i > 0]
        if serie:
            debut = pieces[max(prec, 0)][3] + dur(pieces[max(prec, 0)])
            fin_serie = pieces[k][3] if k < len(pieces) else CREAS[creat]["duree"] - FIN_LIBRE   # la voix finit avec la vidéo
            W = fin_serie - debut; T = sum(dur(pieces[i]) for i in serie); g = len(serie) + (1 if k < len(pieces) else 0)
            f = min(RALENTI_MAX, max(1.0, (W - g * GAP_CIBLE) / T))
            gap = (W - T * f) / g
            if gap >= GAP_MIN - 0.01:
                x = debut
                for i in serie:
                    x += gap; q = pieces[i]; d_out = round(dur(q) * f, 3)
                    pieces[i] = q[:3] + [round(x, 3), q[4]] + ([None, d_out, round(1 / f, 4)] if f > 1.001 else [])
                    x += d_out
        prec = k
    return pieces


def rendu(creat, pieces):
    D = VIDEOS / f"{creat}-ardoise/_travail/{VOIX}"; duree = CREAS[creat]["duree"]
    prises = sorted({p[0] for p in pieces}); entree = []
    for p in prises: entree += ["-i", str(dossier(p) / f"{p}-prise1.mp3")]
    filtres, noms = [], ""
    wavs = [p[5] for p in pieces if len(p) > 5 and p[5]]
    for w in wavs: entree += ["-i", w]
    for i, p in enumerate(pieces):
        prise, a, e, pos = p[:4]
        if len(p) > 5 and p[5]:
            d = p[6]; ms = int(round(pos * 1000)); src = len(prises) + wavs.index(p[5])
            filtres.append(f"[{src}:a]aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0.0, d - 0.04):.3f}:d=0.04,"
                           f"adelay={ms}|{ms}[p{i}]")
        else:
            tempo = p[7] if len(p) > 7 else 1.0
            s = max(0.0, a - 0.04); d = round(e + 0.10 - s, 3); ms = int(round(max(0.0, pos - (a - s) / tempo) * 1000))
            filtres.append(f"[{prises.index(prise)}:a]atrim=start={s:.3f}:duration={d},asetpts=PTS-STARTPTS,atempo={tempo},"
                           f"aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d / tempo - 0.04:.3f}:d=0.04,adelay={ms}|{ms}[p{i}]")
        noms += f"[p{i}]"
    chaine = ("highpass=f=85,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,"
              "deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3")
    n = len(prises) + len(wavs)
    fc = (";".join(filtres) + f";{noms}amix=inputs={len(pieces)}:normalize=0:duration=longest,{chaine},apad=whole_dur={duree}[v];"
          f"[{n}:a]highpass=f=80,lowpass=f=3000,volume=-30dB[b];"
          f"[v][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{duree}[out]")
    sortie = D / "voix-calee.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *entree, "-f", "lavfi", "-i",
                    f"anoisesrc=color=pink:amplitude=0.02:d={duree}:r=48000", "-filter_complex", fc,
                    "-map", "[out]", "-ar", "48000", str(sortie)], check=True)
    return sortie


def main():
    creat = sys.argv[1]
    cout, pieces = meilleur(creat)
    pieces = etaler(creat, pieces)
    D = VIDEOS / f"{creat}-ardoise/_travail/{VOIX}"
    fin = 0.0
    for p in pieces:
        d = p[6] if len(p) > 5 else p[2] - p[1]
        lv = [v for k, v in _LEVRES.items() if v[2] == p[5]][0][3] if len(p) > 5 and p[5] else ""
        if len(p) > 7: lv = f"ralenti {round((1 / p[7] - 1) * 100)} %"
        print(f"{p[3]:6.2f} -> {p[3] + d:6.2f}  (blanc {p[3] - fin:5.2f})  {p[0]:16} {p[4]}" + (f"   {'' if 'ralenti' in str(lv) else 'LÈVRES vitesses '}{lv}" if lv else ""))
        fin = p[3] + d
    print(f"coût {cout:.2f} | fin {fin:.2f} / {CREAS[creat]['duree']}")
    (D / "placement-final.json").write_text(json.dumps(pieces, ensure_ascii=False, indent=0), encoding="utf-8")
    (D / "script-final.txt").write_text("\n".join(p[4] for p in pieces) + "\n", encoding="utf-8")
    if "--rendu" in sys.argv:
        print("ok", rendu(creat, pieces))


if __name__ == "__main__":
    main()
