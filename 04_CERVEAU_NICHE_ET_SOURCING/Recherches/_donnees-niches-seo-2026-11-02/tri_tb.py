import json,re,unicodedata
def norm(p):
    p=unicodedata.normalize('NFD',p.lower()); p=''.join(c for c in p if unicodedata.category(c)!='Mn')
    p=re.sub(r"[-']",' ',p); w=[x[:-1] if len(x)>3 and x.endswith(('s','x')) else x for x in p.split()]
    w=[x for x in w if x not in ('de','pour','en','a','le','la','les','d','du','des','l','un','une')]
    return ' '.join(sorted(w))
pool={}
import glob
for f in ['raw-snow-tb.json','raw-snow2.json']+sorted(glob.glob('raw*.json')):
    try: d=json.load(open(f))
    except Exception: continue
    it=d.items() if isinstance(d,dict) else []
    for s,ks in it:
        if not isinstance(ks,list): continue
        for k in ks:
            if isinstance(k,dict) and 'p' in k: pool.setdefault(k['p'],k)
bar=[k for k in pool.values() if re.search(r'\bbar\b',k['p']) and re.search(r'tabouret|chaise|si[eè]ge',k['p'])]
groups={}
for k in bar: groups.setdefault(norm(k['p']),[]).append(k)
rows=[]
for g,ks in groups.items():
    ks.sort(key=lambda k:-k['v']); h=ks[0]
    rows.append(dict(g=g,head=h['p'],cum=sum(k['v'] for k in ks),v=h['v'],kd=h['kd'],cpc=h.get('cpc'),i=h.get('in'),forms=[k['p'] for k in ks]))
rows.sort(key=lambda r:-r['cum'])
json.dump(rows,open('tri_tb_groups.json','w'),ensure_ascii=False)
print('groupes',len(rows),'>=500',sum(1 for r in rows if r['cum']>=500),'>=100',sum(1 for r in rows if r['cum']>=100),'vol tot',sum(r['cum'] for r in rows))
