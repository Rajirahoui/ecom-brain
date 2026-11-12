"""W2 : prépare les morceaux pour Wan 2.7 Video Edit (plans continus, 30 i/s, 540x960, piste son muette).
Les plans de moins de 2 s sont rallongés en aller-retour (on ne garde ensuite que les images d'origine).
Usage : python3 preparer.py <dossier_frames_gif> <durees.json>  -> morceaux/<nom>.mp4 + morceaux/plan.json"""
import json, os, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
FR, DU = sys.argv[1], json.load(open(sys.argv[2]))
OUT = f"{ICI}/morceaux"; os.makedirs(f"{OUT}/tmp", exist_ok=True)
# plans continus (indices d'images du GIF, bornes incluses)
PLANS = {"P1": (0, 15), "P2a": (16, 48), "P2b": (49, 81), "P3": (82, 107), "P4": (108, 109)}
t = [sum(DU[:i]) / 1000 for i in range(len(DU) + 1)]
plan = {}
for nom, (a, b) in PLANS.items():
    # images 30 i/s du plan : pour chaque instant k/30 dans [t_a, t_b+1[, l'image GIF affichée
    idx = []
    k = 0
    while True:
        tt = t[a] + k / 30
        if tt >= t[b + 1] - 1e-9: break
        i = max(j for j in range(a, b + 1) if t[j] <= tt + 1e-9)
        idx.append(i); k += 1
    n_utiles = len(idx)
    seq = list(idx)
    while len(seq) < 63:                      # au moins 2,1 s : aller-retour
        seq += list(reversed(idx))[1:] + idx[1:]
    seq = seq[:max(63, n_utiles)]
    for j, i in enumerate(seq):
        src = f"{FR}/{i:05d}.jpg"; dst = f"{OUT}/tmp/{nom}_{j:04d}.jpg"
        if os.path.lexists(dst): os.remove(dst)
        os.symlink(src, dst)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", f"{OUT}/tmp/{nom}_%04d.jpg",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-vf", "scale=540:960:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "20", "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart",
                    f"{OUT}/{nom}.mp4"], check=True)
    plan[nom] = {"gif": [a, b], "images_30": idx, "n_utiles": n_utiles, "n_total": len(seq)}
    print(nom, "images GIF", a, "-", b, "| utiles", n_utiles, "| envoyées", len(seq), f"({len(seq)/30:.2f} s)")
json.dump(plan, open(f"{OUT}/plan.json", "w"))
