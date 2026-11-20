r"""
Monte les versions « accroche » des créas ardoise (Raji 17-11) : SEULE la 1re phrase change (voix + sous-titres),
les images et tout le reste de la voix restent ceux de la version validée.

    python -I -X utf8 monter_accroches.py B004 [1 2 3]

Pour chaque accroche k : prise `<voix>-b00n-hk-prise1.mp3` (accroche + phrase suivante, même prise pour que l'intonation
enchaîne) -> morceau de l'accroche (decouper.py) -> posé au début de la phrase 1 d'origine, à sa vitesse naturelle ; plus
court, la suite avance (resserrer) ; plus long, la suite recule (pousser) -> voix complète (-14 LUFS) -> sous-titres façon concurrent
-> vidéo `_travail/accroches/B00N-accroche-k.mp4` (+ `-tel`). Créa 2 : badge Black Friday « JUSQU'À -39% » par-dessus.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
VIDEOS = OUTILS.parent
sys.path.insert(0, str(OUTILS))
import poser_voix_multi as pvm  # noqa: E402

LUCIE = pvm.VOIX == "voix-lucie"   # 19-11 : accroches avec la voix de Lucie (VOIX=voix-lucie), config accroches-lucie.json
CFG = json.loads((OUTILS / ("accroches-lucie.json" if LUCIE else "accroches.json")).read_text(encoding="utf-8"))
VMAX = 1.12
CHAINE = ("highpass=f=85,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,"
          "deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3")
B1 = VIDEOS / "B001-ardoise/_travail/v3/voix"
B2 = VIDEOS / "B002-ardoise/_travail/voix"


def run(*a, cwd=None):
    subprocess.run(list(a), check=True, cwd=cwd)


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def phrases_emilie(f):
    t = re.sub(r"\[[^\]]+\]\s*", "", Path(f).read_text(encoding="utf-8")).strip()
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", t) if x.strip()]


def base(c):
    """Morceaux de la version validée : [fichier, t0, t1, pos, texte, tempo, wav_levres, d_levres], vidéo, durée, texte."""
    if c in ("B001", "B002") and LUCIE:   # 20-11 : créas 1-2 refaites avec Lucie (voix_lucie_b001_b002.py)
        D = VIDEOS / f"{c}-ardoise/_travail/voix-lucie"
        prise = D / f"lucie-{c.lower()}-prise1.mp3"
        pl = json.loads((D / "placement-final.json").read_text(encoding="utf-8"))
        txt = [l.strip() for l in (D / "script-final.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
        pieces = [[str(prise), a, e, pos, None, 1.0, None, None] for a, e, pos in pl]
        video = VIDEOS / ("B001-ardoise/tdn-B001-ardoise-v3.mp4" if c == "B001" else "B002-ardoise/tdn-B002-ardoise.mp4")
        return pieces, video, (25.8 if c == "B001" else 41.0), txt
    if c == "B001":
        prise = B1 / "emilie-v4-s6-sim94-texte2-prise2.mp3"
        pl = json.loads((B1 / "placement-texte2.json").read_text())
        txt = phrases_emilie(B1 / "script-emilie-v2.txt")
        # le script v2 a 9 phrases et le placement 7 morceaux : on garde l'ordre des morceaux, le texte vient du script
        pieces = [[str(prise), a, e, pos, None, 1.0, None, None] for a, e, pos in pl]
        return pieces, VIDEOS / "B001-ardoise/tdn-B001-ardoise-v3.mp4", 25.8, txt
    if c == "B002":
        prise = B2 / "emilie-b002-v2-prise2.mp3"
        pl = json.loads((B2 / "placement-b002.json").read_text())
        txt = phrases_emilie(B2 / "script-emilie-b002-v2.txt")
        pieces = [[str(prise), a, e, pos, None, 1.0, None, None] for a, e, pos in pl]
        return pieces, VIDEOS / "B002-ardoise/tdn-B002-ardoise.mp4", 41.0, txt
    D = VIDEOS / f"{c}-ardoise/_travail/{pvm.VOIX}"
    pl = json.loads((D / "placement-final.json").read_text(encoding="utf-8"))
    pieces = []
    for p in pl:
        fichier = str(pvm.dossier(p[0]) / f"{p[0]}-prise1.mp3")
        if len(p) > 5 and p[5]:
            pieces.append([fichier, p[1], p[2], p[3], p[4], 1.0, p[5], p[6]])
        else:
            pieces.append([fichier, p[1], p[2], p[3], p[4], p[7] if len(p) > 7 else 1.0, None, None])
    video = VIDEOS / f"{c}-ardoise/{c}-version-finale{'-femme-ia' if LUCIE else ''}.mp4"
    return pieces, video, pvm.CREAS[c]["duree"], [p[4] for p in pl]


def rendre(pieces, duree_v, sortie):
    fichiers = sorted({p[0] for p in pieces if not p[6]} | {p[6] for p in pieces if p[6]})
    entree = []
    for f in fichiers: entree += ["-i", f]
    filtres, noms = [], ""
    for i, (f, a, e, pos, _, tempo, wav, dl) in enumerate(pieces):
        if wav:
            ms = int(round(pos * 1000))
            filtres.append(f"[{fichiers.index(wav)}:a]aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0.0, dl - 0.04):.3f}:d=0.04,"
                           f"adelay={ms}|{ms}[p{i}]")
        else:
            s = max(0.0, a - 0.04); d = round(e + 0.10 - s, 3); ms = int(round(max(0.0, pos - (a - s) / tempo) * 1000))
            filtres.append(f"[{fichiers.index(f)}:a]atrim=start={s:.3f}:duration={d},asetpts=PTS-STARTPTS,atempo={tempo:.4f},"
                           f"aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d / tempo - 0.04:.3f}:d=0.04,adelay={ms}|{ms}[p{i}]")
        noms += f"[p{i}]"
    n = len(fichiers)
    fc = (";".join(filtres) + f";{noms}amix=inputs={len(pieces)}:normalize=0:duration=longest,{CHAINE},apad=whole_dur={duree_v}[v];"
          f"[{n}:a]highpass=f=80,lowpass=f=3000,volume=-30dB[b];"
          f"[v][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{duree_v}[out]")
    run("ffmpeg", "-y", "-v", "error", *entree, "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude=0.02:d={duree_v}:r=48000",
        "-filter_complex", fc, "-map", "[out]", "-ar", "48000", str(sortie))


def resserrer(pieces):
    """Accroche plus courte que la phrase d'origine : la suite avance (Raji 17-11 : jamais de blanc, ça doit tout le temps
    parler). Les phrases libres jusqu'à la prochaine phrase calée sur les lèvres (ou jusqu'à la fin de la série) sont
    réparties à blancs égaux, avec un ralenti de 6 % au plus si le blanc reste long. Rien ne bouge si le blanc est déjà court."""
    dur = lambda q: q[7] if q[6] else (q[2] - q[1]) / q[5]
    fin_h = pieces[0][3] + dur(pieces[0])
    if pieces[1][6] or pieces[1][3] - fin_h <= 0.45:
        return pieces
    j = next((i for i in range(1, len(pieces)) if pieces[i][6]), len(pieces))
    run = list(range(1, j))
    E = pieces[j][3] if j < len(pieces) else pieces[run[-1]][3] + dur(pieces[run[-1]])
    g = len(run) + (1 if j < len(pieces) else 0)
    T = sum(dur(pieces[i]) for i in run)
    if (E - fin_h - T) / g > 0.42:
        f = min(1.06, max(1.0, (E - fin_h - g * 0.35) / T))
        for i in run: pieces[i][5] = pieces[i][5] / f
        T = sum(dur(pieces[i]) for i in run)
    gap = (E - fin_h - T) / g
    x = fin_h
    for i in run:
        x += gap; pieces[i][3] = round(x, 3); x += dur(pieces[i])
    print(f"  suite avancée : blancs de {gap:.2f} s sur {len(run)} phrases")
    return pieces


def serrer(q, debut=True):
    """Ramène un morceau libre [fichier, a, e, pos, ...] à ses mots (+0,06 s avant, +0,10 s après), d'après `<prise>-mots.json`.
    Le début des mots garde sa place dans la vidéo (pos décalé d'autant). debut=False : seule la fin est resserrée."""
    m = Path(q[0]).with_name(Path(q[0]).stem + "-mots.json")
    if q[6] or not m.exists(): return q
    mots = [w for w in json.loads(m.read_text(encoding="utf-8")) if q[1] <= (w[0] + w[1]) / 2 <= q[2]]
    if not mots: return q
    a2 = max(q[1], mots[0][0] - 0.06) if debut else q[1]
    e2 = min(q[2], mots[-1][1] + 0.10)
    q[3] = round(q[3] + (a2 - q[1]) / q[5], 3); q[1], q[2] = a2, e2
    return q


def pousser(pieces, duree_v):
    """Accroche plus longue que la phrase d'origine (Raji 17-11 : « t'as aucune raison » de la raccourcir ni de l'accélérer) :
    elle garde sa vitesse naturelle et c'est la suite qui recule. Chaque phrase libre commence à sa place d'origine ou, si la
    précédente déborde, juste après elle (son blanc d'origine, 0,22 s au plus) : le décalage se résorbe dans les blancs
    suivants. Si la série bute sur la prochaine phrase calée sur les lèvres (ou sur la fin de la vidéo), toute la série
    accélère du même facteur, 5 % au plus."""
    dur = lambda q, f=1.0: q[7] if q[6] else (q[2] - q[1]) / (q[5] * f)
    fin_h = pieces[0][3] + dur(pieces[0])
    if pieces[1][6] or fin_h + 0.12 <= pieces[1][3]:
        return pieces
    j = next((i for i in range(1, len(pieces)) if pieces[i][6]), len(pieces))
    borne = pieces[j][3] - 0.12 if j < len(pieces) else duree_v - 0.15
    orig = [q[3] for q in pieces]
    blanc = {1: 0.22}
    for i in range(2, j):
        blanc[i] = min(0.22, max(0.12, orig[i] - (orig[i - 1] + dur(pieces[i - 1]))))

    def placer(f):
        x, pos = fin_h, {}
        for i in range(1, j):
            pos[i] = max(orig[i], x + blanc[i]); x = pos[i] + dur(pieces[i], f)
        return pos, x

    f = 1.0
    pos, fin = placer(f)
    while fin > borne and f < 1.05:
        f = round(f + 0.005, 3); pos, fin = placer(f)
    if fin > borne + 1e-6:
        # 20-11 (B004 h2 Lucie : 0,27 s de trop, deux voix en même temps sur la phrase calée sur les lèvres) : les morceaux sont
        # coupés au milieu des silences (decouper.py) ; on retire le blanc qu'ils traînent avant et après leurs mots (temps des
        # mots de la prise), les mots restent entiers. Puis même calcul : blancs de 0,12 à 0,22 s, vitesse +5 % au plus.
        fin_h = serrer(pieces[0], debut=False)[3] + dur(pieces[0])
        for i in range(1, j): serrer(pieces[i])
        orig = [q[3] for q in pieces]
        for i in range(2, j):
            blanc[i] = min(0.22, max(0.12, orig[i] - (orig[i - 1] + dur(pieces[i - 1]))))
        borne += 0.10   # la fin d'un morceau resserré = dernier mot + 0,10 s de silence : le blanc réel reste >= 0,12 s
        f = 1.0; pos, fin = placer(f)
        while fin > borne and f < 1.05:
            f = round(f + 0.005, 3); pos, fin = placer(f)
        print("  blancs des morceaux retirés (mots entiers)")
        if fin > borne + 1e-6:
            # 20-11 (B004 h2 refaite avec Lucie, 0,17 s de trop après le resserrage) : un morceau resserré porte déjà 0,16 s
            # de silence autour de ses mots (0,06 avant + 0,10 après) ; les blancs ajoutés descendent jusqu'à 0,04 s, soit un
            # silence réel de 0,20 s au moins entre deux phrases. On garde le plus grand blanc qui tient, vitesse +5 % au plus.
            for b in [x / 100 for x in range(11, 3, -1)]:
                for i in range(1, j): blanc[i] = min(blanc[i], b)
                f = 1.0; pos, fin = placer(f)
                while fin > borne and f < 1.05:
                    f = round(f + 0.005, 3); pos, fin = placer(f)
                if fin <= borne + 1e-6: break
            print(f"  blancs ajoutés réduits à {b:.2f} s (silence réel {b + 0.16:.2f} s)")
    for i in range(1, j):
        pieces[i][3] = round(pos[i], 3); pieces[i][5] = pieces[i][5] * f
    recul = max(pos[i] - orig[i] for i in range(1, j))
    print(f"  suite reculée : {recul:.2f} s au plus, vitesse de la suite x{f:.3f}, fin {fin:.2f} s / borne {borne:.2f} s"
          f"{' ⚠ DÉBORDE' if fin > borne + 1e-6 else ''}")
    return pieces


def copie_tel(final):
    d = duree(final); kb = int(6.3 * 8192 / d) - 130
    run("ffmpeg", "-y", "-v", "error", "-i", str(final), "-c:v", "libx264", "-b:v", f"{kb}k", "-maxrate", f"{kb}k",
        "-bufsize", f"{2 * kb}k", "-c:a", "aac", "-b:a", "96k", str(final.with_name(final.stem + "-tel.mp4")))


def accroche(c, k):
    A = VIDEOS / f"{c}-ardoise/_travail/{'accroches-lucie' if LUCIE else 'accroches'}"
    qui = "lucie" if LUCIE else ("max" if CFG[c]["voix"].startswith("Max") else "emilie")
    prise = A / f"{qui}-{c.lower()}-h{k}-prise1.mp3"
    run(sys.executable, "-I", "-X", "utf8", str(OUTILS / "decouper.py"), str(prise), str(A / f"script-h{k}.txt"))
    morceaux = json.loads(prise.with_name(prise.stem + "-morceaux.json").read_text(encoding="utf-8"))
    h0, h1, htxt = morceaux[0]
    pieces, video, duree_v, textes = base(c)
    pos = pieces[0][3]; d = h1 - h0
    tempo, alerte = 1.0, False   # vitesse naturelle : une accroche longue fait reculer la suite (pousser)
    pieces[0] = [str(prise), h0, h1, pos, htxt, tempo, None, None]
    # 20-11, Raji : « tu ne peux pas passer du hook à un truc qui ne suit pas la phrase du hook ». Si le hook a sa propre 2e
    # phrase (« suites » de la config), on prend celle de la prise du hook (même prise, l'intonation enchaîne), au rythme de
    # la 2e phrase de la créa ; tout le reste de la créa ne change pas.
    suite = CFG[c].get("suites", {}).get(str(k))
    if suite:
        assert not pieces[1][6], f"{c} : la 2e phrase est calée sur les lèvres, on ne la remplace pas"
        s0, s1, stxt = morceaux[1]
        pieces[1] = [str(prise), s0, s1, pieces[1][3], stxt, pieces[1][5], None, None]
        textes = [textes[0], stxt] + list(textes[2:])
    pieces = resserrer(pieces)
    pieces = pousser(pieces, duree_v)
    voix = A / f"voix-h{k}.wav"
    rendre(pieces, duree_v, voix)
    lignes = [htxt] + textes[1:]
    script = A / f"script-final-h{k}.txt"; script.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    mots = A / f"mots-voix-h{k}.json"
    if mots.exists(): mots.unlink()
    ass = A / f"{c}-accroche-{k}.ass"
    if c == "B001":
        # placement au format de poser_voix.py (débuts des morceaux) pour recaler les mots après une pause
        pl = A / f"placement-h{k}.json"
        pl.write_text(json.dumps([[p[1], p[2], p[3]] for p in pieces]), encoding="utf-8")
        run(sys.executable, "-I", "-X", "utf8", "textes_concurrent.py", "--voix", str(voix), "--script", str(script),
            "--mots", str(mots), "--sortie", str(ass), "--placement", str(pl), cwd=B1)
        polices = B1 / "polices"
    else:
        run(sys.executable, "-I", "-X", "utf8", str(OUTILS / "sous_titres_concurrent.py"), "--preset", c, "--script", str(script),
            "--mots", str(mots), "--voix", str(voix), "--duree", str(duree_v), "--sortie", str(ass))
        polices = OUTILS / "polices"
    final = A / f"{c}-accroche-{k}.mp4"
    rel = os.path.relpath(polices, A).replace("\\", "/")
    run("ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(voix), "-map", "0:v", "-map", "1:a",
        "-vf", f"subtitles={ass.name}:fontsdir={rel}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", final.name, cwd=A)
    if c == "B002":
        brut = final.with_name(final.stem + "-sans-badge.mp4"); final.replace(brut)
        run(sys.executable, "-I", "-X", "utf8", "badge_black_friday.py", "JUSQU'À", "-39%", str(brut), str(final), "--petit-haut", cwd=B2)
    else:
        copie_tel(final)
    print(f"{c} accroche {k} : « {htxt} » {d:.2f} s, vitesse {tempo:.2f}{' ⚠ DÉPASSE LA FENÊTRE' if alerte else ''} -> {final.name}")


if __name__ == "__main__":
    c = sys.argv[1]
    for k in (sys.argv[2:] or ["1", "2", "3"]):
        accroche(c, int(k))
