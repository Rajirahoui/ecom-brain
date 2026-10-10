"""Génère le projet HyperFrames TikTok « le meuble qu'il ne quitte plus » (V2 dynamique).

Usage : python generer_projet.py <dossier du projet> [accroches.json]
Le minutage vient de audio/transcript.json (voix réelle, blancs coupés).
Les débuts de plans sont écrits pour CETTE voix : si elle change, les
garde-fous ci-dessous arrêtent la génération au lieu de produire un montage
décalé.
"""
import html, json, os, sys, wave

P = sys.argv[1]
os.chdir(P)
SEG = json.load(open("audio/transcript.json", encoding="utf-8"))["segments"]
with wave.open("audio/voix.wav") as w:
    DUREE_VOIX = round(w.getnframes() / w.getframerate(), 2)
J = "plans/v1/"  # plans déjà payés de la V1, copiés depuis a1-184-journee

FONTS = """
@font-face { font-family: "Young Serif"; src: url("assets/fonts/youngserif-latin.woff2") format("woff2"); font-weight: 400; font-display: block; }
@font-face { font-family: "Figtree"; src: url("assets/fonts/figtree-latin.woff2") format("woff2"); font-weight: 300 900; font-display: block; }
"""

ACCROCHES = {
    "A": "Un arbre à chat qui ne gâche pas ton salon",
    "B": "Ton chat mérite mieux que la moquette grise",
    "C": "184 cm. Et ton salon reste beau",
}
if len(sys.argv) > 2:
    ACCROCHES = json.load(open(sys.argv[2], encoding="utf-8"))

# Plans : (fichier, début global, durée, début dans la source, vitesse, cadrage, volume du son Kling)
PLANS = [
    ("plans/00-bond-inverse.mp4", 0.00, 1.10, 0.50, 1.0, "100% 40%", 0.0),
    ("plans/10-poussee-sommet.mp4", 1.10, 0.85, 1.00, 1.0, "100% 30%", 0.3),
    (J + "06-soir.mp4", 1.95, 0.90, 3.00, 1.0, "100% 45%", 0.3),
    ("plans/14-montee.mp4", 2.85, 1.60, 1.20, 1.0, "100% 45%", 0.4),
    ("plans/14-montee.mp4", 4.45, 0.70, 3.00, 1.0, "100% 30%", 0.4),
    (J + "01-matin.mp4", 5.15, 0.70, 1.80, 1.0, "100% 40%", 0.3),
    ("plans/10-poussee-sommet.mp4", 5.85, 1.00, 3.60, 1.0, "100% 30%", 0.3),
    ("plans/11-macro-griffes.mp4", 6.85, 1.20, 0.40, 1.0, "60% 50%", 0.6),
    (J + "02-sisal.mp4", 8.05, 0.80, 1.00, 1.0, "68% 50%", 0.45),
    ("plans/11-macro-griffes.mp4", 8.85, 0.80, 3.60, 1.0, "60% 50%", 0.6),
    ("plans/12-pompon.mp4", 9.65, 1.35, 1.50, 1.0, "70% 50%", 0.5),
    (J + "04-niche.mp4", 11.00, 1.30, 0.50, 1.0, "77% 50%", 0.3),
    (J + "03-etage.mp4", 12.30, 1.20, 2.40, 1.0, "100% 40%", 0.4),
    (J + "03-etage.mp4", 13.50, 1.20, 3.55, 0.8, "100% 40%", 0.4),
    ("plans/13-regard.mp4", 14.70, 1.30, 3.20, 1.0, "62% 45%", 0.3),
    (J + "06-soir.mp4", 16.00, 1.30, 1.00, 1.0, "100% 45%", 0.3),
]
FIN = 17.30
TOTAL = 20.0

def arret(msg):
    sys.exit(f"generer_projet : {msg}. Revoir le découpage (PLANS, FIN, BLOCS) pour cette voix.")

if len(SEG) != 9:
    arret(f"{len(SEG)} segments de voix au lieu de 9")
if "184" not in SEG[1]["text"] or "10" not in SEG[5]["text"]:
    arret("les segments 1 et 5 ne portent plus « 184 » et « 10 »")
if SEG[1]["start"] < 2.68:
    arret(f"le segment 1 commence à {SEG[1]['start']} s, avant la fin de l'accroche (2,68 s)")
if SEG[7]["end"] > FIN:
    arret(f"le segment 7 finit à {SEG[7]['end']} s, après le début de la carte de fin ({FIN} s)")
