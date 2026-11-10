# Résume la forme de chaque SERP (forme/forme.json) : ordre des blocs, hauteur du 1er site, nb de sites, type.
import json, sys
f = json.load(open('forme/forme.json'))
meta = {m['q']: m for m in json.load(open('meta.json'))}
AB = {'ANNONCES': 'Annonces', 'APERÇU IA': 'IA', 'SHOPPING SPONSO': 'Shopping sponso', 'PRODUITS (grille gratuite)': 'Produits', 'IMAGES': 'Images', 'VIDÉOS': 'Vidéos', 'QUESTIONS': 'Questions', 'LOCAL': 'Local', 'RECH. ASSOCIÉES': 'Rech. assoc.', 'MAGASINS': 'Magasins', 'FORUMS': 'Forums', 'SITE': 'Site'}
rows = []
for q, m in f.items():
    bl = [b for b in m['blocks'] if b['b'] != 'autre']
    seq = []
    for b in bl:
        lab = AB.get(b['b'], b['b'])
        if seq and seq[-1][0] == lab: seq[-1][1] += 1
        else: seq.append([lab, 1])
    s = ' > '.join(f"{l}×{n}" if n > 1 else l for l, n in seq)
    y = m['first_site_y']
    avant = [AB.get(b['b'], b['b']) for b in bl if y and b['y'] < y]
    hauteur = 'haute' if y and y < 500 else ('moyenne' if y and y < 860 else 'basse')
    # sites dans le 1er écran (y < 860) et dans les 2 premiers écrans
    s1 = sum(1 for b in bl if b['b'] == 'SITE' and b['y'] < 860)
    s2 = sum(1 for b in bl if b['b'] == 'SITE' and b['y'] < 1720)
    ads = sum(1 for b in bl if b['b'] in ('ANNONCES', 'SHOPPING SPONSO') and (not y or b['y'] < y))
    rows.append(dict(q=q, col=meta.get(q, {}).get('col', 'Accueil'), y=y, hauteur=hauteur, n=m['n_sites'], s1=s1, s2=s2, avant=avant, seq=s, pub_haut=ads > 0))
json.dump(rows, open('forme_resume.json', 'w'), ensure_ascii=False)
for r in rows:
    print(f"{r['hauteur']:8} y={r['y']}  sites={r['n']} (écran1 {r['s1']}, écran2 {r['s2']})  {r['q']:32} | {r['seq']}")
