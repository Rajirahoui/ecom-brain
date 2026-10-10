"""Génère le projet HyperFrames « une journée en hauteur » à partir de la voix réelle."""
import json, os, sys

J = sys.argv[1]
os.chdir(J)
T = json.load(open("audio/transcript.json"))
SEG = T["segments"]

FONTS = """
@font-face { font-family: "Young Serif"; src: url("assets/fonts/youngserif-latin.woff2") format("woff2"); font-weight: 400; font-display: block; }
@font-face { font-family: "Figtree"; src: url("assets/fonts/figtree-latin.woff2") format("woff2"); font-weight: 300 900; font-display: block; }
"""

def common(r):
    return f"""
#{r} {{ position: absolute; inset: 0; overflow: hidden; background: #f5efe6; color: #2b1f14; font-family: "Figtree", sans-serif; }}
#{r} .serif {{ font-family: "Young Serif", serif; font-weight: 400; }}
#{r} .cadre {{ position: absolute; inset: 0; overflow: hidden; }}
#{r} .kb {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
#{r} .kb video {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
#{r} .grain {{ position: absolute; inset: -40px; opacity: 0.12; background-image: radial-gradient(rgba(43,31,20,0.5) 1px, transparent 1px); background-size: 5px 5px; mix-blend-mode: multiply; }}
#{r} .voile {{ position: absolute; left: 0; right: 0; bottom: 0; height: 760px; background: linear-gradient(0deg, rgba(43,31,20,0.55) 0%, rgba(43,31,20,0) 100%); }}
"""

def sub(cid, dur, css, html, js):
    return f"""<!doctype html>
<html lang="fr">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template id="{cid}-template">
      <style>{FONTS}{common(cid)}{css}
      </style>
      <div id="{cid}" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{dur}">
{html}
      </div>
      <script>
        const tl = gsap.timeline({{ paused: true }});
{js}
        window.__timelines["{cid}"] = tl;
      </script>
    </template>
  </body>
</html>
"""

# Plans filmés : (id, fichier, début global, durée, début dans la source, volume, object-position, mouvement ajouté)
PLANS = [
    ("p1-matin", "plans/01-matin.mp4", 0.0, 3.6, 0.0, 0.8, "100% 40%", None),
    ("p2-sisal", "plans/02-sisal.mp4", 3.6, 3.1, 0.3, 0.35, "68% 50%", (1.04, 1.10)),
    ("p3-etage", "plans/03-etage.mp4", 6.7, 3.3, 1.4, 0.8, "100% 40%", None),
    ("p4-niche", "plans/04-niche.mp4", 10.0, 3.9, 0.6, 0.8, "77% 50%", (1.10, 1.03)),
    ("p6-soir", "plans/06-soir.mp4", 21.0, 4.6, 0.4, 0.9, "100% 45%", None),
]

scenes = []
for piste, (cid, src, t0, dur, ms, vol, pos, kb) in enumerate(PLANS):
    css = f"#{cid} .kb video {{ object-position: {pos}; }}"
    html = f"""        <div class="cadre"><div class="kb" id="{cid}-kb" data-layout-allow-overflow>
          <video id="{cid}-video" class="clip" src="{src}" playsinline data-has-audio="true" data-start="0" data-duration="{dur}" data-media-start="{ms}" data-volume="{vol}" data-track-index="{piste}"></video>
        </div></div>
        <div class="voile"></div>
        <div class="grain"></div>"""
    js = ""
    if kb:
        js = f'        tl.fromTo("#{cid}-kb", {{ scale: {kb[0]} }}, {{ scale: {kb[1]}, duration: {dur}, ease: "none" }}, 0);'
    scenes.append((cid, t0, dur, css, html, js))

