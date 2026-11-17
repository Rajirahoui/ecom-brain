r"""
Sous-titres FAÇON CONCURRENT (pubs Lekverk), pour n'importe quelle créa ardoise. Écrit un .ass (repère 1080 x 1920).

Deux styles relevés au pixel sur les sources (mesures : `styles-sous-titres.md`, même dossier) :

  A  (créas 3, 4, 5, 7, 8) : Komika Axis, MAJUSCULES, blanc, gros contour noir, le MOT PRONONCÉ en bleu
     (karaoké : le bleu passe de mot en mot, fondu de 2 images ; l'ancien mot redevient blanc en 1 image).
     Légende neuve à chaque fin de phrase (. ! ? …), à chaque blanc de voix >= 0,30 s, ou dès qu'un mot de plus
     dépasserait 17 caractères ou 4 mots. Pas de fusion des mots seuls (« MAGI. », « OPPSLUKT. » existent).
     Légendes bout à bout, coupe sèche, pas d'animation de taille.
  B  (créas 2 et 6) : Poppins Bold jaune, phrase normale, ombre portée pleine vers le bas, ponctuation gardée
     (règles de B002, validées par Raji le 17-11).

Exemples (depuis ce dossier `_outils`) :
    python -I -X utf8 sous_titres_concurrent.py --preset B003 --script ../B003-ardoise/_travail/voix/script.txt \
        --mots ../B003-ardoise/_travail/voix/mots-voix.json --voix ../B003-ardoise/_travail/voix/voix-calee.wav \
        --placement ../B003-ardoise/_travail/voix/placement.json --duree 41.83 --sortie ../B003-ardoise/_travail/voix/B003-sous-titres.ass

    --mots   : liste JSON [[début, fin, "mot"], ...] reconnue par faster-whisper sur NOTRE voix calée.
               Si le fichier n'existe pas et que --voix est donné, il est calculé (faster-whisper medium, fr) puis gardé.
    --script : texte de la voix ; les balises [excited] etc. sont retirées ; il fait foi pour l'orthographe.
    --placement (facultatif) : [[src_debut, src_fin, dest_debut], ...] de poser_voix.py ; le 1er mot de chaque
               phrase est recalé sur le vrai début du morceau posé (à 0,45 s près), comme dans B002.

Rendu : ffmpeg -i video.mp4 -i voix.wav -vf "subtitles=B00N-sous-titres.ass:fontsdir=<_outils/polices>" ...
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
POLICES = ICI / "polices"

BLANC = "&H00FFFFFF"
BLEU = "&H00F97268"          # (104, 114, 249) mesuré sur les 5 sources du style A
BLANC_TAG, BLEU_TAG = "&HFFFFFF&", "&HF97268&"   # mêmes couleurs, forme des balises de surcharge

# Paramètres mesurés par source (taille et position en repère 1080 x 1920, \an2 = bas centré).
PRESETS = {
    # style A : Komika Axis, ScaleX 97, sans ombre
    "B003": dict(style="A", taille=118.5, pos=(540, 1345.5), contour=12.0),
    "B004": dict(style="A", taille=118.5, pos=(540, 1346.0), contour=12.0),
    "B007": dict(style="A", taille=118.5, pos=(540, 1345.5), contour=12.0),
    "B005": dict(style="A", taille=106.0, pos=(540, 1343.0), contour=11.0),
    "B008": dict(style="A", taille=97.5, pos=(540, 997.0), contour=10.5),
    # style B : Poppins Bold jaune, ombre portée vers le bas
    "B002": dict(style="B", taille=108.0, pos=(540, 1389.0), contour=3.0, ombre=4.5, jaune="&H0020F8F5",
                 max_car=20, max_mots=4, chiffres={"cinq": "5"}),
    "B006": dict(style="B", taille=128.5, pos=(540, 1420.5), contour=3.6, ombre=5.4, jaune="&H0015F8F7",
                 max_car=21, max_mots=5, chiffres={"cinq": "5"}),
}

# Style A
A_MAX_CAR, A_MAX_MOTS = 17, 4
A_PAUSE = 0.30               # blanc de voix qui ouvre une nouvelle légende
A_AVANCE = 0.03              # mi-bleu ~0,03 s avant le début du mot reconnu (mesuré : 0,01 à 0,06 s)
A_FONDU_IN, A_FONDU_OUT = 66, 33   # ms : 2 images pour bleuir (centrées sur le mot), 1 pour reblanchir
A_TENUE_MAX = 3.0            # sources : aucune image sans légende du 1er mot à la fin ; garde-fou de 3 s si la voix se tait
# Style B (B002)
B_TENUE_MAX = 1.0
RECALAGE = 0.45              # recalage du 1er mot d'une phrase sur le placement


# ---------------------------------------------------------------- texte et mots
def mots_du_script(script: Path, chiffres: dict) -> list[list[str]]:
    """Phrases -> mots affichables. La ponctuation isolée (« : », « ! », « ? » à la française, guillemets)
    est collée au mot voisin pour ne jamais former une légende à elle seule."""
    txt = re.sub(r"\[[^\]]+\]", "", script.read_text(encoding="utf-8"))
    txt = re.sub(r"\s+", " ", txt).strip()
    phrases = [p.strip() for p in re.split(r"(?<=[\?\.…!])\s+", txt) if p.strip()]
    sortie = []
    for p in phrases:
        brut = [chiffres.get(m.lower(), m) for m in p.split(" ")]
        mots: list[str] = []
        attente = ""
        for m in brut:
            if re.fullmatch(r"[«“(\[]+", m):
                attente += m + " "
            elif re.fullmatch(r"[^\w]+", m) and mots:
                mots[-1] += " " + m
            else:
                mots.append(attente + m)
                attente = ""
        sortie.append(mots)
    return sortie


def mots_reconnus(mots_json: Path, voix: Path | None) -> list[list]:
    if mots_json.exists():
        mots = json.loads(mots_json.read_text(encoding="utf-8"))
    else:
        if voix is None:
            sys.exit(f"{mots_json} absent : donner --voix pour le calculer")
        from faster_whisper import WhisperModel
        m = WhisperModel("medium", device="cpu", compute_type="int8")
        segs, _ = m.transcribe(str(voix), language="fr", word_timestamps=True, beam_size=5)
        mots = [[round(w.start, 3), round(w.end, 3), w.word.strip()] for s in segs for w in s.words]
        mots_json.write_text(json.dumps(mots, ensure_ascii=False, indent=0), encoding="utf-8")
    fusion: list[list] = []
    for t0, t1, w in mots:
        if fusion and w.startswith(("'", "’")):
            fusion[-1] = [fusion[-1][0], t1, fusion[-1][2] + w]
        elif re.fullmatch(r"[\W_]+", w):
            continue
        else:
            fusion.append([t0, t1, w])
    return fusion


NOMBRES = {"5": "cinq", "7": "sept", "14": "quatorze", "2": "deux", "30": "trente", "10": "dix", "3": "trois", "4": "quatre"}


def norm(m: str) -> str:
    m = m.lower().replace("’", "'")
    m = re.sub(r"[^a-zàâäéèêëîïôöûùüÿœæç0-9'-]", "", m)
    return NOMBRES.get(m, m)


def aligner(script: list[list[str]], reco: list[list]) -> list[list[list]]:
    """Donne à chaque mot du script le temps du mot reconnu correspondant (difflib), interpolé s'il manque."""
    plats = [(i, m) for i, ph in enumerate(script) for m in ph]
    a = [norm(m) for _, m in plats]
    b = [norm(w) for _, _, w in reco]
    temps: list = [None] * len(plats)
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                temps[a0 + k] = reco[b0 + k][:2]
    for k in range(len(temps)):
        if temps[k] is None:
            g = next((temps[j][1] for j in range(k - 1, -1, -1) if temps[j]), 0.0)
            d = next((temps[j][0] for j in range(k + 1, len(temps)) if temps[j]), g + 0.3)
            n = next((j for j in range(k + 1, len(temps)) if temps[j]), len(temps)) - k
            pas = (d - g) / (n + 1)
            temps[k] = [g + pas * 0.5, g + pas]
            print(f"  mot non reconnu, temps interpolé : « {plats[k][1]} » {temps[k][0]:.2f}")
    sortie: list = [[] for _ in script]
    for (i, m), t in zip(plats, temps):
        sortie[i].append([t[0], t[1], m])
    return sortie