if DUREE_VOIX > TOTAL:
    arret(f"voix de {DUREE_VOIX} s plus longue que la vidéo ({TOTAL} s)")

def seg_t(i, frac):
    s = SEG[i]
    return round(s["start"] + (s["end"] - s["start"]) * frac, 2)

# ---------- montage : une sous-composition, un clip vidéo par plan ----------
eases = ["expo.out", "power3.out", "back.out(1.4)", "circ.out"]
vid_html, vid_js = [], []
for k, (src, t0, d, ms, rate, pos, vol) in enumerate(PLANS):
    son = f'data-has-audio="true" data-volume="{vol}"' if vol > 0 else "muted"
    rate_attr = f' data-playback-rate="{rate}"' if rate != 1.0 else ""
    vid_html.append(f"""        <div class="kb" id="mt-kb{k}" data-layout-allow-overflow>
          <video id="mt-v{k}" class="clip" src="{src}" playsinline {son}{rate_attr} data-start="{t0}" data-duration="{d}" data-media-start="{ms}" data-track-index="{k}" style="object-position: {pos};"></video>
        </div>""")
    s0 = 1.14 if k % 2 == 0 else 1.10
    vid_js.append(f'        tl.fromTo("#mt-kb{k}", {{ scale: {s0} }}, {{ scale: 1.0, duration: 0.35, ease: "{eases[k % 4]}" }}, {t0});')
    vid_js.append(f'        tl.to("#mt-kb{k}", {{ scale: 1.04, duration: {round(d - 0.35, 2)}, ease: "none" }}, {round(t0 + 0.35, 2)});')

montage = ("mt-montage", 0, FIN + 0.05, """
#mt-montage { background: #2b1f14; }
#mt-montage .kb { position: absolute; inset: 0; }
#mt-montage .kb video { display: block; width: 100%; height: 100%; object-fit: cover; }
#mt-montage .voile { position: absolute; left: 0; right: 0; top: 0; height: 620px; background: linear-gradient(180deg, rgba(43,31,20,0.45) 0%, rgba(43,31,20,0) 100%); }
""", "\n".join(vid_html) + '\n        <div class="voile"></div>', "\n".join(vid_js))

# ---------- chiffres en grand, calés sur la voix ----------
t184, t10 = seg_t(1, 0.0), seg_t(5, 0.0)
chiffres = ("ch-chiffres", 0, FIN, """
#ch-chiffres { background: transparent; }
#ch-chiffres .tampon { position: absolute; left: 0; right: 0; top: 620px; display: flex; justify-content: center; align-items: baseline; opacity: 0;
  font-family: "Young Serif", serif; color: #fdfbf7; text-shadow: 0 6px 28px rgba(43,31,20,0.55), 0 2px 4px rgba(43,31,20,0.6); }
#ch-chiffres .tampon .n { font-size: 250px; line-height: 1; }
#ch-chiffres .tampon .u { font-size: 110px; margin-left: 14px; color: #f2c9a4; }
""", """        <div class="tampon" id="ch-184"><span class="n" id="ch-184-n">184</span><span class="u">cm</span></div>
        <div class="tampon" id="ch-10"><span class="n">10</span><span class="u">kg</span></div>""", f"""
        tl.fromTo("#ch-184", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {t184});
        const c = {{ v: 120 }};
        tl.fromTo(c, {{ v: 120 }}, {{ v: 184, duration: 0.6, ease: "power2.out", onUpdate: () => {{ document.getElementById("ch-184-n").textContent = Math.round(c.v); }} }}, {t184});
        tl.to("#ch-184", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {round(SEG[1]['end'] + 0.05, 2)});
        tl.fromTo("#ch-10", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {t10});
        tl.to("#ch-10", {{ opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }}, {seg_t(5, 0.5)});""")

