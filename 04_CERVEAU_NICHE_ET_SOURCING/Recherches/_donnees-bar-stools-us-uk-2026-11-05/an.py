import json, sys
d = json.load(open('out.json'))
for DB in d:
    print('########', DB)
    for ph, s in d[DB]['sr'].items():
        sm = s['sum'] or {}
        print(f"\n== {ph} | variantes {sm.get('total')} | volume total {sm.get('total_volume')}")
        for o in s['org']:
            print(f"  {o['pos']:>3} {o['d'][:38]:38} tr={o.get('tr')} kw={o.get('kw')} rd={o.get('rd')} as={o.get('as')}  {o['u'][-60:]}")
    allk = {}
    for rows in d[DB]['km'].values():
        for r in rows: allk[r['p']] = r
    print('\n-- variantes 1001-10000 KD<=29 + total niche')
    for p, t in d[DB]['tot'].items():
        r = allk[p]; tr = r.get('tr') or []
        ratio = round(min(tr)/max(tr), 2) if tr and max(tr) else None
        print(f"  {r['v']:>6} KD{r['kd']:>3} total={t.get('total_volume')} creux/pic={ratio}  {p}")
