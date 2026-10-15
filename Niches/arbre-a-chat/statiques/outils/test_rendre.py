#!/usr/bin/env python3
"""Tests de rendre.py (lance Chrome headless, ~30 s). Lancer : python3 test_rendre.py"""
import sys, tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rendre  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

racine = Path(__file__).resolve().parents[2]  # Niches/arbre-a-chat
sortie = Path(tempfile.mkdtemp())
post = {"jour": "J99", "angle": "a", "source": "s", "produit": "A1", "brief": "§3", "promo_reelle": None,
        "legende": "Une légende.", "hashtags": ["#arbreachat", "#chat"],
        "slides": [{"type": "accroche", "titre": "Un vrai meuble pour votre chat", "image": "assets/chat-a1-184/02-salon.png"},
                   {"type": "benefice", "titre": "Bois et sisal", "sous_titre": "Rien qui peluche.", "image": "assets/chat-a1-184/03-matiere.png"},
                   {"type": "comparatif", "titre": "Ce qui change", "points": ["✕ Moquette grise", "✓ Bois clair"]},
                   {"type": "cta", "titre": "A1, 184 cm", "image": "assets/chat-a1-184/01-packshot.png"}]}
pb = rendre.rendre_post(post, racine, sortie)
d = sortie / "J99"
check("aucun problème", pb == [])
check("8 JPEG", len(list(d.glob("tiktok-*.jpg"))) == 4 and len(list(d.glob("insta-*.jpg"))) == 4)
check("taille tiktok", Image.open(d / "tiktok-01.jpg").size == (1080, 1920))
check("taille insta", Image.open(d / "insta-01.jpg").size == (1080, 1350))
check("pas de PNG résiduel", not list(d.glob("*.png")))
check("planche", (d / "planche.jpg").is_file())
lg = (d / "legende.txt").read_text()
check("légende + hashtags", "Une légende." in lg and "#arbreachat #chat" in lg)
long = dict(post, jour="J98", slides=[dict(post["slides"][0], titre="Anticonstitutionnellement " * 8)] + post["slides"][1:])
pb = rendre.rendre_post(long, racine, sortie)
check("débord détecté", any("déborde" in p for p in pb))
court = dict(post, jour="J97", slides=post["slides"][:4])
(sortie / "J97").mkdir(exist_ok=True); (sortie / "J97" / "tiktok-08.jpg").write_bytes(b"x")
rendre.rendre_post(court, racine, sortie)
check("JPEG périmé supprimé", not (sortie / "J97" / "tiktok-08.jpg").exists())
ecrase = dict(post, jour="J96", slides=post["slides"][:3] + [{"type": "cta", "titre": "x" * 75, "sous_titre": "y " * 70,
              "points": ["un", "deux", "trois", "quatre", "cinq"], "image": "assets/chat-a8-beige256/01-packshot.png"}])
check("photo écrasée signalée", any("déborde" in p and "slide 4" in p for p in rendre.rendre_post(ecrase, racine, sortie)))
sys.exit(1 if FAILED else 0)
