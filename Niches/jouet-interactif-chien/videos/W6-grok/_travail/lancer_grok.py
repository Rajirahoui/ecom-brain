"""Tirage Grok d'un segment de segments.json. Usage : KIE_API_KEY=… python3 lancer_grok.py <id> [--dry-run]
Clé de début cle-<a>, clé de fin cle-<b>, refs : [clé de fin, clé du milieu]. Un tirage déjà fait n'est pas relancé
(sauf si l'essai du segment a changé)."""
import json, sys, subprocess, os, glob, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sid = sys.argv[1]; extra = sys.argv[2:]
s = [x for x in json.load(open("segments.json")) if x["id"] == sid][0]
essai = s.get("essai", 1)
sortie = f"clips/{sid}-e{essai}"
if not extra and glob.glob(f"{sortie}/*.mp4"):
    sys.exit(f"{sid} essai {essai} deja tire")
cle = lambda k: f"cles/cle-{k:05d}.png"
cmd = ["python3", os.path.expanduser("~/AgentsAds/outils/kie.py"), "video", s["prompt"], "--modele", "grok",
       "--resolution", "480p", "--ratio", "9:16", "--sans-audio",
       "--image-debut", cle(s["ka"]), "--image-fin", cle(s["kb"]), "--duree", "1",
       "--projet", "TDL-W6-GROK", "--plan", sid, "--essai", str(essai), "--sortie", sortie]
if s.get("motif"):
    cmd += ["--motif", s["motif"]]
for r in [s["kb"]] + ([s["km"]] if s.get("km") is not None else []):
    cmd += ["--ref", cle(r)]
r = subprocess.run(cmd + extra, capture_output=True, text=True)
open(f"clips/{sid}-e{essai}.log", "w").write(r.stdout + r.stderr)
f = sorted(glob.glob(f"{sortie}/*.mp4"))
if f and not extra:
    shutil.copy(f[0], f"clips/{sid}.mp4")
print(sid, "essai", essai, "code", r.returncode, f[0] if f else "aucun fichier")
if extra: print(r.stdout[-1500:], r.stderr[-800:])
