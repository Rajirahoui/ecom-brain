import sys, html
sys.argv = ['x']
exec(open('menu.py').read().split('fmt = lambda')[0])
from fr import FR, COLFR
fmt = lambda n: f"{n:,}".replace(',', ' ')
cap = lambda s: s[0].upper() + s[1:]
CSS = open('/Users/redle/Desktop/Ecom Brain/04_CERVEAU_NICHE_ET_SOURCING/Recherches/_donnees-rectangle-table-2026-11-05/Mega menu rectangle table (EN) — org chart.html').read().split('<style>')[1].split('</style>')[0]
COLORS = ['#2563eb', '#059669', '#d97706', '#7c3aed', '#db2777', '#0891b2', '#475569']
LAB = {'US': ('WALL SCONCES', 'SEMrush US', 'États-Unis'), 'UK': ('WALL LIGHTS', 'SEMrush UK', 'Royaume-Uni')}
for country, (DB, home, cols) in MENUS.items():
    h = DB[home]; t, src, pays = LAB[country]
    cols2 = sorted(cols, key=lambda c: -sum(DB[k]['v'] for k in c[2]))
    out = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Méga menu {t} ({country})</title><style>{CSS}</style></head><body>',
           f'<div class="root"><b>{t}</b><span>Page d\'accueil · {fmt(h["v"])} recherches/mois · KD {h["kd"]} · {FR[home]} ({pays})</span></div>',
           f'<div class="legend">Méga menu · {src}, volume du mot exact (forme la plus cherchée) · KD = difficulté · colonnes et collections rangées par volume · 2026-11-05</div>',
           '<div class="trunk"></div><div class="row">']
    for i, (en, fr, kws) in enumerate(cols2):
        c = COLORS[i % len(COLORS)]
        rows = sorted((DB[k] for k in kws), key=lambda r: -r['v'])
        out.append(f'<div class="col"><div class="head" style="background:{c}">{html.escape(en.capitalize())}<small>{COLFR[en].capitalize()} · {fmt(sum(r["v"] for r in rows))} recherches</small></div>')
        for r in rows:
            out.append(f'<div class="c" style="border-color:{c}"><b>{html.escape(cap(r["p"]))}</b><em>{html.escape(FR[r["p"]])}</em><i>{fmt(r["v"])} /mois · KD {r["kd"]}</i></div>')
        out.append('</div>')
    out.append('</div></body></html>')
    open(f'Mega menu {t.title()} {country} — organigramme.html', 'w').write('\n'.join(out))
    print(country, len(cols2))
