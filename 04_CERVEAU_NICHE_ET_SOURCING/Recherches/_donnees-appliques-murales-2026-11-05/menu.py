import json, sys
from xml.sax.saxutils import quoteattr
d = json.load(open('km5.json'))
US = {}
for k in ('us|wall sconce', 'us|sconce'):
    for r in d[k]: US.setdefault(r['p'], r)
UK = {r['p']: r for r in d['uk|wall light']}
MENUS = {
 'US': (US, 'wall sconces', [
  ('BY ROOM', 'Par pièce', ['bathroom sconces', 'wall sconces for bedroom', 'wall sconces for living room', 'hallway wall sconce', 'bedside sconces', 'kitchen sconces', 'wall sconces staircase', 'dining room wall sconces', 'fireplace sconces']),
  ('OUTDOOR', 'Extérieur', ['outdoor sconces', 'modern outdoor sconces', 'outdoor wall lantern sconce']),
  ('BY POWER', 'Par alimentation', ['plug in wall sconce', 'battery operated wall sconces', 'rechargeable wall sconce', 'wireless wall sconce', 'cordless wall sconce', 'led wall sconces', 'hardwired wall sconce', 'stick on wall sconce']),
  ('BY STYLE', 'Par style', ['contemporary wall sconces', 'modern wall sconces', 'antique wall sconces', 'vintage wall sconce', 'mid century wall sconce', 'rustic wall sconces', 'art deco wall sconces', 'traditional wall sconces', 'decorative wall sconces', 'farmhouse wall sconce', 'unique wall sconces', 'industrial wall sconce']),
  ('BY MATERIAL', 'Par matière', ['brass wall sconce', 'alabaster wall sconce', 'antique brass wall sconce', 'ceramic wall sconce', 'wood wall sconce', 'bronze wall sconce', 'rattan wall sconce', 'polished nickel sconce', 'crystal wall sconce', 'glass wall sconce', 'milk glass sconce', 'marble wall sconce']),
  ('BY COLOR', 'Par couleur', ['black wall sconce', 'gold wall sconces', 'white wall sconce', 'brushed nickel wall sconce', 'chrome wall sconce', 'green wall sconce']),
  ('BY TYPE AND SIZE', 'Par type et taille', ['swing arm wall sconce', 'wall sconce with switch', 'large wall sconces', 'adjustable wall sconce', 'small wall sconces', 'double sconce', 'up down wall sconce', 'dimmable wall sconce', 'flush mount wall sconce', 'wall sconce with pull chain']),
 ]),
 'UK': (UK, 'wall lights', [
  ('BY ROOM', 'Par pièce', ['wall lights for living room', 'bathroom wall lights', 'wall lights for bedroom', 'bedside wall lights', 'kitchen wall lights', 'hallway wall lights', 'conservatory wall lights']),
  ('OUTDOOR', 'Extérieur', ['outdoor wall lights', 'solar wall lights', 'garden wall lights', 'outdoor wall lights with sensor', 'modern outdoor wall lights', 'black outdoor wall lights', 'led outdoor wall lights', 'contemporary outdoor wall lights', 'outdoor lantern wall light', 'up down outdoor wall light', 'brass outdoor wall light']),
  ('BY POWER', 'Par alimentation', ['rechargeable wall light', 'plug in wall lights', 'battery operated wall lights', 'wireless wall lights', 'led wall lights', 'stick on wall lights']),
  ('BY STYLE', 'Par style', ['modern wall lights', 'contemporary wall lights', 'vintage wall lights', 'industrial wall lights', 'art deco wall lights', 'retro wall lights', 'designer wall lights', 'traditional wall lights', 'tiffany wall lights', 'mid century wall lights', 'antique wall lights', 'unusual wall lights']),
  ('BY MATERIAL', 'Par matière', ['brass wall lights', 'antique brass wall light', 'glass wall lights', 'ceramic wall lights', 'wooden wall lights', 'plaster wall lights', 'crystal wall lights', 'alabaster wall light', 'rattan wall light', 'marble wall light']),
  ('BY COLOUR', 'Par couleur', ['black wall lights', 'gold wall lights', 'bronze wall lights', 'chrome wall lights', 'silver wall lights', 'copper wall lights', 'white wall lights']),
  ('BY TYPE AND SIZE', 'Par type et taille', ['up and down wall lights', 'wall light with switch', 'wall lights with pull cord', 'picture wall light', 'double wall lights', 'dimmable wall lights', 'smart wall light', 'small wall lights', 'large wall lights', 'adjustable wall light']),
 ]),
}
fmt = lambda n: f"{n:,}".replace(',', ' ')
cap = lambda s: s[0].upper() + s[1:]
for country, (DB, home, cols) in MENUS.items():
    h = DB[home]
    md = [f"### {country} — page d'accueil : {home.upper()} · {fmt(h['v'])} · KD {h['kd']}", '']
    opml = ['<?xml version="1.0" encoding="UTF-8"?>', '<opml version="2.0">', f"<head><title>{home.upper()} · {fmt(h['v'])} · KD {h['kd']} (home page)</title></head>", '<body>']
    total = 0; n = 0
    for en, fr, kws in cols:
        rows = []
        for k in kws:
            if k not in DB: print('MANQUE', country, k); sys.exit(1)
            rows.append(DB[k])
        rows.sort(key=lambda r: -r['v'])
        s = sum(r['v'] for r in rows); total += s; n += len(rows)
        md += [f"**{fr} ({en})** · {fmt(s)}", '', '| Collection | Volume | KD |', '|---|---|---|']
        md += [f"| {cap(r['p'])} | {fmt(r['v'])} | {r['kd']} |" for r in rows] + ['']
        opml.append(f"<outline text={quoteattr(en)}>")
        opml += [f"<outline text={quoteattr(cap(r['p']) + ' · ' + fmt(r['v']) + ' · KD ' + str(r['kd']))}/>" for r in rows]
        opml.append('</outline>')
    opml += ['</body>', '</opml>']
    md.insert(1, f"{n} collections · {fmt(total)} recherches/mois cumulées")
    open(f'menu_{country}.md', 'w').write('\n'.join(md))
    open(f'Mega menu wall {"sconces US" if country == "US" else "lights UK"} (EN).opml', 'w').write('\n'.join(opml))
    print(country, n, total)
