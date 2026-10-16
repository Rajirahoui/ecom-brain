"""Capture pleine page mobile (390 px) des maquettes servies en local, decoupee en tranches."""
import sys, time, subprocess
sys.path.insert(0, "/Users/rajirahoui/Documents/Ecom Brain/_Scripts")
from cdp_headless import Chrome
S = "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/241d01ae-0251-470d-93a9-25fa58676d68/scratchpad/rendu"
pages = sys.argv[1].split(",")
w = int(sys.argv[2]) if len(sys.argv) > 2 else 390
c = Chrome(port=9341, profile=f"/tmp/cdp-cal-{int(time.time())}")
try:
    for p in pages:
        c.emulate(w, 844, dpr=1, mobile=False)
        c.goto(f"http://localhost:8765/{p}.dc.html", wait=6)
        # forcer les animations a l'etat final pour la capture
        c.js("document.querySelectorAll('.reveal').forEach(e=>{e.style.animation='none';e.style.opacity=1;e.style.transform='none'})")
        h = c.js("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)") or 844
        sw = c.js("document.documentElement.scrollWidth")
        c.emulate(w, h, dpr=1, mobile=False)
        time.sleep(1.5)
        out = f"{S}/caps/{p}-{w}.png"
        c.shot(out)
        print(p, "hauteur", h, "scrollWidth", sw, flush=True)
        n = 0
        for y in range(0, h, 1500):
            hh = min(1500, h - y)
            subprocess.run(["python3", "-c", f"from PIL import Image; im=Image.open('{out}'); im.crop((0,{y},{w},{y+hh})).save('{S}/caps/{p}-{w}-{n}.jpg', quality=70)"])
            n += 1
finally:
    c.close()
