"""W2 — Wan 2.7 Video Edit par morceaux, sans image de référence (seule la couleur du chien change) (plans continus du GIF), pour rester sous la limite d'environ 25 min de Kie.
Téléverse chaque morceau, lance les tâches, suit, télécharge <nom>-wan.mp4.
Usage : KIE_API_KEY=... python3 lancer_segments.py B1 B2 C"""
import json, os, re, subprocess, sys, time, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
JOUET = os.path.dirname(ICI)
CLE = os.environ["KIE_API_KEY"]
KIE = os.path.expanduser("~/AgentsAds/outils/kie.py")
REF_URL = "https://tempfile.redpandaai.co/kieai/12308702/images/usine/35c4a64710d0d615_ref-jouet-propre.png"
PROMPT = open(f"{ICI}/prompt-wan.txt", encoding="utf-8").read().strip()
NEG = open(f"{ICI}/negatif-wan.txt", encoding="utf-8").read().strip()

def api(chemin, corps=None):
    r = urllib.request.Request("https://api.kie.ai" + chemin, data=json.dumps(corps).encode() if corps else None,
                               headers={"Authorization": f"Bearer {CLE}", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))

def journal(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

taches = {}
for nom in sys.argv[1:]:
    sortie = subprocess.run(["python3", KIE, "televerser", f"{ICI}/{nom}.mp4"], capture_output=True, text=True,
                            env=dict(os.environ)).stdout
    url = re.findall(r"https?://\S+", sortie)[-1]
    rep = api("/api/v1/jobs/createTask", {"model": "wan/2-7-videoedit", "input": {
        "prompt": PROMPT, "negative_prompt": NEG, "video_url": url,
        "resolution": "720p", "aspect_ratio": "9:16", "duration": 0, "audio_setting": "auto",
        "prompt_extend": False, "watermark": False}})
    taches[nom] = rep["data"]["taskId"]
    journal(nom, "lancé", taches[nom])

restant = dict(taches)
while restant:
    time.sleep(30)
    for nom, t in list(restant.items()):
        try:
            d = api(f"/api/v1/jobs/recordInfo?taskId={t}")["data"]
        except Exception as e:
            journal(nom, "lecture état ratée", type(e).__name__); continue
        if d.get("state") == "success":
            u = json.loads(d["resultJson"])["resultUrls"][0]
            urllib.request.urlretrieve(u, f"{ICI}/{nom}-wan.mp4")
            journal(nom, "RÉUSSI", d.get("creditsConsumed"), "crédits", d.get("costTime"), "s")
            del restant[nom]
        elif d.get("state") == "fail":
            journal(nom, "ÉCHEC", d.get("failMsg"), d.get("costTime"), "s")
            del restant[nom]
journal("fini")
