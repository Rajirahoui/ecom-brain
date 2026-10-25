"""Lot des photos humaines, usage : python3 outils/lot_humaines.py (Raji, 24/10) : genere puis publie chaque galerie ; s'arrete a la premiere erreur.
Relancable : generer saute les slides deja la, publier est idempotent par alt."""
import sys
from pathlib import Path
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
import carrousel_peluches as cp

FAITES = {"ours-boucle", "doudou-plat-lapin"}
cles = [k for k in cp.GALERIES if k not in FAITES]
# une relance ne repasse pas par Shopify pour les galeries deja publiees : chaque appel de trop est une coupure reseau possible
FAIT = Path(__file__).with_name(".lot_humaines_fait")
fait = set(FAIT.read_text().split()) if FAIT.exists() else set()
for i, k in enumerate(cles, 1):
    if k in fait:
        continue
    hum = [s[0] for s in cp.PRODUITS[k]["slides"] if s[0] in ("21", "22", "23", "24")]
    print(f"[{i}/{len(cles)}] {k} {hum}", flush=True)
    cp.generer(k, hum)
    cp.publier(k)
    with FAIT.open("a") as f:
        f.write(k + "\n")
print("LOT_FINI", flush=True)
