# objets-export : relit un export TrendTrack (format ttSweep) avec des criteres PRODUIT seulement
# (aucun chiffre de pubs TT ne sert a exclure : consigne du user du 05/11) + best-seller = objet physique.
# Complement de ftrend4.py, qui, lui, ecarte encore sur les pays et le ratio des pubs TT.
# Usage : python -I -X utf8 objets-export.py <export> [maxFiches=30] [minPubsTT=15]
import json, re, sys
src = sys.argv[1]; pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 30; amin = int(sys.argv[3]) if len(sys.argv) > 3 else 15
code = open('ftrend3.py', encoding='utf-8').read()
R = {n: re.compile(eval(re.search(n + r" = re\.compile\((r\".*?\")\)\n", code, re.S).group(1))) for n in ('EXTRA', 'LAB', 'FASH')}
src_obj = open('objets-p2.py', encoding='utf-8').read()
OBJ = re.compile(eval(re.search(r'OBJ = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
BAD = re.compile(eval(re.search(r'BAD = re\.compile\((r".*?")\)\n', src_obj, re.S).group(1)))
d = json.loads(open(src, encoding='utf-8', errors='ignore').read())
while isinstance(d, str): d = json.loads(d)
if isinstance(d, dict): d = d.get('rows', [])
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
out = []
for r in d:
    dom = (r.get('d') or '').lower().replace('www.', '')
    p = int(r.get('p') or 0); a = int(r.get('a') or 0)
    if not 1 <= p <= pmax or a < amin: continue
    b = [x for x in (r.get('best') or []) if isinstance(x, dict) and not R['EXTRA'].search(x.get('t') or '')]
    if not b: continue
    t = b[0].get('t') or ''
    if R['LAB'].search(t) or R['FASH'].search(t) or BAD.search(t) or not OBJ.search(t): continue
    if dom.split('.')[0] in lot: continue
    if (r.get('cur') or '').upper() not in ('USD', 'GBP', 'CAD', 'AUD', 'EUR', 'NZD'): continue
    acs = r.get('acs') or {}
    top = ','.join(k for k, v in sorted(acs.items(), key=lambda kv: -(kv[1] or 0))[:3]) if isinstance(acs, dict) else ''
    out.append((a, dom, p, b[0].get('pr'), b[0].get('pub'), top, t, 'vu' if dom in seen else 'NEUF'))
out.sort()
print(len(out), 'boutiques objets')
for a, dom, p, pr, pub, top, t, v in out:
    print(f"{v:4} {dom[:28]:28} A{a:>4} p{p:>2} {str(pr)[:6]:6} {pub} {top[:9]:9} | {t[:55]}")
