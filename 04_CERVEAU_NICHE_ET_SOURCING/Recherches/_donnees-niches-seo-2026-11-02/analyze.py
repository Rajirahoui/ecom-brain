import json, unicodedata, re, os, sys
S="/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/f9515aa1-ca6b-40f1-ad4f-7ce05b583af3/scratchpad/semrush"; R="/Users/redle/Desktop/Ecom Brain/04_CERVEAU_NICHE_ET_SOURCING/Recherches/_donnees-grande-recherche-maison-2026-10-27"
pool={}
def add(p,v,kd,cpc,intents,tr,src):
    if p in pool: return
    pool[p]=dict(p=p,v=v or 0,kd=kd,cpc=cpc,i=intents,tr=tr,src=src)
for f in ['raw.json','raw2.json','raw-tb.json']:
    fp=os.path.join(S,f)
    if not os.path.exists(fp): continue
    for seed,ks in json.load(open(fp)).items():
        for k in ks: add(k['p'],k['v'],k['kd'],k['cpc'],k['in'],k['tr'],seed)
for f in ['raw-mobilier.json','raw-petit-mobilier.json','raw.json']:
    for seed,ks in json.load(open(os.path.join(R,f))).items():
        for k in ks: add(k['phrase'],k['volume'],k['kd'],k['cpc'],k['intents'],None,seed+'*')
def norm(p):
    p=unicodedata.normalize('NFD',p.lower()); p=''.join(c for c in p if unicodedata.category(c)!='Mn')
    p=re.sub(r"[-']",' ',p); w=[x[:-1] if len(x)>3 and x.endswith(('s','x')) else x for x in p.split()]
    w=[x for x in w if x not in ('de','pour','en','a','le','la','les','d','du','des','l','un','une')]
    return ' '.join(sorted(w))
groups={}
for k in pool.values():
    groups.setdefault(norm(k['p']),[]).append(k)
rows=[]
for g,ks in groups.items():
    ks.sort(key=lambda k:-k['v']); h=ks[0]
    cum=sum(k['v'] for k in ks)
    kds=[k['kd'] for k in ks if k['kd'] is not None]
    rows.append(dict(head=h['p'],cum=cum,v=h['v'],kd=h['kd'],cpc=h['cpc'],i=h['i'],tr=h['tr'],forms=len(ks),src=h['src']))
minv=int(sys.argv[1]) if len(sys.argv)>1 else 10000; maxkd=int(sys.argv[2]) if len(sys.argv)>2 else 32
sel=[r for r in rows if r['cum']>=minv and r['kd'] is not None and r['kd']<=maxkd and len(r['head'].split())<=4 and r['i']!=[1]]
sel.sort(key=lambda r:-r['cum'])
print(len(pool),'mots |',len(sel),'candidats')
for r in sel:
    tr=r['tr']; t=f"{min(tr)}-{max(tr)}" if tr else '?'
    print(f"{r['cum']:>7} {r['v']:>7} KD{r['kd']:>3} cpc{r['cpc'] or 0:>5} in{r['i']} tr{t:>7} f{r['forms']} | {r['head']}  [{r['src']}]")

def look(*phr):
    out=[]
    for p in phr:
        n=norm(p); ks=groups.get(n,[])
        out.append((p, sum(k['v'] for k in ks), [(k['p'],k['v'],k['kd'],k['tr']) for k in ks]))
    return out
