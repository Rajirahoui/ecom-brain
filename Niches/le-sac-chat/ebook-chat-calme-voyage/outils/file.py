# File d'attente : envoie chaque prompt dans le fil ChatGPT ouvert, puis récupère
# l'image générée dans le cache de l'app (aucun clic de téléchargement).
import os, sys, glob, time, subprocess, struct
S = os.path.dirname(os.path.abspath(__file__))
D = "/Users/redle/Desktop/Ecom Brain/Niches/le-sac-chat/ebook-chat-calme-voyage/images"
CACHE = os.path.expanduser("~/Library/Caches/Codex/Default/Cache/Cache_Data")
LOG = os.path.join(S, "file.log")
P = os.path.join(S, "prompts")
FILE = [("prompt-3d.txt", "couverture-3d.png")] + [(f"p-etape-{i}.txt", f"etape-{i}.png") for i in range(1, 6)]

def log(m):
    with open(LOG, "a") as f: f.write(time.strftime("%H:%M:%S ") + m + "\n")

def png_du_cache(f):
    b = open(f, "rb").read()
    i = b.find(b"\x89PNG\r\n\x1a\n")
    if i < 0 or i > 4000: return None
    j = b.find(b"IEND", i)
    if j < 0: return None
    data = b[i:j + 8]
    w, h = struct.unpack(">II", data[16:24])
    return data, w, h

def attendre_image(depuis, delai=600):
    fin = time.time() + delai
    trouve = None
    while time.time() < fin:
        for f in glob.glob(CACHE + "/*"):
            try: st = os.stat(f)
            except FileNotFoundError: continue
            if st.st_mtime < depuis or st.st_size < 150000: continue
            r = png_du_cache(f)
            if r and min(r[1], r[2]) >= 1000:
                if not trouve or st.st_mtime > trouve[0]: trouve = (st.st_mtime, f, r)
        if trouve and time.time() - trouve[0] > 25:
            return trouve
        time.sleep(5)
    return trouve

for prompt, nom in FILE:
    if os.path.exists(os.path.join(D, nom)):
        log(f"{nom} déjà là, je passe"); continue
    for essai in range(6):
        t0 = time.time()
        r = subprocess.run(["zsh", os.path.join(S, "envoyer.sh"), os.path.join(P, prompt)], capture_output=True, text=True)
        log(f"{nom} envoi essai {essai+1}: {r.stdout.strip()} {r.stderr.strip()}")
        if "envoye" in r.stdout: break
        time.sleep(20)
    else:
        log(f"{nom} : envoi impossible, arrêt"); sys.exit(1)
    res = attendre_image(t0)
    if not res:
        log(f"{nom} : aucune image après 10 min (quota ?), arrêt"); sys.exit(2)
    _, f, (data, w, h) = res
    open(os.path.join(D, nom), "wb").write(data)
    log(f"{nom} OK {w}x{h} depuis {os.path.basename(f)}")
log("FIN")