def recaler(d: float, debuts: list[float]) -> float:
    proche = [x for x in debuts if abs(x - d) <= RECALAGE]
    return min(proche, key=lambda x: abs(x - d)) if proche else d


# ---------------------------------------------------------------- style A
def groupes_A(ph: list[list]) -> list[list[list]]:
    groupes, g = [], []
    for mot in ph:
        if g:
            essai = " ".join(x[2] for x in g + [mot])
            fin_phrase = re.search(r"[\.!\?…]$", g[-1][2]) is not None
            if fin_phrase or len(essai) > A_MAX_CAR or len(g) >= A_MAX_MOTS or mot[0] - g[-1][1] >= A_PAUSE:
                groupes.append(g)
                g = []
        g.append(mot)
    if g:
        groupes.append(g)
    return groupes


def legendes_A(phrases: list[list[list]], debuts: list[float], duree: float) -> list[dict]:
    ev = []
    for ph in phrases:
        gs = groupes_A(ph)
        for j, g in enumerate(gs):
            mots = [[max(0.0, m[0] - A_AVANCE), m[1], m[2]] for m in g]
            if j == 0 and debuts:
                mots[0][0] = recaler(mots[0][0], debuts)
            for k in range(1, len(mots)):                 # jamais avant le mot précédent
                mots[k][0] = max(mots[k][0], mots[k - 1][0] + 0.04)
            ev.append(dict(t0=mots[0][0], fin_mot=mots[-1][1], mots=mots))
    for a, b in zip(ev, ev[1:]):
        a["t1"] = min(b["t0"], a["fin_mot"] + A_TENUE_MAX)
    ev[-1]["t1"] = min(duree - 0.05, ev[-1]["fin_mot"] + A_TENUE_MAX)
    return [e for e in ev if e["t1"] - e["t0"] > 0.02]


