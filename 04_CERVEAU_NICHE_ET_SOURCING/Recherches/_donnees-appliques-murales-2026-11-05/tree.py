import sys
sys.argv = ['x']
exec(open('menu.py').read().split('fmt = lambda')[0])
from fr import FR, COLFR
fmt = lambda n: f"{n:,}".replace(',', ' ')
cap = lambda s: s[0].upper() + s[1:]
out = {}
for country, (DB, home, cols) in MENUS.items():
    h = DB[home]
    L = [f"{home.upper()} ({FR[home]}) · {fmt(h['v'])} · KD {h['kd']}  [page d'accueil]"]
    for i, (en, fr, kws) in enumerate(cols):
        last = i == len(cols) - 1
        rows = sorted((DB[k] for k in kws), key=lambda r: -r['v'])
        L.append(('└─ ' if last else '├─ ') + f"{en} ({COLFR[en]})")
        for j, r in enumerate(rows):
            miss = r['p'] not in FR
            if miss: print('MANQUE FR', r['p']); sys.exit(1)
            L.append(('   ' if last else '│  ') + ('└─ ' if j == len(rows) - 1 else '├─ ') + f"{cap(r['p'])} ({FR[r['p']]}) · {fmt(r['v'])} · KD {r['kd']}")
    out[country] = '\n'.join(L)
    open(f'Mega menu {country} (EN + FR).txt', 'w').write(out[country] + '\n')
print(out['US']); print(); print(out['UK'])
