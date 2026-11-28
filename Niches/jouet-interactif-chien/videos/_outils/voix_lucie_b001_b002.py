r"""
Créas 1 et 2 : la voix de Lucie remplace celle d'Émilie (Raji 19-11 : « Lucie partout, créas 1-2 aussi » ; 20-11 ~01h20 :
« reprends le modèle de la voix qu'on a fait, tu as encore 10K de crédits, je te laisse tourner »).

Textes = ceux d'Émilie validés par Raji le 17-11, une ligne par morceau du placement d'Émilie (9 phrases chacune). Seule
retouche (règle du 19-11 « il faut un mot entre », pas de phrase sans verbe) : créa 1 phrase 3 « Un cadeau pour… » ->
« C'est un cadeau pour…, avec de la place… », phrase 8 « c'était à moins vingt-cinq pour cent ».

    python -X utf8 voix_lucie_b001_b002.py B001|B002

Étapes : prise ElevenLabs (el_prise.py, Chrome 9300) -> decouper.py -> placement : chaque phrase de Lucie, ramenée à ses
mots, commence là où commençait celle d'Émilie (images inchangées) ; si la précédente déborde, 0,15 s après elle ; si le
blanc dépasse 0,35 s (règle « pas de silences »), elle avance de 0,6 s au plus -> poser_voix.py de la créa -> textes /
sous-titres façon concurrent (B001 : textes_concurrent.py ; B002 : sous_titres_concurrent.py preset B002 + badge Black
Friday) -> `B00N-ardoise/_travail/voix-lucie/apercu-B00N-voix-textes.mp4` (+ -tel).
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
VIDEOS = OUTILS.parent
PY = sys.executable

TEXTES = {
    "B001": [
        "[excited] Mais c'est pas génial, ça ?",
        "[happy] Avec l'ardoise lumineuse Tildane, l'enfant dessine en couleurs et voit ses propres dessins s'allumer.",
        "[warmly] C'est un cadeau pour les petits artistes, avec de la place pour les grandes idées, sans aucun écran.",
        "[playfully] Et le mieux ?",
        "On efface, on redessine.",
        "Encore et encore.",
        "[cheerfully] Sept feutres sont inclus, alors l'enfant peut s'y mettre tout de suite.",
        "[casually] Et en ce moment, c'est l'offre de Noël : jusqu'à moins cinquante pour cent.",  # 28-11 (Raji) : avant « La dernière fois que j'ai regardé, c'était à moins vingt-cinq pour cent. »
        "[cheerfully] Cliquez sur Acheter et profitez-en avant qu'elle se termine.",  # 28-11 (Raji) : avant « …et voyez si l'offre tient toujours. »
    ],
    "B002": [
        "[excited] Voici l'un de mes cinq cadeaux préférés, un cadeau auquel on ne peut pas résister.",
        "[happy] C'est une ardoise transparente, qui est livrée avec sept feutres acryliques.",
        "[warmly] L'ardoise s'illumine, ce qui donne à l'encre un très bel effet néon.",
        "[cheerfully] Elle est parfaite pour dessiner, et elle garde les enfants occupés, loin des écrans.",
        "[casually] Elle fonctionne avec le câble USB fourni, et l'ardoise peut aussi s'essuyer.",
        "[happy] Les enfants peuvent donc l'utiliser à volonté.",
        "[playfully] Elle est aussi top pour jouer, et même pour réviser ses tables.",
        "[cheerfully] Elle existe aussi en deux versions différentes, avec sept ou quatorze feutres, et en plus, vous recevez le support inclus.",
        "[warmly] Alors si vous voulez vous en procurer une, pour vous-même ou pour vos enfants, j'ai mis le lien juste ici, en dessous.",
    ],
}
CFG = {
    "B001": dict(ancien=VIDEOS / "B001-ardoise/_travail/v3/voix", placement="placement-texte2.json", duree=25.8,
                 video=VIDEOS / "B001-ardoise/tdn-B001-ardoise-v3.mp4"),
    "B002": dict(ancien=VIDEOS / "B002-ardoise/_travail/voix", placement="placement-b002.json", duree=41.0,
                 video=VIDEOS / "B002-ardoise/tdn-B002-ardoise.mp4"),
}


def run(*a, cwd=None):
    subprocess.run([str(x) for x in a], check=True, cwd=cwd)


def placer(c, D, prise):
    morceaux = json.loads(prise.with_name(prise.stem + "-morceaux.json").read_text(encoding="utf-8"))
    mots = json.loads(prise.with_name(prise.stem + "-mots.json").read_text(encoding="utf-8"))
    ancien = json.loads((CFG[c]["ancien"] / CFG[c]["placement"]).read_text(encoding="utf-8"))
    assert len(morceaux) == len(ancien), f"{len(morceaux)} morceaux pour {len(ancien)} places"
    pl, fin, rapport = [], None, []
    for i, ((a, e, txt), (_, _, pos)) in enumerate(zip(morceaux, ancien)):
        # 20-11 : les bornes de decouper.py sont posées sur les vraies pauses du son ; les ramener aux mots whisper (en retard au
        # début, en avance à la fin) recoupait l'attaque des mots (créa 1 : « Encore », 90 ms). On les garde telles quelles.
        a2, e2 = a, e
        s = pos
        if fin is not None:
            s = max(s, fin + 0.15)
            if s - fin > 0.35: s = max(fin + 0.30, pos - 0.6)
        rapport.append(f"  {i + 1}. {s:6.2f}-{s + e2 - a2:6.2f} (Émilie {pos:6.2f}){'' if fin is None else f', blanc {s - fin:.2f}'}  {txt[:50]}")
        pl.append([round(a2, 3), round(e2, 3), round(s, 3)]); fin = s + (e2 - a2)
    limite = CFG[c]["duree"] - 0.15
    if fin > limite:
        # 20-11 (créa 2 : Lucie plus lente qu'Émilie sur les 2 dernières phrases, 0,24 s après la fin de la vidéo) : passe
        # arrière, chaque phrase commence au plus tard à « début de la suivante - 0,15 s - sa durée ».
        tard = limite
        for q in reversed(pl):
            q[2] = round(min(q[2], tard - (q[1] - q[0])), 3); tard = q[2] - 0.15
        for i, q in enumerate(pl):
            rapport.append(f"  -> {i + 1}. {q[2]:6.2f} (Émilie {ancien[i][2]:6.2f}, avance {max(0.0, ancien[i][2] - q[2]):.2f} s)")
        fin = pl[-1][2] + pl[-1][1] - pl[-1][0]
    print("\n".join(rapport))
    print(f"  fin de la voix {fin:.2f} s / vidéo {CFG[c]['duree']} s{'  ⚠ DÉBORDE' if fin > CFG[c]['duree'] - 0.1 else ''}")
    (D / "placement-final.json").write_text(json.dumps(pl), encoding="utf-8")
    return pl


def main(c):
    D = VIDEOS / f"{c}-ardoise/_travail/voix-lucie"; D.mkdir(parents=True, exist_ok=True)
    script = D / f"script-lucie-{c.lower()}.txt"; script.write_text("\n".join(TEXTES[c]) + "\n", encoding="utf-8")
    prise = D / f"lucie-{c.lower()}-prise1.mp3"
    if not prise.exists():
        run(PY, OUTILS / "el_prise.py", "Lucie - Support Agent", script, prise)
    run(PY, "-I", "-X", "utf8", OUTILS / "decouper.py", prise, script)
    placer(c, D, prise)
    voix = D / "voix-calee.wav"
    run(PY, "-I", CFG[c]["ancien"] / "poser_voix.py", prise, D / "placement-final.json", voix)
    final_txt = D / "script-final.txt"
    final_txt.write_text("\n".join(re.sub(r"\[[^\]]+\]\s*", "", l).strip() for l in TEXTES[c]) + "\n", encoding="utf-8")
    mots = D / "mots-voix-calee.json"
    if mots.exists(): mots.unlink()
    ass = D / f"{c}-textes.ass"
    if c == "B001":
        run(PY, "-I", "-X", "utf8", "textes_concurrent.py", "--voix", voix, "--script", final_txt, "--mots", mots,
            "--sortie", ass, "--placement", D / "placement-final.json", cwd=CFG[c]["ancien"])
        polices = CFG[c]["ancien"] / "polices"
    else:
        run(PY, "-I", "-X", "utf8", OUTILS / "sous_titres_concurrent.py", "--preset", c, "--script", final_txt, "--mots", mots,
            "--voix", voix, "--placement", D / "placement-final.json", "--duree", CFG[c]["duree"], "--sortie", ass)
        polices = OUTILS / "polices"
    final = D / f"apercu-{c}-voix-textes.mp4"
    brut = D / (f"apercu-{c}-voix-textes-sans-badge.mp4" if c == "B002" else final.name)
    rel = os.path.relpath(polices, D).replace("\\", "/")
    run("ffmpeg", "-y", "-v", "error", "-i", CFG[c]["video"], "-i", voix, "-map", "0:v", "-map", "1:a",
        "-vf", f"subtitles={ass.name}:fontsdir={rel}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", brut.name, cwd=D)
    if c == "B002":
        run(PY, "-I", "-X", "utf8", "badge_black_friday.py", "JUSQU'À", "-39%", brut, final, "--petit-haut", cwd=CFG[c]["ancien"])
    if True:   # copie téléphone (toujours refaite : le badge peut en écrire une plus ancienne)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(final)],
                                   capture_output=True, text=True).stdout)
        kb = int(6.3 * 8192 / dur) - 130
        run("ffmpeg", "-y", "-v", "error", "-i", final, "-c:v", "libx264", "-b:v", f"{kb}k", "-maxrate", f"{kb}k",
            "-bufsize", f"{2 * kb}k", "-c:a", "aac", "-b:a", "96k", final.with_name(final.stem + "-tel.mp4"))
    m = json.loads(mots.read_text(encoding="utf-8")) if mots.exists() else []
    print("ENTENDU :", " ".join(w[-1] for w in m))
    print("->", final)


if __name__ == "__main__":
    main(sys.argv[1])
