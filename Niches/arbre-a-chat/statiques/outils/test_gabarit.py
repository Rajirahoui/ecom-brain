#!/usr/bin/env python3
"""Tests de gabarit.py. Lancer : python3 test_gabarit.py"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gabarit  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

tmp = Path(tempfile.mkdtemp()); (tmp / "a.png").write_bytes(b"x")
s = {"type": "accroche", "titre": "Chat & salon <beau> « l’objet »", "image": "a.png", "cadrage": "50% 30%"}
h = gabarit.slide_html(s, "tiktok", 1, 5, tmp)
check("dimensions tiktok", "width:1080px" in h and "height:1920px" in h)
check("dimensions insta", "height:1350px" in gabarit.slide_html(s, "insta", 1, 5, tmp))
check("échappement", "Chat &amp; salon &lt;beau&gt; « l’objet »" in h)
check("image en file://", (tmp / "a.png").resolve().as_uri() in h)
check("cadrage", "object-position:50% 30%" in h)
check("polices embarquées", h.count("data:font/woff2;base64,") == 2)
check("zone sûre tiktok", "padding-bottom:420px" in h and "padding-right:140px" in h)
check("pas de zone sûre insta", "padding-bottom:420px" not in gabarit.slide_html(s, "insta", 1, 5, tmp))
check("marqueur de débord", "data-debord" in h and "document.fonts.ready" in h)
c = {"type": "comparatif", "titre": "Ce qui change", "points": ["✕ Moquette", "✓ Bois"]}
hc = gabarit.slide_html(c, "insta", 3, 5, tmp)
check("points comparatif", "✕ Moquette" in hc and "✓ Bois" in hc)
check("pagination", "3/5" in hc)
check("cta porte le domaine", "chateliers.com" in gabarit.slide_html({"type": "cta", "titre": "A1"}, "insta", 5, 5, tmp))
pl = {"type": "accroche", "titre": "pov : il a enfin un vrai meuble", "image": "a.png", "plein": True}
hp = gabarit.slide_html(pl, "tiktok", 1, 8, tmp)
check("plein : classe", 'class="cadre accroche plein"' in hp)
check("plein : voile pour lisibilité", "linear-gradient" in hp)
hs = gabarit.slide_html({"type": "benefice", "image": "a.png", "plein": True}, "tiktok", 2, 8, tmp)
check("photo seule : pas de titre vide", "<h1" not in hs)
check("carte : packshot entier", "object-fit:contain" in gabarit.slide_html({"type": "cta", "titre": "A", "image": "a.png"}, "tiktok", 1, 2, tmp))
check("plein : cover", "object-fit:cover" in hp)
check("espace fine avant :", "radiateur\u202f: 20" in gabarit.slide_html({"type": "benefice", "titre": "Sur le radiateur : 20,90 €"}, "insta", 1, 2, tmp))
check("garde photo écrasée", ".photo" in gabarit.JS and "offsetHeight" in gabarit.JS)
check("unité collée au nombre", "40\u00a0cm" in gabarit.slide_html({"type": "preuve", "titre": "Une base de 40 cm"}, "insta", 1, 2, tmp))
check("zone sûre haute tiktok", "padding-top:250px" in h and "padding-top:250px" not in gabarit.slide_html(s, "insta", 1, 5, tmp))
sys.exit(1 if FAILED else 0)
