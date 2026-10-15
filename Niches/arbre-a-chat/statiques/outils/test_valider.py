#!/usr/bin/env python3
"""Tests de valider.py. Lancer : python3 test_valider.py"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import valider  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

tmp = Path(tempfile.mkdtemp())
(tmp / "img.png").write_bytes(b"x")

def post(**kw):
    p = {"jour": "J01", "angle": "a", "source": "s", "produit": "p", "brief": "§3",
         "promo_reelle": None, "legende": "Légende.", "hashtags": ["#chat"],
         "slides": [{"type": "accroche", "titre": "T", "image": "img.png"},
                    {"type": "benefice", "titre": "B"},
                    {"type": "preuve", "titre": "P"},
                    {"type": "cta", "titre": "C"}]}
    p.update(kw); return p

check("post conforme", valider.valider_post(post(), tmp) == [])
check("trop peu de slides", any("slides" in e for e in valider.valider_post(post(slides=post()["slides"][:3]), tmp)))
s = post()["slides"]; s[0] = {"type": "benefice", "titre": "T"}
check("slide 1 pas accroche", any("accroche" in e for e in valider.valider_post(post(slides=s), tmp)))
check("tiret cadratin", any("tiret" in e for e in valider.valider_post(post(legende="Beau — solide"), tmp)))
check("fausse urgence", any("urgence" in e for e in valider.valider_post(post(legende="Plus que 3 en stock !"), tmp)))
check("remise sans promo", any("promo" in e for e in valider.valider_post(post(legende="-20 % ce week-end"), tmp)))
check("remise avec promo", valider.valider_post(post(legende="-20 % ce week-end", promo_reelle="remise auto 2026-10-20"), tmp) == [])
s = post()["slides"]; s[1] = {"type": "benefice", "titre": "B", "image": "absente.png"}
check("image absente", any("absente.png" in e for e in valider.valider_post(post(slides=s), tmp)))
check("champ manquant", any("source" in e for e in valider.valider_post({k: v for k, v in post().items() if k != "source"}, tmp)))
s = post()["slides"]; s[1] = {"type": "inconnu", "titre": "B"}
check("type inconnu", any("inconnu" in e for e in valider.valider_post(post(slides=s), tmp)))
s = post()["slides"]; s[1] = {"type": "benefice", "titre": "x" * 90}
check("titre trop long", any("long" in e for e in valider.valider_post(post(slides=s), tmp)))
for txt in ["Aujourd’hui seulement", "Il n'en reste que 3", "Derniers exemplaires", "Dernière chance",
            "Quantités limitées", "Offre limitée", "Ne tardez pas", "Jusqu'à épuisement des stocks", "Dépêche-toi"]:
    check(f"urgence : {txt}", any("urgence" in e for e in valider.valider_post(post(legende=txt), tmp)))
for txt in ["−20 % sur tout", "20 % de remise", "Économisez 30 €", "Au lieu de 199 €", "Soldes d'hiver", "Moitié prix"]:
    check(f"remise : {txt}", any("promo" in e for e in valider.valider_post(post(legende=txt), tmp)))
for txt in ["Expédié dans 48 h", "Il pèse plus que 10 kg", "Réduit l'usure de 30-40 %"]:
    check(f"légitime : {txt}", valider.valider_post(post(legende=txt), tmp) == [])
lot = [post(jour="J01", angle="a"), post(jour="J02", angle="a")]
check("angle répété", any("angle" in e for e in valider.valider_lot(lot, tmp)))
check("jour en double", any("J01" in e for e in valider.valider_lot([post(), post(angle="b")], tmp)))
check("lot conforme", valider.valider_lot([post(jour="J01", angle="a"), post(jour="J02", angle="b")], tmp) == [])

sys.exit(1 if FAILED else 0)