def melange(frac: float) -> str:
    """Couleur entre blanc (0) et bleu (1), forme balise ASS."""
    r, g, b = (round(255 + (c - 255) * frac) for c in (104, 114, 249))
    return f"&H{b:02X}{g:02X}{r:02X}&"


def texte_A(e: dict) -> str:
    """Un bloc de couleur par mot, comme la source image par image : à l'instant a du mot, l'ancien mot est
    redevenu blanc (fondu d'une image) et le nouveau est à mi-chemin du bleu (fondu de 2 images centré sur a)."""
    t0 = e["t0"]
    demi = A_FONDU_IN // 2
    morceaux = []
    for k, (d, _, m) in enumerate(e["mots"]):
        a = int(round((d - t0) * 1000))
        if a - demi < 0:                                   # mot déjà en cours de fondu à l'apparition
            depart = melange((demi - a) / A_FONDU_IN)
            tags = f"\\1c{depart}\\t(0,{a + demi},\\1c{BLEU_TAG})"
        else:
            tags = f"\\1c{BLANC_TAG}\\t({a - demi},{a + demi},\\1c{BLEU_TAG})"
        if k + 1 < len(e["mots"]):
            b = int(round((e["mots"][k + 1][0] - t0) * 1000))
            tags += f"\\t({b - A_FONDU_OUT},{b},\\1c{BLANC_TAG})"
        morceaux.append("{" + tags + "}" + m.upper())
    return " ".join(morceaux)


# ---------------------------------------------------------------- style B (B002)
def groupes_B(ph: list[list], max_car: int, max_mots: int) -> list[list[list]]:
    """1 à max_mots mots, max_car caractères ; coupe après une virgule dès que la légende a 2 mots."""
    groupes, g = [], []
    for mot in ph:
        essai = " ".join(x[2] for x in g + [mot])
        if g and (len(essai) > max_car or len(g) >= max_mots):
            groupes.append(g)
            g = []
        g.append(mot)
        if len(g) >= 2 and mot[2].endswith(","):
            groupes.append(g)
            g = []
    if g:
        groupes.append(g)
    if len(groupes) > 1 and len(groupes[-1]) == 1:     # pas de mot seul en fin de phrase s'il tient avec le précédent
        fus = groupes[-2] + groupes[-1]
        if len(" ".join(x[2] for x in fus)) <= max_car + 2 and not groupes[-2][-1][2].endswith(","):
            groupes[-2:] = [fus]
    return groupes