# Bloc chiffres, calé sur la voix : 184 cm, 8 niveaux, 7 poteaux
t5 = 13.9
seg_cm, seg_niv, seg_pot = SEG[4], SEG[5], SEG[6]
a, b, c = (round(s["start"] - t5, 2) for s in (seg_cm, seg_niv, seg_pot))
ticks = "\n".join(f'        <div class="tick" style="top: {t}px"></div>' for t in (300, 595, 890, 1185, 1476))
scenes.append(("p5-chiffres", t5, 7.1, """
#p5-chiffres-pack { position: absolute; right: -60px; bottom: 120px; width: 760px; height: 1000px; mix-blend-mode: multiply; }
#p5-chiffres-pack img { display: block; width: 100%; height: 100%; object-fit: contain; }
#p5-chiffres-regle { position: absolute; left: 90px; top: 300px; width: 6px; height: 1180px; background: #2b1f14; transform-origin: center bottom; }
#p5-chiffres .tick { position: absolute; left: 90px; width: 40px; height: 4px; background: #2b1f14; transform-origin: left center; }
#p5-chiffres-bloc { position: absolute; left: 160px; top: 270px; }
#p5-chiffres-num { font-size: 260px; line-height: 0.9; letter-spacing: -0.02em; display: flex; align-items: baseline; }
#p5-chiffres-num .unit { font-size: 92px; margin-left: 16px; color: #b4532a; }
#p5-chiffres .ligne { display: flex; align-items: baseline; gap: 22px; margin-top: 34px; }
#p5-chiffres .ligne .n { font-size: 130px; line-height: 0.95; }
#p5-chiffres .ligne .t { font-size: 44px; font-weight: 500; }
#p5-chiffres .filet { display: block; width: 120px; height: 6px; background: #b4532a; margin-top: 30px; transform-origin: left center; }
""", f"""
        <div id="p5-chiffres-pack" data-layout-allow-overflow><img src="assets/img/01-packshot.jpg" alt="Arbre à chat 184 cm" /></div>
        <div id="p5-chiffres-regle"></div>
{ticks}
        <div id="p5-chiffres-bloc">
          <div id="p5-chiffres-num" class="serif"><span id="p5-chiffres-count">0</span><span class="unit">cm</span></div>
          <span class="filet" id="p5-chiffres-filet"></span>
          <div class="ligne" id="p5-chiffres-niv"><span class="n serif">8</span><span class="t">niveaux</span></div>
          <div class="ligne" id="p5-chiffres-pot"><span class="n serif">7</span><span class="t">poteaux en sisal</span></div>
        </div>
        <div class="grain"></div>""", f"""
        tl.fromTo("#p5-chiffres-pack", {{ opacity: 0, x: 140 }}, {{ opacity: 1, x: 0, duration: 0.9, ease: "expo.out" }}, 0.1);
        tl.to("#p5-chiffres-pack", {{ scale: 1.04, duration: 6.0, ease: "sine.inOut" }}, 1.0);
        tl.fromTo("#p5-chiffres-regle", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 1.2, ease: "power3.inOut" }}, {a - 0.3});
        tl.fromTo("#p5-chiffres .tick", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.3, ease: "back.out(2)", stagger: {{ each: 0.16, from: "end" }} }}, {a - 0.15});
        tl.fromTo("#p5-chiffres-num", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {a - 0.2});
        const compte = {{ v: 0 }};
        tl.fromTo(compte, {{ v: 0 }}, {{ v: 184, duration: 1.3, ease: "power2.out",
          onUpdate: () => {{ document.getElementById("p5-chiffres-count").textContent = Math.round(compte.v); }} }}, {a - 0.1});
        tl.fromTo("#p5-chiffres-filet", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.inOut" }}, {a + 1.0});
        tl.fromTo("#p5-chiffres-niv", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "circ.out" }}, {b - 0.1});
        tl.fromTo("#p5-chiffres-pot", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "expo.out" }}, {c - 0.1});"""))