# ---------- sous-titres : texte exact du script, 3 mots par ligne au plus ----------
BLOCS = [  # (segment, fraction de départ dans le segment, lignes)
    (1, 0.55, ["8 niveaux"]),
    (2, 0.00, ["Il grimpe,"]), (2, 0.36, ["il guette,"]), (2, 0.70, ["il règne."]),
    (3, 0.00, ["7 poteaux", "en sisal"]), (3, 0.42, ["ses griffes ont", "enfin leur place"]),
    (4, 0.00, ["Un pompon", "pour jouer,"]), (4, 0.48, ["2 niches pour", "disparaître."]),
    (5, 0.30, ["une fois monté :"]), (5, 0.55, ["il ose", "tous ses sauts."]),
    (6, 0.00, ["Lui, il est", "chez lui."]),
    (7, 0.00, ["Et ton salon", "reste beau."]),
]
cap_html, cap_js = [], []
for b, (si, frac, lignes) in enumerate(BLOCS):
    t0 = seg_t(si, frac)
    nxt = BLOCS[b + 1] if b + 1 < len(BLOCS) else None
    t1 = seg_t(nxt[0], nxt[1]) if nxt and nxt[0] in (si, si + 1) else round(SEG[si]["end"] + 0.15, 2)
    t1 = min(t1, round(SEG[si]["end"] + 0.25, 2)) if not (nxt and nxt[0] == si) else t1
    mots = [m for l in lignes for m in l.split()]
    spans, wi = [], 0
    for l in lignes:
        ws = []
        for m in l.split():
            ws.append(f'<span class="mot" id="st-b{b}-m{wi}">{m}</span>'); wi += 1
        spans.append('<span class="ligne">' + " ".join(ws) + "</span>")
    cap_html.append(f'        <div class="bloc" id="st-b{b}">{"".join(spans)}</div>')
    cap_js.append(f'        tl.fromTo("#st-b{b}", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: "back.out(2.2)" }}, {t0});')
    cap_js.append(f'        tl.set("#st-b{b}", {{ opacity: 0 }}, {t1});')
    span = max(0.2, t1 - t0 - 0.1)
    for i in range(len(mots)):
        cap_js.append(f'        tl.fromTo("#st-b{b}-m{i}", {{ color: "#fdfbf7" }}, {{ color: "#f2c9a4", duration: 0.05, ease: "none" }}, {round(t0 + span * i / len(mots), 2)});')
captions = ("st-sous-titres", 0, FIN, """
#st-sous-titres { background: transparent; }
#st-sous-titres .bloc { position: absolute; left: 60px; right: 60px; top: 1060px; display: flex; flex-direction: column; align-items: center; gap: 4px; opacity: 0; }
#st-sous-titres .ligne { display: block; padding: 6px 26px; border-radius: 18px; background: rgba(43,31,20,0.82); color: #fdfbf7;
  font-family: "Figtree", sans-serif; font-size: 70px; font-weight: 800; line-height: 1.12; text-align: center; letter-spacing: -0.01em; }
""", "\n".join(cap_html), "\n".join(cap_js))

# ---------- fin : marque + appel à l'action, sans lien ----------
letters = "".join(f'<span class="ch">{ch}</span>' for ch in "CHATELIERS")
fin = ("fn-fin", FIN, TOTAL - FIN, """
#fn-fin { background: #f5efe6; }
#fn-fin-volet { position: absolute; inset: 0; background: #b4532a; transform-origin: center bottom; }
#fn-fin-lock { position: absolute; left: 0; right: 0; top: 560px; display: flex; flex-direction: column; align-items: center; }
#fn-fin-word { font-family: "Young Serif", serif; font-size: 112px; letter-spacing: 0.12em; line-height: 1; display: flex; color: #2b1f14; }
#fn-fin-word .ch { display: inline-block; }
#fn-fin-filet { display: block; width: 520px; height: 5px; background: #b4532a; margin: 34px 0 28px; transform-origin: center; }
#fn-fin-sub { display: block; font-family: "Figtree", sans-serif; font-size: 44px; font-weight: 600; color: #2b1f14; }
#fn-fin-cta { display: flex; flex-direction: column; align-items: center; margin-top: 90px; }
#fn-fin-cta .txt { display: block; padding: 26px 56px; border-radius: 999px; background: #2b1f14; color: #fdfbf7; font-family: "Figtree", sans-serif; font-size: 50px; font-weight: 800; }
#fn-fin-fleche { display: block; width: 70px; height: 70px; margin-top: 26px; }
""", f"""        <div id="fn-fin-volet"></div>
        <div id="fn-fin-lock">
          <div id="fn-fin-word">{letters}</div>
          <span id="fn-fin-filet"></span>
          <span id="fn-fin-sub">L'arbre à chat 184 cm</span>
          <div id="fn-fin-cta"><span class="txt">Clique juste en dessous</span>
            <svg id="fn-fin-fleche" viewBox="0 0 24 24" fill="none" stroke="#b4532a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15"/><path d="M5 12l7 7 7-7"/></svg></div>
        </div>""", """
        tl.fromTo("#fn-fin-volet", { scaleY: 1 }, { scaleY: 0, duration: 0.45, ease: "expo.inOut" }, 0);
        const chs = gsap.utils.toArray("#fn-fin-word .ch");
        chs.forEach((el, i) => {
          const m = (chs.length - 1) / 2;
          tl.fromTo(el, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 0.2 + i * 0.03);
        });
        tl.fromTo("#fn-fin-filet", { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "power3.out" }, 0.5);
        tl.fromTo("#fn-fin-sub", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, ease: "circ.out" }, 0.6);
        tl.fromTo("#fn-fin-cta", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, 0.75);
        tl.fromTo("#fn-fin-fleche", { y: 0 }, { y: 18, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 4 }, 1.1);""")

