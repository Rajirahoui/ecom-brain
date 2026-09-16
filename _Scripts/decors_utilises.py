#!/usr/bin/env python3
"""decors_utilises.py — liste tous les décors déjà utilisés dans la niche.

Pourquoi : la règle « des décors neufs à chaque produit » ne vaut que si on peut
la vérifier avant de générer. Ce script lit tous les `RECHERCHE-DECORS.md` de la
niche, en sort les scènes et les URLs de photos réelles, et signale les doublons.

Usage :
  python3 _Scripts/decors_utilises.py [niche]            # inventaire + doublons
  python3 _Scripts/decors_utilises.py [niche] --exclure  # bloc prêt à coller dans un brief
"""
import re, sys, glob, os, collections

niche = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "luminaires"
mode_exclure = "--exclure" in sys.argv
racine = f"Niches/{niche}/assets"

scenes = []          # (produit, titre de scène)
urls = {}            # url -> [produits]

for chemin in sorted(glob.glob(f"{racine}/**/RECHERCHE-DECORS.md", recursive=True)):
    produit = os.path.basename(os.path.dirname(chemin))
    texte = open(chemin, encoding="utf-8").read()
    for titre in re.findall(r"^##+\s+(.+)$", texte, flags=re.M):
        t = titre.strip()
        # On écarte les titres d'organisation, qui ne sont pas des décors.
        if re.search(r"méthode|règle|répartition|constat|ordre|arbitrage|cadre|sélection|recomposition|contrôle", t, re.I):
            continue
        scenes.append((produit, re.sub(r"^\d+[\.\)]?\s*", "", t)))
    for u in re.findall(r"https?://[^\s\)\]]+", texte):
        if re.search(r"\.(jpg|jpeg|png|webp)", u, re.I):
            urls.setdefault(u, []).append(produit)

if mode_exclure:
    print("DÉCORS DÉJÀ PUBLIÉS DANS LA NICHE — AUCUN NE PEUT RESERVIR")
    par_produit = collections.defaultdict(list)
    for produit, scene in scenes:
        par_produit[produit].append(scene)
    for produit in sorted(par_produit):
        print(f"\n{produit} :")
        for s in par_produit[produit]:
            print(f"  - {s}")
    sys.exit(0)

print(f"niche {niche} · {len(set(p for p, _ in scenes))} passes · {len(scenes)} décors · {len(urls)} photos réelles")
doublons = {u: p for u, p in urls.items() if len(set(p)) > 1}
if doublons:
    print(f"\nPHOTOS RÉUTILISÉES D'UN PRODUIT À L'AUTRE — {len(doublons)}")
    for u, produits in doublons.items():
        print(f"  {', '.join(sorted(set(produits)))}\n    {u[:110]}")
else:
    print("\nAucune photo réelle réutilisée d'un produit à l'autre.")

mots = collections.Counter()
for _, s in scenes:
    for m in re.findall(r"[A-Za-zÀ-ÿ]{5,}", s.lower()):
        if m not in ("decor", "décor", "photo", "image", "lampe", "avec", "deux", "trois", "dans", "pour", "chez"):
            mots[m] += 1
print("\nMOTIFS LES PLUS REPRIS DANS LES NOMS DE SCÈNES")
for m, n in mots.most_common(12):
    marque = "  ← trop repris" if n >= 5 else ""
    print(f"  {n:3d}  {m}{marque}")
