"""Reprend le suivi de tâches Kie déjà lancées et télécharge <nom>-wan.mp4 à la réussite.
Usage : KIE_API_KEY=... python3 suivre.py P1:<id> P2a:<id> ..."""
import json, os, sys, time, urllib.request
ICI = os.path.dirname(os.path.abspath(__file__))
CLE = os.environ["KIE_API_KEY"]
restant = dict(a.split(":") for a in sys.argv[1:])
def etat(t):
    r = urllib.request.Request(f"https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}", headers={"Authorization": f"Bearer {CLE}"})
    return json.load(urllib.request.urlopen(r, timeout=30))["data"]
while restant:
    for nom, t in list(restant.items()):
        try:
            d = etat(t)
        except Exception as e:
            print(time.strftime("%H:%M:%S"), nom, "lecture ratée", type(e).__name__, flush=True); continue
        if d.get("state") == "success":
            urllib.request.urlretrieve(json.loads(d["resultJson"])["resultUrls"][0], f"{ICI}/{nom}-wan.mp4")
            print(time.strftime("%H:%M:%S"), nom, "RÉUSSI", d.get("creditsConsumed"), "crédits", d.get("costTime"), "s", flush=True)
            del restant[nom]
        elif d.get("state") == "fail":
            print(time.strftime("%H:%M:%S"), nom, "ÉCHEC", d.get("failMsg"), d.get("costTime"), "s", flush=True)
            del restant[nom]
    if restant: time.sleep(30)
print(time.strftime("%H:%M:%S"), "fini", flush=True)
