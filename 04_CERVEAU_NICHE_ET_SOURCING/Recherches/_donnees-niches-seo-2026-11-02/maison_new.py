import json,re,unicodedata
def norm(p):
    p=unicodedata.normalize('NFD',p.lower()); p=''.join(c for c in p if unicodedata.category(c)!='Mn')
    p=re.sub(r"[-']",' ',p); w=[x[:-1] if len(x)>3 and x.endswith(('s','x')) else x for x in p.split()]
    w=[x for x in w if x not in ('de','pour','en','a','le','la','les','d','du','des','l','un','une')]
    return ' '.join(sorted(w))
r=json.load(open('raw-maison.json'))
for seed,kws in r.items():
    ns=norm(seed); g=[k for k in kws if norm(k['p'])==ns]
    if not g:
        print(f"{0:>7}|{seed}|absent"); continue
    g.sort(key=lambda k:-k['v']); h=g[0]; cum=sum(k['v'] for k in g)
    tr=h.get('tr') or []
    ratio=round(min(tr)/max(tr),2) if tr and max(tr) else None
    print(f"{cum:>7}|{h['p']}|{h['v']}|{h['kd']}|{h['cpc']}|{ratio}|{h['in']}")
