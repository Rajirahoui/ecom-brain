"""Tirage Grok d'un segment de segments.json (avec refs et numéro d'essai). Usage : python3 lancer_grok2.py <id> [--dry-run]"""
import json, sys, subprocess, os, glob, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sid = sys.argv[1]; extra = sys.argv[2:]
s = [x for x in json.load(open("segments.json")) if x["id"] == sid][0]
if not extra and os.path.exists(f"clips/{sid}.mp4"):
    sys.exit(f"{sid} deja tire")
cmd = ["python3", os.path.expanduser("~/AgentsAds/outils/kie.py"), "video", s["prompt"], "--modele", "grok",
       "--resolution", "480p", "--ratio", "9:16", "--sans-audio",
       "--image-debut", f"cles/cle-{s['a']:05d}.png", "--image-fin", f"cles/cle-{s['b']:05d}.png", "--duree", "1",
       "--projet", "TDL-W2-GROK", "--plan", sid, "--essai", str(s.get("essai", 1)), "--sortie", f"clips/{sid}"]
if s.get("motif"):
    cmd += ["--motif", s["motif"]]
for r in s.get("refs", []):
    cmd += ["--ref", r]
r = subprocess.run(cmd + extra, capture_output=True, text=True)
open(f"clips/{sid}.log", "w").write(r.stdout + r.stderr)
f = sorted(glob.glob(f"clips/{sid}/*.mp4"))
if f and not extra:
    shutil.copy(f[0], f"clips/{sid}.mp4")
print(sid, "code", r.returncode, f[0] if f else "aucun fichier")
