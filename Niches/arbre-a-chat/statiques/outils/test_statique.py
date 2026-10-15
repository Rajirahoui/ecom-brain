#!/usr/bin/env python3
"""Tests de statique.py (pubs Meta image unique). Lancer : python3 test_statique.py (lance Chrome, ~20 s)"""
import sys, tempfile
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import statique  # noqa: E402

FAILED = []
def check(nom, cond):
    print(("OK   " if cond else "FAIL ") + nom)
    if not cond: FAILED.append(nom)

racine = Path(__file__).resolve().parents[2]
img = "assets/chat-a8-beige256/01-packshot.png"

annote = {"id": "S99", "format": "annote", "titre": "184 cm & 53 × 43 au sol", "image": img,
          "points": ["7 poteaux en sisal", "2 niches", "1 hamac"], "bas": "159 € · Livraison offerte"}
h = statique.html(annote, racine)
check("format 1080x1350", "width:1080px" in h and "height:1350px" in h)
check("échappement", "184 cm &amp; 53 ×" in h or "184 cm &amp; 53" in h)
check("trois étiquettes", h.count('class="etiquette') == 3)
check("pas de logo", "logo" not in h.lower())
check("marqueur de débord", "data-debord" in h)

for f, extra in [("duel", {"gauche": {"image": img, "texte": "A"}, "droite": {"image": img, "texte": "B"}}),
                 ("temoignage", {"citation": "superbe article", "source": "Avis d'un acheteur"}),
                 ("offre", {"sous_titre": "30 jours pour changer d'avis"}),
                 ("note", {"lignes": ["Une", "Deux"]}),
                 ("liste", {"lignes": [{"image": img, "texte": "Hamac", "prix": "34,90 €"}], "total": "98,70 €"}),
                 ("titre", {"sous_titre": "119 €"})]:
    s = {"id": "S98", "format": f, "titre": "Titre", "image": img, **extra}
    check(f"format {f} rendu", "<html" in statique.html(s, racine))

check("validation : tiret refusé", any("tiret" in e for e in statique.valider({**annote, "bas": "Beau — solide"}, racine)))
check("validation : urgence refusée", any("urgence" in e for e in statique.valider({**annote, "titre": "Dernière chance"}, racine)))
check("validation : image absente", any("introuvable" in e for e in statique.valider({**annote, "image": "x.png"}, racine)))
check("validation : plus de 3 bénéfices", any("bénéfices" in e for e in statique.valider({**annote, "points": ["a", "b", "c", "d"]}, racine)))
check("format titre : pas de collision de classe", 'class="cadre photo-titre plein"' in statique.html({"id": "S96", "format": "titre", "titre": "T", "image": img}, racine))
check("validation : conforme", statique.valider(annote, racine) == [])

sortie = Path(tempfile.mkdtemp())
pb = statique.rendre(annote, racine, sortie)
check("rendu sans problème", pb == [])
check("JPEG 1080x1350", Image.open(sortie / "S99.jpg").size == (1080, 1350))
long = {**annote, "id": "S97", "titre": "Anticonstitutionnellement " * 6}
check("débord détecté", any("déborde" in p for p in statique.rendre(long, racine, sortie)))
sys.exit(1 if FAILED else 0)