def sub(cid, dur, css, contenu, js):
    return f"""<!doctype html>
<html lang="fr">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template id="{cid}-template">
      <style>{FONTS}
#{cid} {{ position: absolute; inset: 0; overflow: hidden; }}
{css}
      </style>
      <div id="{cid}" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{round(dur, 2)}">
{contenu}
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

scenes = [montage, chiffres, captions, fin]
os.makedirs("compositions", exist_ok=True)
for cid, t0, dur, css, contenu, js in scenes:
    open(f"compositions/{cid}.html", "w", encoding="utf-8").write(sub(cid, dur, css, contenu, js))

pistes = {"mt-montage": 1, "ch-chiffres": 3, "st-sous-titres": 4, "fn-fin": 2}
slots = "\n".join(
    f'      <div id="el-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t0}" data-duration="{round(dur, 2)}" data-track-index="{pistes[cid]}" data-width="1080" data-height="1920"></div>'
    for cid, t0, dur, *_ in scenes)

# sons : voix, un souffle à chaque coupe, un pop sur les chiffres
sons = [f'      <audio id="voix" src="audio/voix.wav" data-start="0" data-duration="{DUREE_VOIX}" data-track-index="30" data-volume="1"></audio>']
for k, (_, t0, *_r) in enumerate(PLANS[1:], start=1):
    sons.append(f'      <audio id="souffle{k}" src="audio/souffle.wav" data-start="{round(t0 - 0.12, 2)}" data-duration="0.4" data-track-index="{40 + k}" data-volume="0.28"></audio>')
sons.append(f'      <audio id="souffle-fin" src="audio/souffle-long.wav" data-start="{round(FIN - 0.2, 2)}" data-duration="0.7" data-track-index="60" data-volume="0.4"></audio>')
for n, t in (("pop184", t184), ("pop10", t10)):
    sons.append(f'      <audio id="{n}" src="audio/pop.wav" data-start="{t}" data-duration="0.12" data-track-index="{61 if n == "pop184" else 62}" data-volume="0.5"></audio>')

variables = json.dumps([{"id": "accroche", "type": "string", "label": "Texte de l'accroche", "default": ACCROCHES["A"]}], ensure_ascii=False)
host = f"""<!doctype html>
<html lang="fr" data-composition-variables="{html.escape(variables, quote=True)}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>{FONTS}
      body {{ margin: 0; background: #2b1f14; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #2b1f14; }}
      [data-composition-id="main"] > div[data-composition-src] {{ position: absolute; inset: 0; }}
      #accroche {{ position: absolute; left: 70px; right: 70px; top: 600px; display: flex; justify-content: center; opacity: 0; }}
      #accroche span {{ display: block; max-width: 940px; padding: 22px 34px; border-radius: 24px; background: #fdfbf7; color: #2b1f14;
        font-family: "Figtree", sans-serif; font-size: 66px; font-weight: 800; line-height: 1.1; text-align: center; letter-spacing: -0.015em; text-wrap: balance;
        box-shadow: 0 10px 40px rgba(43,31,20,0.35); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{slots}
      <div id="accroche" class="clip" data-start="0" data-duration="2.72" data-track-index="5"><span id="accroche-txt">{html.escape(ACCROCHES["A"])}</span></div>
{chr(10).join(sons)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      const v = (window.__hyperframes && window.__hyperframes.getVariables) ? window.__hyperframes.getVariables() : {{}};
      if (v.accroche) document.getElementById("accroche-txt").textContent = v.accroche;
      tl.fromTo("#accroche-txt", {{ scale: 0.7, rotation: -3 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.5)" }}, 0.05);
      tl.fromTo("#accroche", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "none" }}, 0.05);
      tl.to("#accroche", {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, 2.56);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("index.html", "w").write(host)
json.dump({k: {"accroche": v} for k, v in ACCROCHES.items()}, open("accroches.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(PLANS), "plans,", len(BLOCS), "blocs de sous-titres")