def legendes_B(phrases: list[list[list]], debuts: list[float], duree: float, max_car: int, max_mots: int) -> list[dict]:
    ev = []
    for ph in phrases:
        gs = groupes_B(ph, max_car, max_mots)
        for j, g in enumerate(gs):
            d = g[0][0]
            if j == 0 and debuts:
                d = recaler(d, debuts)
            ev.append([d, g[-1][1], " ".join(x[2] for x in g), j == len(gs) - 1])
    for a, b in zip(ev, ev[1:]):                        # bout à bout, comme la source
        a[1] = b[0] if not a[3] else min(b[0], a[1] + B_TENUE_MAX)
    ev[-1][1] = min(duree - 0.05, ev[-1][1] + B_TENUE_MAX)
    return [dict(t0=e[0], t1=e[1], texte=e[2]) for e in ev if e[1] - e[0] > 0.02]


# ---------------------------------------------------------------- ASS
def ass_temps(t: float) -> str:
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def ecrire(p: dict, ev: list[dict], sortie: Path, nom: str) -> None:
    x, y = (f"{v:g}" for v in p["pos"])
    if p["style"] == "A":
        style = (f"Style: Mot,Komika Axis,{p['taille']:g},{BLANC},{BLANC},&H00000000,&H00000000,"
                 f"0,0,0,0,97,100,0,0,1,{p['contour']:g},0,2,0,0,0,1")
        lignes = [f"Dialogue: 0,{ass_temps(e['t0'])},{ass_temps(e['t1'])},Mot,,0,0,0,,"
                  f"{{\\an2\\pos({x},{y})}}{texte_A(e)}" for e in ev]
    else:
        style = (f"Style: Mot,Poppins,{p['taille']:g},{p['jaune']},{p['jaune']},&H00000000,&H00000000,"
                 f"-1,0,0,0,100,100,0,0,1,{p['contour']:g},0,2,0,0,0,1")
        lignes = [f"Dialogue: 0,{ass_temps(e['t0'])},{ass_temps(e['t1'])},Mot,,0,0,0,,"
                  f"{{\\an2\\pos({x},{y})\\xshad0\\yshad{p['ombre']:g}}}{e['texte']}" for e in ev]
    entete = f"""[Script Info]
; {nom} — sous-titres façon concurrent (style {p['style']}). Généré par _outils/sous_titres_concurrent.py.
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{style}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    sortie.write_text(entete + "\n".join(lignes) + "\n", encoding="utf-8-sig")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", required=True, choices=sorted(PRESETS), help="source mesurée (fixe style, taille, position)")
    ap.add_argument("--style", choices=["A", "B"], help="contrôle : doit égaler celui du preset")
    ap.add_argument("--script", required=True, type=Path)
    ap.add_argument("--mots", required=True, type=Path)
    ap.add_argument("--voix", type=Path)
    ap.add_argument("--placement", type=Path)
    ap.add_argument("--duree", required=True, type=float)
    ap.add_argument("--sortie", required=True, type=Path)
    ap.add_argument("--taille", type=float, help="remplace la taille du preset")
    ap.add_argument("--pos-y", type=float, help="remplace la position verticale du preset")
    a = ap.parse_args()

    p = dict(PRESETS[a.preset])
    if a.style and a.style != p["style"]:
        sys.exit(f"--style {a.style} ne correspond pas au preset {a.preset} (style {p['style']})")
    if a.taille:
        p["taille"] = a.taille
    if a.pos_y:
        p["pos"] = (p["pos"][0], a.pos_y)
    debuts = [m[2] for m in json.loads(a.placement.read_text(encoding="utf-8"))] if a.placement else []
    phrases = aligner(mots_du_script(a.script, p.get("chiffres", {})), mots_reconnus(a.mots, a.voix))
    if p["style"] == "A":
        ev = legendes_A(phrases, debuts, a.duree)
        for e in ev:
            print(f"  {e['t0']:6.2f} {e['t1']:6.2f}  {' '.join(m[2] for m in e['mots']).upper()}")
    else:
        ev = legendes_B(phrases, debuts, a.duree, p["max_car"], p["max_mots"])
        for e in ev:
            print(f"  {e['t0']:6.2f} {e['t1']:6.2f}  {e['texte']}")
    ecrire(p, ev, a.sortie, a.preset)
    print(f"{a.sortie.name} : {len(ev)} légendes (preset {a.preset}, style {p['style']}) ; polices : {POLICES}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
