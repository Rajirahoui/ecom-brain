"""index.html recopie à la main des temps de plans_table : ce test les confronte, et vérifie qu'il n'y a pas de silence."""
import re, wave, pathlib
from plans_table import PLANS, VOIX

B = pathlib.Path(__file__).resolve().parent.parent
HTML = (B / "index.html").read_text(encoding="utf-8")

def clips(balise):
    out = {}
    for m in re.finditer(rf'<{balise} id="([^"]+)"[^>]*?src="([^"]+)"[^>]*?data-start="([\d.]+)" data-duration="([\d.]+)"', HTML):
        out[m.group(1)] = (m.group(2), float(m.group(3)), float(m.group(4)))
    return out

def duree_wav(p):
    with wave.open(str(B / p)) as w:
        return w.getnframes() / w.getframerate()

def test_videos_aux_temps_de_la_table():
    v = clips("video")
    for p in PLANS[:7]:
        _, debut, duree = v["v-" + p["id"]]
        assert (debut, duree) == (p["debut"], p["fin"] - p["debut"]), p["id"]

def test_voix_aux_fenetres_de_la_table():
    a = clips("audio")
    for x in VOIX:
        _, debut, duree = a["a-" + x["id"]]
        assert debut == x["debut"] and abs(duree - (x["fin"] - x["debut"])) < 1e-6, x["id"]

def test_aucun_silence_de_plus_de_un_quart_de_seconde():
    a = clips("audio")
    joue = [(debut, debut + min(duree, duree_wav(src))) for src, debut, duree in a.values()]
    trous, t = [], 0.0
    while t < 15.0:
        if not any(d <= t < f for d, f in joue): trous.append(round(t, 2))
        t += 0.05
    plus_long = max((len(list(g)) for _, g in __import__("itertools").groupby(enumerate(trous), lambda e: round(e[1] / 0.05) - e[0])), default=0)
    assert plus_long * 0.05 <= 0.25, f"silence de {plus_long * 0.05:.2f} s ; instants muets : {trous[:6]}..."

def test_variables_par_defaut_lisibles_et_alignees():
    import json, html
    from generer_montage import variables
    m = re.search(r'data-composition-variables="([^"]*)"', HTML)
    defauts = {x["id"]: x["default"] for x in json.loads(html.unescape(m.group(1)))}
    assert defauts == variables("A")
