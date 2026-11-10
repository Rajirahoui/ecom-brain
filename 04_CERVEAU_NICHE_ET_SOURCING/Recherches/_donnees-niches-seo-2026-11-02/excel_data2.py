import json,re,unicodedata,glob
def norm(p):
    p=unicodedata.normalize('NFD',p.lower()); p=''.join(c for c in p if unicodedata.category(c)!='Mn')
    p=re.sub(r"[-']",' ',p); w=[x[:-1] if len(x)>3 and x.endswith(('s','x')) else x for x in p.split()]
    w=[x[:-1] if x.endswith('e') and len(x)>4 and x[:-1] in ('noir','vert','gris','bleu','pivotant','pliant','moderne','marron') else x for x in w]
    w=[x for x in w if x not in ('de','pour','en','a','le','la','les','d','du','des','l','un','une','et','avec')]
    return ' '.join(sorted(w))
pool={}
for f in ['raw-snow-tb.json','raw-snow2.json']+sorted(glob.glob('raw*.json')):
    try: d=json.load(open(f))
    except Exception: continue
    if not isinstance(d,dict): continue
    for s,ks in d.items():
        if isinstance(ks,list):
            for k in ks:
                if isinstance(k,dict) and 'p' in k: pool.setdefault(k['p'],k)
groups={}
for k in pool.values(): groups.setdefault(norm(k['p']),[]).append(k)
for ks in groups.values(): ks.sort(key=lambda k:-k['v'])
def grp(t): return groups.get(norm(t),[])
rows=json.load(open('../pwmcp/rows4.json',encoding='utf-8'))
coll=[];col=None
for l,t in rows:
    name=t.split(' · ')[0]
    if 'lot' in name.lower(): continue
    if l==1:
        col='Chaises de bar' if '·' in t else name.capitalize()
        if '·' in t: coll.append(dict(colonne=col,kw='Chaise de bar',statut='sur la carte'))
        continue
    coll.append(dict(colonne=col,kw=name,statut='sur la carte'))
