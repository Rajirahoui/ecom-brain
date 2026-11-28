r"""
Créa 1 (B001), 28-11 : nouvelle fin pour Noël (Raji). Les phrases 1 à 7 ne changent pas (mêmes morceaux, mêmes places, mêmes
prises qu'au 20-11). Les phrases 8 et 9 viennent d'une prise Lucie neuve, `B001-ardoise/_travail/voix-noel/lucie-b001-noel-p89-prise1.mp3` :
    8. « Et en ce moment, c'est l'offre de Noël : jusqu'à moins cinquante pour cent. »
    9. « Cliquez sur Acheter et profitez-en avant qu'elle se termine. »

Placement (règle de Raji, 28-11) : chaque phrase commence là où commençait l'ancienne ; pas de blanc de plus de 0,35 s ; pas de
chevauchement ; fin au plus tard 0,15 s avant la fin de la vidéo (25,8 s). Si ça déborde, les phrases 8-9 accélèrent (x1,2 au plus) ;
la vidéo n'est jamais coupée.

Trois versions, seul le hook change : complète (`voix-lucie/placement-final.json`), hook 2 et hook 3 (morceaux recalculés comme
`monter_accroches.py` le 20-11, contrôlés contre `accroches-lucie/placement-h2|h3.json`).

    VOIX=voix-lucie python -I -X utf8 voix_b001_noel.py controle   # refait les 3 voix du 20-11 et mesure l'écart
    VOIX=voix-lucie python -I -X utf8 voix_b001_noel.py            # nouvelle fin : voix, sous-titres, musique -34 dB, 4:5
Sorties : `B001-ardoise/_travail/voix-noel/B001-{1-complete,2-hook2,3-hook3}-noel.mp4` (720 x 1280) et
`_fils-4x5/noel/B001-…-noel-4x5.mp4` (720 x 900, recadrage y=190 comme avant).
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
VIDEOS = OUTILS.parent
sys.path.insert(0, str(OUTILS))
assert os.environ.get("VOIX") == "voix-lucie", "lancer avec VOIX=voix-lucie (voix de Lucie, comme le 20-11)"
import monter_accroches as ma  # noqa: E402

B1 = VIDEOS / "B001-ardoise/_travail/v3/voix"
LUCIE = VIDEOS / "B001-ardoise/_travail/voix-lucie"
ACC = VIDEOS / "B001-ardoise/_travail/accroches-lucie"
NOEL = VIDEOS / "B001-ardoise/_travail/voix-noel"
PRISE = NOEL / "lucie-b001-noel-p89-prise1.mp3"
DUREE = 25.8
FIN_MAX = DUREE - 0.15
BLANC_MAX, BLANC_MIN = 0.35, 0.15
MUSIQUE = VIDEOS / "_musiques/gemini-crea2-v1.mp4"
VIDEO = VIDEOS / "B001-ardoise/tdn-B001-ardoise-v3.mp4"
VERSIONS = {"1-complete": None, "2-hook2": 2, "3-hook3": 3}
GARDER_VOIX = "--garder-voix" in sys.argv   # refaire sous-titres et vidéo sans re-rendre la voix (bruit de fond tiré au hasard)


def pcm(f):
    import numpy as np
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32)


def ecart_db(a, b):
    """Écart entre deux rendus, en dB sous le signal : global et pire fenêtre de 100 ms (le bruit de fond `anoisesrc` est tiré
    au hasard à chaque rendu, donc jamais deux fichiers identiques au bit près ; une phrase déplacée donnerait ~0 dB)."""
    import numpy as np
    x, y = pcm(a), pcm(b); n = min(len(x), len(y)); x, y = x[:n], y[:n]
    g = 20 * np.log10(np.sqrt(((x - y) ** 2).mean()) / np.sqrt((y ** 2).mean()))
    w = 4800; m = n // w * w
    dx = np.sqrt(((x[:m] - y[:m]) ** 2).reshape(-1, w).mean(1)); ry = np.sqrt((y[:m] ** 2).reshape(-1, w).mean(1))
    parle = ry > ry.max() * 0.1
    pire = 20 * np.log10((dx[parle] / ry[parle]).max())
    return g, pire


def rendre_complete(pieces, sortie):
    """Chaîne de `v3/voix/poser_voix.py` (version complète du 20-11 : pas d'atempo, rééchantillonnage APRÈS le mélange),
    étendue à plusieurs prises. Une phrase accélérée (tempo != 1) passe par atempo."""
    fichiers = sorted({q[0] for q in pieces})
    entree = [x for f in fichiers for x in ("-i", f)]
    filtres, noms = [], ""
    for i, (f, a, e, pos, _, tempo, _, _) in enumerate(pieces):
        s = max(0.0, a - 0.04); d = round(e + 0.10 - s, 3); ms = int(round(max(0.0, pos - (a - s) / tempo) * 1000))
        at = f"atempo={tempo:.4f}," if abs(tempo - 1.0) > 1e-9 else ""
        filtres.append(f"[{fichiers.index(f)}:a]atrim=start={s:.3f}:duration={d},asetpts=PTS-STARTPTS,{at}"
                       f"afade=t=in:d=0.02,afade=t=out:st={d / tempo - 0.04:.3f}:d=0.04,adelay={ms}|{ms}[p{i}]")
        noms += f"[p{i}]"
    n = len(fichiers)
    fc = (";".join(filtres) + f";{noms}amix=inputs={len(pieces)}:normalize=0:duration=longest,"
          f"aresample=48000,{ma.CHAINE},apad=whole_dur={DUREE}[v];"
          f"[{n}:a]highpass=f=80,lowpass=f=3000,volume=-30dB[n];"
          f"[v][n]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:{DUREE}[out]")
    ma.run("ffmpeg", "-y", "-v", "error", *entree, "-f", "lavfi", "-i", f"anoisesrc=color=pink:amplitude=0.02:d={DUREE}:r=48000",
           "-filter_complex", fc, "-map", "[out]", "-ar", "48000", str(sortie))


def rendu(k, pieces, sortie):
    """Version complète : chaîne de poser_voix.py ; hooks : monter_accroches.rendre (comme le 20-11)."""
    if k is None:
        rendre_complete(pieces, sortie)
    else:
        ma.rendre(pieces, DUREE, sortie)


def morceaux_20_11(k):
    """Morceaux de la version publiée le 20-11 (complète si k est None, sinon hook k), textes affichés."""
    pieces, _, _, textes = ma.base("B001")
    if k is None:
        return pieces, list(textes)
    prise = ACC / f"lucie-b001-h{k}-prise1.mp3"
    mx = json.loads(prise.with_name(prise.stem + "-morceaux.json").read_text(encoding="utf-8"))
    h0, h1, htxt = mx[0]
    pieces[0] = [str(prise), h0, h1, pieces[0][3], htxt, 1.0, None, None]
    if ma.CFG["B001"].get("suites", {}).get(str(k)):
        s0, s1, stxt = mx[1]
        pieces[1] = [str(prise), s0, s1, pieces[1][3], stxt, pieces[1][5], None, None]
        textes = [textes[0], stxt] + list(textes[2:])
    pieces = ma.pousser(ma.resserrer(pieces), DUREE)
    pl = [[q[1], q[2], q[3]] for q in pieces]
    ref = json.loads((ACC / f"placement-h{k}.json").read_text(encoding="utf-8"))
    assert all(abs(x - y) < 1e-6 for a, b in zip(pl, ref) for x, y in zip(a, b)) and len(pl) == len(ref), \
        f"hook {k} : morceaux recalculés différents de placement-h{k}.json"
    return pieces, [htxt] + list(textes[1:])


def nouvelle_fin(pieces):
    """Remplace les morceaux 8 et 9 par la prise de Noël, placés selon la règle de Raji. Renvoie le rapport."""
    mx = json.loads(PRISE.with_name(PRISE.stem + "-morceaux.json").read_text(encoding="utf-8"))
    assert len(mx) == 2, mx
    dur = lambda q: (q[2] - q[1]) / q[5]
    fin7 = pieces[6][3] + dur(pieces[6])
    anc8, anc9 = pieces[7][3], pieces[8][3]
    for t in [1.0] + [round(1.1 + i / 100, 2) for i in range(11)]:
        q8 = [str(PRISE), mx[0][0], mx[0][1], anc8, mx[0][2], t, None, None]
        q9 = [str(PRISE), mx[1][0], mx[1][1], anc9, mx[1][2], t, None, None]
        if q8[3] - fin7 > BLANC_MAX:
            q8[3] = round(fin7 + BLANC_MAX, 3)
        fin8 = q8[3] + dur(q8)
        q9[3] = round(max(q9[3], fin8 + BLANC_MIN), 3)
        if q9[3] - fin8 > BLANC_MAX:
            q9[3] = round(fin8 + BLANC_MAX, 3)
        fin9 = q9[3] + dur(q9)
        if fin9 <= FIN_MAX:
            break
    else:
        raise SystemExit(f"phrases 8-9 trop longues même à x1,2 : fin {fin9:.2f} s > {FIN_MAX:.2f} s")
    pieces[7], pieces[8] = q8, q9
    return (f"7 finit {fin7:.2f} | 8 : {q8[3]:.2f}-{fin8:.2f} (ancienne {anc8:.2f}, blanc {q8[3] - fin7:.2f}) | "
            f"9 : {q9[3]:.2f}-{fin9:.2f} (ancienne {anc9:.2f}, blanc {q9[3] - fin8:.2f}) | vitesse x{t:.2f} | "
            f"fin {fin9:.2f} s / {FIN_MAX:.2f} max")


def controle():
    ok = True
    for nom, k in VERSIONS.items():
        pieces, _ = morceaux_20_11(k)
        sortie = NOEL / f"_controle-{nom}.wav"
        rendu(k, pieces, sortie)
        ref = LUCIE / "voix-calee.wav" if k is None else ACC / f"voix-h{k}.wav"
        g, pire = ecart_db(sortie, ref)
        bon = g < -25 and pire < -15
        print(f"{nom} : écart avec le 20-11 {g:.1f} dB, pire fenêtre parlée {pire:.1f} dB -> {'MÊME VOIX' if bon else 'DIFFÉRENTE'}")
        ok &= bool(bon)
        sortie.unlink()
    return 0 if ok else 1


def recoller_ass(ancien, neuf, debut8):
    """Sous-titres des phrases 1 à 7 = ceux du 20-11, tels quels (whisper relancé sur tout le son les décale de ±0,02 s et
    regroupe parfois autrement) ; à partir de la phrase 8 = les nouveaux. Étiquettes : celles du nouveau fichier (mêmes temps)."""
    def t(l):
        h, m, x = l.split(",", 3)[1].split(":"); return int(h) * 3600 + int(m) * 60 + float(x)
    va = ancien.read_text(encoding="utf-8-sig").splitlines(); vn = neuf.read_text(encoding="utf-8-sig").splitlines()
    i_a = next(i for i, l in enumerate(va) if l.startswith("Dialogue:")); i_n = next(i for i, l in enumerate(vn) if l.startswith("Dialogue:"))
    assert va[:i_a][1:] == vn[:i_n][1:], "en-têtes .ass différents"
    mot = lambda l: l.split(",", 4)[3] == "Mot"
    avant = [l for l in va[i_a:] if l.startswith("Dialogue:") and mot(l) and t(l) < debut8 - 0.05]
    apres = [l for l in vn[i_n:] if l.startswith("Dialogue:") and mot(l) and t(l) >= debut8 - 0.05]
    etq_a = [l for l in va[i_a:] if l.startswith("Dialogue:") and not mot(l)]
    etq_n = [l for l in vn[i_n:] if l.startswith("Dialogue:") and not mot(l)]
    assert etq_a == etq_n, "étiquettes différentes du 20-11"
    fin_a = avant[-1].split(",", 3)[2]
    h, m, x = fin_a.split(":"); assert int(h) * 3600 + int(m) * 60 + float(x) <= t(apres[0]) + 1e-6, "chevauchement au raccord"
    neuf.write_text("\n".join(vn[:i_n] + avant + apres + etq_n) + "\n", encoding="utf-8-sig")
    return len(avant), len(apres)


def main():
    rapport = []
    for nom, k in VERSIONS.items():
        pieces, textes = morceaux_20_11(k)
        rapport.append(f"{nom} : " + nouvelle_fin(pieces))
        lignes = list(textes[:7]) + [pieces[7][4], pieces[8][4]]
        assert len(lignes) == 9
        voix = NOEL / f"voix-{nom}.wav"
        if not (GARDER_VOIX and voix.exists()):
            rendu(k, pieces, voix)
        script = NOEL / f"script-final-{nom}.txt"
        script.write_text("\n".join(lignes) + "\n", encoding="utf-8")
        pl = NOEL / f"placement-{nom}.json"
        pl.write_text(json.dumps([[q[1], q[2], q[3]] for q in pieces]), encoding="utf-8")
        mots = NOEL / f"mots-voix-{nom}.json"
        if mots.exists():
            mots.unlink()
        ass = NOEL / f"B001-{nom}-noel.ass"
        ma.run(sys.executable, "-I", "-X", "utf8", "textes_concurrent.py", "--voix", str(voix), "--script", str(script),
               "--mots", str(mots), "--sortie", str(ass), "--placement", str(pl), cwd=B1)
        ancien_ass = LUCIE / "B001-textes.ass" if k is None else ACC / f"B001-accroche-{k}.ass"
        na, nn = recoller_ass(ancien_ass, ass, pieces[7][3])
        rapport.append(f"  sous-titres : {na} mots du 20-11 (phrases 1-7) + {nn} nouveaux (phrases 8-9)")
        rel = os.path.relpath(B1 / "polices", NOEL).replace("\\", "/")
        sans = NOEL / f"B001-{nom}-noel-sans-musique.mp4"
        ma.run("ffmpeg", "-y", "-v", "error", "-i", str(VIDEO), "-i", str(voix), "-map", "0:v", "-map", "1:a",
               "-vf", f"subtitles={ass.name}:fontsdir={rel}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "192k", "-shortest", sans.name, cwd=NOEL)
        final = NOEL / f"B001-{nom}-noel.mp4"
        ma.run(sys.executable, "-X", "utf8", str(OUTILS / "ajouter_musique.py"), str(sans), str(MUSIQUE), "-34", str(final), "8")
        f45 = VIDEOS / "_fils-4x5/noel" / f"B001-{nom}-noel-4x5.mp4"
        f45.parent.mkdir(exist_ok=True)
        ma.run("ffmpeg", "-y", "-v", "error", "-i", str(final), "-vf", "crop=720:900:0:190", "-c:v", "libx264", "-crf", "18",
               "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(f45))
        print("->", final, "|", f45)
    (NOEL / "rapport-placement.txt").write_text("\n".join(rapport) + "\n", encoding="utf-8")
    print("\n".join(rapport))


if __name__ == "__main__":
    raise SystemExit(controle() if sys.argv[1:] == ["controle"] else main())  # main accepte --garder-voix