# Fin de marque, en fondu sur le plan du soir
letters = "".join(f'<span class="ch">{ch}</span>' for ch in "CHATELIERS")
scenes.append(("p7-fin", 25.2, 2.8, """
#p7-fin { background: #fdfbf7; }
#p7-fin-lock { position: absolute; left: 0; right: 0; top: 760px; display: flex; flex-direction: column; align-items: center; }
#p7-fin-word { font-size: 112px; letter-spacing: 0.12em; line-height: 1; display: flex; }
#p7-fin-word .ch { display: inline-block; }
#p7-fin-filet { display: block; width: 520px; height: 5px; background: #b4532a; margin: 34px 0 30px; transform-origin: center; }
#p7-fin-sub { display: block; font-size: 40px; font-weight: 500; }
#p7-fin-cta { display: block; margin-top: 54px; padding: 28px 64px; border-radius: 999px; background: #2b1f14; color: #fdfbf7; font-size: 40px; font-weight: 600; }
""", f"""
        <div id="p7-fin-lock">
          <div id="p7-fin-word" class="serif">{letters}</div>
          <span id="p7-fin-filet"></span>
          <span id="p7-fin-sub">L'arbre à chat 184 cm</span>
          <span id="p7-fin-cta">chateliers.com</span>
        </div>
        <div class="grain"></div>""", """
        tl.fromTo("#p7-fin", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "sine.out" }, 0);
        const chs = gsap.utils.toArray("#p7-fin-word .ch");
        chs.forEach((el, i) => {
          const m = (chs.length - 1) / 2;
          tl.fromTo(el, { opacity: 0, x: (i - m) * 14 }, { opacity: 1, x: 0, duration: 0.8, ease: "power3.out" }, 0.25 + Math.abs(i - m) * 0.03);
        });
        tl.fromTo("#p7-fin-filet", { scaleX: 0 }, { scaleX: 1, duration: 0.55, ease: "power2.inOut" }, 0.7);
        tl.fromTo("#p7-fin-sub", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: "circ.out" }, 0.9);
        tl.fromTo("#p7-fin-cta", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 1.15);"""))

# Sous-titres mot à mot : toutes les phrases sauf celles du bloc chiffres
def propre(w):
    return w.strip().replace("cisale", "sisal")
groupes = []
for i, s in enumerate(SEG):
    if i in (4, 5, 6):
        continue
    mots = []
    for w in s["words"]:
        brut = w["word"]
        # un morceau sans espace devant (« 'en », « -midi ») se recolle au mot précédent
        if mots and not brut.startswith(" "):
            mots[-1]["t"] += propre(brut)
        else:
            mots.append({"t": propre(brut), "s": w["start"]})
    groupes.append({"start": s["start"], "end": s["end"], "words": mots})
cap_html = []
for gi, g in enumerate(groupes):
    mots = "".join(f'<span class="mot" id="st-g{gi}-m{wi}">{w["t"]}</span> ' for wi, w in enumerate(g["words"]))
    cap_html.append(f'        <div class="groupe" id="st-g{gi}"><span class="pastille">{mots.strip()}</span></div>')
cap_js = []
for gi, g in enumerate(groupes):
    cap_js.append(f'        tl.fromTo("#st-g{gi}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.18, ease: "power2.out" }}, {max(0, round(g["start"] - 0.12, 2))});')
    cap_js.append(f'        tl.to("#st-g{gi}", {{ opacity: 0, duration: 0.15, ease: "power2.in" }}, {round(g["end"] + 0.25, 2)});')
    for wi, w in enumerate(g["words"]):
        cap_js.append(f'        tl.fromTo("#st-g{gi}-m{wi}", {{ opacity: 0.38 }}, {{ opacity: 1, duration: 0.08, ease: "none" }}, {round(w["s"], 2)});')
scenes.append(("st-sous-titres", 0, 28, """
#st-sous-titres { background: transparent; }
#st-sous-titres .groupe { position: absolute; left: 70px; right: 70px; top: 1400px; display: flex; justify-content: center; opacity: 0; }
#st-sous-titres .pastille { display: inline-block; max-width: 940px; text-align: center; padding: 22px 38px; border-radius: 22px; background: rgba(43,31,20,0.86); color: #fdfbf7; font-size: 58px; font-weight: 600; line-height: 1.2; }
#st-sous-titres .mot { opacity: 0.38; }
""", "\n".join(cap_html), "\n".join(cap_js)))

for cid, t0, dur, css, html, js in scenes:
    open(f"compositions/{cid}.html", "w").write(sub(cid, dur, css, html, js))

slots = []
for cid, t0, dur, *_ in scenes:
    track = 5 if cid.startswith("st-") else (2 if cid == "p7-fin" else 1)
    slots.append(f'      <div id="el-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t0}" data-duration="{dur}" data-track-index="{track}" data-width="1080" data-height="1920"></div>')
host = f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      body {{ margin: 0; background: #f5efe6; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #f5efe6; }}
      [data-composition-id="main"] > div[data-composition-src] {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="28" data-width="1080" data-height="1920">
{chr(10).join(slots)}
      <audio id="voix" src="audio/voix.wav" data-start="0" data-duration="25.4" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open("index.html", "w").write(host)
print("ok", len(scenes), "scènes,", len(groupes), "groupes de sous-titres")