NEW=[('Chaises de bar','Chaise de bar pliante'),('Chaises de bar','Chaise de bar verte'),('Chaises de bar','Chaise de bar tissu'),('Chaises de bar','Chaise de bar pivotante'),('Chaises de bar','Chaise de bar scandinave'),('Chaises de bar','Chaise de bar en osier'),('Chaises de bar','Chaise de bar 65 cm'),('Chaises de bar','Chaise de bar avec accoudoir'),('Chaises de bar','Chaise de bar cuir'),('Chaises de bar','Chaise de bar terracotta'),('Chaises de bar','Chaise de bar velours'),
('Par matière','Tabouret de bar métal'),('Par matière','Tabouret de bar plastique'),('Par fonction','Tabouret de bar sans dossier'),('Par couleur','Tabouret de bar blanc et bois'),('Par couleur','Tabouret de bar noir et bois'),('Par couleur','Tabouret de bar bleu canard'),('Par couleur','Tabouret de bar marron'),('Par style','Tabouret de bar design italien'),('Par style','Tabouret de bar moderne'),('Par usage','Tabouret de bar cuisine'),('Par usage','Tabouret de bar professionnel')]
for c,k in NEW: coll.append(dict(colonne=c,kw=k,statut='proposée'))
EXTRA={'Chaise de bar':['chaise haute bar','chaise haute de bar'],'Chaise de bar cuisine':['chaise haute bar cuisine'],'Tabouret de bar réglable':['tabouret de bar reglable hauteur'],'Tabouret de bar pliant':['tabouret de bar pliable'],'Chaise de bar réglable':['chaise de bar hauteur reglable'],'Tabouret de bar 65 cm':['tabouret de bar hauteur 65 cm'],'Tabouret de bar design':['tabouret de bar design original'],'Tabouret de bar noir et bois':['tabouret de bar bois noir'],'Tabouret de bar blanc et bois':['tabouret de bar blanc bois']}
used=set()
def slug(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
for c in coll:
    ks=list(grp(c['kw'])); used.add(norm(c['kw']))
    for e in EXTRA.get(c['kw'],[]):
        if norm(e) not in used: ks+=grp(e); used.add(norm(e))
    ks.sort(key=lambda k:-k['v'])
    h=ks[0] if ks else {'p':c['kw'],'v':0,'kd':None}
    c.update(cum=sum(k['v'] for k in ks),exact=next((k['v'] for k in ks if norm(k['p'])==norm(c['kw'])),h['v']),kd=next((k['kd'] for k in ks if norm(k['p'])==norm(c['kw'])),h['kd']),
             sec=', '.join(k['p'] for k in ks if k['v']>=20 and k['p'].lower()!=c['kw'].lower())[:500],url='/collections/'+slug(c['kw']))
home_terms=['tabouret de bar','tabourets hauts de bar','chaise tabouret de bar','chaises et tabouret de bar','tabouret haut','tabouret de bar pas cher','chaise de bar pas cher']
home=[]
for t in home_terms:
    ks=grp(t)
    if ks and norm(t) not in used:
        used.add(norm(t)); home.append(dict(kw=ks[0]['p'],cum=sum(k['v'] for k in ks),kd=ks[0]['kd'],sec=', '.join(k['p'] for k in ks[1:] if k['v']>=20)[:400]))
BRANDS=re.compile(r"\b(ikea|maison du monde|maisons du monde|leroy|merlin|conforama|but|gifi|amazon|cdiscount|redoute|alinea|castorama|action|lidl|aldi|centrakor|kave|sklum|westwing|vente unique|made in meubles|habitat|fly|atlas|home24|tikamoon|sweeek|drawer|bobochic|miliboo|pier import|foir|darty|auchan|carrefour|leclerc|jysk|hema|vidaxl|vida xl|songmics|homcom|costway|mady|ixina|kartell|tolix|hay|vitra|bertoia|eames|mobilier de france|brico|depot|dépôt|manomano|temu|aliexpress|shein|wish|vasagle|4 pieds|bon coin|leboncoin|kosmi|chaisier|but\b|intermarche|super u|casa|maxi bazar|stokomani|noz|tabouret\.fr|monde du tabouret|atmosphera|beliani|idmarket|cherchons|menzzo|pier import|kare|lafoirfouille|foir fouille|richard diffusion|oviala)\b",re.I)
BLOG=re.compile(r"\b(hauteur|comment|quel|quelle|quels|quelles|taille|dimension|dimensions|mesure|choisir|fabriquer|faire|diy|idée|idee|idees|idées|pourquoi|combien|norme|standard|calcul|plan|plans|tuto|tutoriel|definition|définition|repeindre|peindre|relooker|restaurer|nettoyer|reparer|réparer)\b",re.I)
ACCESS=re.compile(r"\b(housse|housses|assise|assises|coussin|coussins|galette|galettes|patin|patins|embout|embouts|repose pied|repose-pied|pied|pieds|roulette|roulettes|vis|mousse|recouvrir|piece|pièce|vérin|verin)\b",re.I)
LOT=re.compile(r"\b(lot|lots|ensemble|set|table et|table haute et)\b",re.I)
TEMP=re.compile(r"\b(solde|soldes|promo|promotion|destockage|déstockage|occasion|black friday|location|louer)\b",re.I)
fam=re.compile(r"tabouret|chaise|siege|siège")
attrs=[(c,[w for w in norm(c['kw']).split() if w not in ('tabouret','bar','chaise')]) for c in coll]
prod=[];blog=[];ecart=[]
for g,ks in groups.items():
    if g in used: continue
    h=ks[0];p=h['p'];cum=sum(k['v'] for k in ks)
    if cum<30 or not fam.search(p) or not re.search(r'\bbar\b',p): continue
    r=dict(kw=p,cum=cum,kd=h['kd'])
    if BRANDS.search(p): ecart.append({**r,'why':'Marque ou enseigne'}); continue
    if TEMP.search(p): ecart.append({**r,'why':'Soldes, occasion ou location'}); continue
    if BLOG.search(p): blog.append(r); continue
    if ACCESS.search(p): ecart.append({**r,'why':'Accessoire (retiré pour l’instant)'}); continue
    if LOT.search(p): ecart.append({**r,'why':'Lot (colonne retirée)'}); continue
    if not re.search(r"\bde bar\b|\bbar\b",p): ecart.append({**r,'why':'Ne contient pas « de bar »'}); continue
    toks=set(norm(p).split()); fk='chaise' if 'chaise' in p and 'tabouret' not in p else 'tabouret'
    best=None;bn=0;bv=-1
    for c,a in attrs:
        fc='chaise' if c['kw'].lower().startswith('chaise') else 'tabouret'
        if fc!=fk or not a: continue
        n=len(set(a)&toks)
        if n==len(a) and (n>bn or (n==bn and c['cum']>bv)): best,bn,bv=c['kw'],n,c['cum']
    r['coll']=best or ('Chaise de bar' if fk=='chaise' else 'Tabouret de bar (accueil)')
    prod.append(r)
for L in (prod,blog,ecart): L.sort(key=lambda r:-r['cum'])
json.dump(dict(coll=coll,home=home,prod=prod,blog=blog,ecart=ecart),open('excel_data2.json','w',encoding='utf-8'),ensure_ascii=False)
tot=lambda L:sum(x['cum'] for x in L)
print('coll',len(coll),tot(coll),'| carte',sum(c['cum'] for c in coll if c['statut']=='sur la carte'),'| proposées',sum(c['cum'] for c in coll if c['statut']=='proposée'))
print('home',len(home),tot(home),'| prod',len(prod),tot(prod),'| blog',len(blog),tot(blog),'| ecart',len(ecart),tot(ecart))
for c in coll: print(f"{c['statut'][:5]}|{c['colonne']}|{c['kw']}|{c['cum']}|{c['exact']}|{c['kd']}")
print('BLOG',[(b['kw'],b['cum']) for b in blog[:15]])
print('PROD',[(b['kw'],b['cum'],b['coll']) for b in prod[:20]])
