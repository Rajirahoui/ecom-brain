r"""
Monte une créa ardoise avec sa voix calée et ses sous-titres façon concurrent, puis la comparaison côte à côte.

    python -I -X utf8 monter.py B003 ../B003-ardoise/B003-version-finale-v3.mp4

Sorties (B00N-ardoise/_travail/voix/) :
  apercu-B00N-voix-textes.mp4        la créa finale (720 x 1280, voix -14 LUFS, sous-titres incrustés)
  apercu-B00N-voix-textes-tel.mp4    copie légère pour le téléphone (< 7 Mo)
  comparaison-concurrent-vs-B00N.mp4 concurrent | nous, joué deux fois (son du concurrent, puis notre son)
"""
import os
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
VIDEOS = OUTILS.parent


def run(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def main(creat, video):
    D = VIDEOS / f"{creat}-ardoise/_travail" / os.environ.get("VOIX", "voix")   # 19-11 : VOIX=voix-lucie (voix de Lucie)
    video = Path(video).resolve()
    src = next((VIDEOS / f"{creat}-ardoise/_travail/source").glob("lekverk-*.mp4"))
    os.chdir(D)                                   # chemins relatifs pour le filtre subtitles (pas de « C: »)
    polices = os.path.relpath(OUTILS / "polices", D).replace("\\", "/")
    final = f"apercu-{creat}-voix-textes.mp4"
    run("-i", str(video), "-i", "voix-calee.wav", "-map", "0:v", "-map", "1:a",
        "-vf", f"subtitles={creat}-sous-titres.ass:fontsdir={polices}", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", final)
    d = duree(final)
    kbps = int(6.3 * 8192 / d) - 130
    run("-i", final, "-c:v", "libx264", "-b:v", f"{kbps}k", "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k",
        "-c:a", "aac", "-b:a", "96k", f"apercu-{creat}-voix-textes-tel.mp4")
    # comparaison : concurrent | nous, 720 x 1280 chacun réduits à 720 x 1280 / 2 de large ... 1440 x 1380 avec bandeau
    font = os.path.relpath(OUTILS / "polices" / "Poppins-Bold.ttf", D).replace("\\", "/")
    base = (f"[0:v]scale=720:1280,setsar=1,trim=0:{d},setpts=PTS-STARTPTS[a];[1:v]scale=720:1280,setsar=1[b];"
            f"[a][b]hstack,pad=1440:1380:0:100:black,"
            f"drawtext=fontfile={font}:text='CONCURRENT':x=360-tw/2:y=30:fontsize=44:fontcolor=white,"
            f"drawtext=fontfile={font}:text='NOUS ({creat})':x=1080-tw/2:y=30:fontsize=44:fontcolor=white")
    for i, (lab, son) in enumerate((("son du concurrent", "0:a"), ("notre son", "1:a"))):
        run("-i", str(src), "-i", final, "-filter_complex",
            base + f",drawtext=fontfile={font}:text='{lab}':x=1440-tw-20:y=1340:fontsize=28:fontcolor=yellow[v]",
            "-map", "[v]", "-map", son, "-t", f"{d}", "-c:v", "libx264", "-crf", "22", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", f"_cmp{i}.mp4")
    Path("_cmp.txt").write_text("file '_cmp0.mp4'\nfile '_cmp1.mp4'\n", encoding="utf-8")
    run("-f", "concat", "-safe", "0", "-i", "_cmp.txt", "-c", "copy", f"comparaison-concurrent-vs-{creat}.mp4")
    for f in ("_cmp0.mp4", "_cmp1.mp4", "_cmp.txt"): Path(f).unlink()
    for f in (final, f"apercu-{creat}-voix-textes-tel.mp4", f"comparaison-concurrent-vs-{creat}.mp4"):
        print(f, round(Path(f).stat().st_size / 1e6, 2), "Mo", round(duree(f), 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
