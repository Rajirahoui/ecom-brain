"""Page de revue (20/11, Raji : « ouvre-moi une page avec toutes les créas où la femme apparaît, je te dirai dans quelle créa
et à quel moment elle a besoin d'être modifiée »). Vignettes = moments où un visage de femme est détecté (scan YuNet/SFace)."""
import json, sys
from pathlib import Path
import cv2
from PIL import Image
V = Path(__file__).resolve().parents[1]; R = Path(__file__).parent
SCAN = Path(sys.argv[1])
CREAS = [('B003', 'Créa 3', ''), ('B004', 'Créa 4', ''), ('B005', 'Créa 5', ''), ('B007', 'Créa 7', ''),
         ('B006', 'Créa 6', 'mains seules'), ('B008', 'Créa 8', 'mains seules')]
cartes = []
for c, titre, note in CREAS:
    vid = f'../{c}-ardoise/_travail/voix-lucie/apercu-{c}-voix-textes.mp4'
    res = sorted(json.load(open(SCAN / f'scan-{c}.json')), key=lambda r: r['i'])
    segs = []
    for r in res:
        if segs and r['i'] - segs[-1][-1]['i'] <= 6: segs[-1].append(r)
        else: segs.append([r])
    segs = [s for s in segs if max(r['A'] for r in s) >= 0.3]
    cap = cv2.VideoCapture(str(V / vid[3:])); vign = []
    for s in segs:
        for r in (s[0], s[len(s) // 2], s[-1]) if len(s) > 12 else (s[len(s) // 2],):
            cap.set(cv2.CAP_PROP_POS_FRAMES, r['i']); ok, b = cap.read()
            if not ok: continue
            n = f'vignettes/{c}-{r["i"]:04d}.jpg'
            Image.fromarray(cv2.cvtColor(b, cv2.COLOR_BGR2RGB)).resize((135, 240)).save(R / n, quality=80)
            vign.append(f'<button class="v" onclick="aller(\'{c}\',{r["i"] / 30:.2f})"><img src="{n}"><span>{r["i"] / 30:.1f} s</span></button>')
    cartes.append(f'''<section><h2>{titre} <small>{note}</small></h2><div class="ligne">
<div class="lecteur"><video id="{c}" src="{vid}" controls preload="metadata"></video>
<div class="temps" id="t-{c}">0,0 s</div>
<div class="pas"><button onclick="pas('{c}',-1)">◀ 1 image</button><button onclick="pas('{c}',1)">1 image ▶</button></div></div>
<div class="vignettes">{''.join(vign) or '<p>(pas de visage : mains seules)</p>'}</div></div></section>''')
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Revue : la femme dans les créas</title><style>
body{{background:#111;color:#eee;font-family:Segoe UI,Arial,sans-serif;margin:20px}} h1{{font-size:22px}}
section{{background:#1c1c1c;border-radius:10px;padding:14px;margin-bottom:22px}} h2{{margin:0 0 10px;color:#ffd43b}} small{{color:#aaa;font-size:14px}}
.ligne{{display:flex;gap:18px;align-items:flex-start}} video{{height:72vh;background:#000;border-radius:6px}}
.temps{{font-size:34px;font-weight:700;text-align:center;margin-top:6px;color:#7cf}} .pas{{text-align:center}}
.pas button{{font-size:15px;margin:4px;padding:6px 10px}} .vignettes{{display:flex;flex-wrap:wrap;gap:8px;align-content:flex-start}}
.v{{background:#000;border:2px solid #333;border-radius:6px;padding:2px;cursor:pointer;color:#eee}} .v:hover{{border-color:#ffd43b}}
.v img{{display:block;width:135px;height:240px}} .v span{{font-size:15px}}</style></head><body>
<h1>La femme dans les créas 3 à 8 (voix Lucie). Clique une vignette pour sauter au moment ; le chiffre bleu = le temps à me donner.</h1>
{''.join(cartes)}
<script>
function aller(c,t){{const v=document.getElementById(c);v.currentTime=t;v.scrollIntoView({{behavior:'smooth',block:'center'}});v.pause();}}
function pas(c,n){{const v=document.getElementById(c);v.pause();v.currentTime=Math.max(0,v.currentTime+n/30);}}
document.querySelectorAll('video').forEach(v=>{{const f=()=>document.getElementById('t-'+v.id).textContent=v.currentTime.toFixed(1).replace('.',',')+' s';
v.addEventListener('timeupdate',f);v.addEventListener('seeked',f);}});
</script></body></html>'''
(R / 'index.html').write_text(html, encoding='utf-8'); print('ok', R / 'index.html')
