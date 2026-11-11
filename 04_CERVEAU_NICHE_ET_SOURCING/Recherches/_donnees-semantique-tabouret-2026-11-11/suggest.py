# Suggestions Google FR (API publique de saisie semi-automatique), par collection du méga menu.
# Sortie : suggest.json = {collection: {requete: [suggestions]}}
import json, time, random, string, sys, urllib.parse, urllib.request, concurrent.futures as cf, openpyxl
sys.stdout.reconfigure(encoding='utf-8')
XL = '../2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx'
wb = openpyxl.load_workbook(XL, read_only=True)
cols = ['tabouret de bar'] + [r[2].lower() for r in wb['Collections'].iter_rows(min_row=5, values_only=True) if r[2] and r[0]]
PRE = ['quel', 'quelle', 'quels', 'quelles', 'comment', 'pourquoi', 'combien', 'meilleur', 'avis', 'est-ce que', 'peut-on', 'faut-il']
SUF = list(string.ascii_lowercase) + ['pour', 'avec', 'sans', 'ou', 'vs', 'qui', 'hauteur', 'prix', 'lot']
EXTRA = ['quelle hauteur tabouret', 'hauteur tabouret', 'tabouret ilot', 'tabouret ilot central', 'tabouret plan de travail', 'tabouret cuisine ouverte',
         'comment choisir tabouret', 'tabouret de bar mal de dos', 'tabouret de bar confortable', 'tabouret de bar enfant', 'tabouret de bar repose pied',
         'tabouret de bar qui', 'tabouret de bar ne', 'tabouret de bar trop', 'tabouret de bar se', 'chaise haute cuisine', 'chaise ilot central',
         'combien de tabouret', 'espace entre tabouret', 'tabouret de bar ou chaise', 'tabouret de bar raye', 'tabouret de bar parquet', 'tabouret de bar entretien',
         'nettoyer tabouret de bar', 'tabouret de bar grince', 'tabouret de bar bancal', 'tabouret de bar stable', 'tabouret de bar lourd', 'tabouret de bar montage']
def jobs():
    for c in cols:
        yield c, c
        for s in SUF: yield c, f'{c} {s}'
        for p in PRE: yield c, f'{p} {c}'
    for e in EXTRA:
        yield '_persona', e
        for s in 'abcdefghijlmnopqrstv': yield '_persona', f'{e} {s}'
def get(q):
    u = 'https://suggestqueries.google.com/complete/search?client=firefox&hl=fr&gl=fr&q=' + urllib.parse.quote(q)
    for t in range(4):
        try:
            time.sleep(0.15 + random.random() * 0.25)
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=15) as r:
                return json.loads(r.read().decode('utf-8', 'replace'))[1]
        except Exception as e:
            time.sleep(3 * (t + 1))
    return None
J = list(jobs()); print(len(J), 'requêtes', len(cols), 'collections')
out, fails = {}, 0
with cf.ThreadPoolExecutor(6) as ex:
    for (c, q), s in zip(J, ex.map(lambda j: get(j[1]), J)):
        if s is None: fails += 1; continue
        out.setdefault(c, {})[q] = s
json.dump(out, open('suggest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('fini, échecs', fails, 'suggestions uniques', len({x for d in out.values() for l in d.values() for x in l}))
