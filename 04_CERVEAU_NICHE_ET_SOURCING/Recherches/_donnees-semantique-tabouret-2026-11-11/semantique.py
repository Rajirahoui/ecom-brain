# Candidats sémantiques (LSI) et questions par collection du méga menu tabouret de bar.
# Sources : suggestions Google (suggest.json), mots SEMrush extraits le 2026-11-02 (raw*.json.gz),
#           pages des spécialistes (pages_concurrents.json, si présent).
# Sortie : candidats.json  {collection: {lsi:[[terme, score, sources]], questions:[...], noms:[...]}}
import json, gzip, glob, re, math, sys, unicodedata, collections, os, openpyxl
sys.stdout.reconfigure(encoding='utf-8')
XL = '../2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx'
def ua(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
def norm(t):
    t = ua(t)
    if len(t) > 4 and t[-1] in 'sx' and not t.endswith('ss'): t = t[:-1]
    return t
TOK = re.compile(r"[a-zàâäçéèêëîïôöùûüœ0-9]+(?:-[a-zàâäçéèêëîïôöùûüœ0-9]+)*", re.I)
def toks(s): return TOK.findall(s.lower().replace('’', "'"))
BASE = {norm(w) for w in 'tabouret tabourets chaise chaises de bar bars du des la le les en et pour avec a à un une d l au aux haut haute hautes hauts'.split()}
STOP = {norm(w) for w in '''de du des la le les en et pour avec a à un une d l au aux ou sur dans par sans qui que quoi est sont son sa ses mon ma mes ce cet cette ces plus moins tres très
 pas cher chers promo promotion solde soldes occasion leboncoin prix discount destockage déstockage black friday avis test comparatif meilleur meilleure meilleurs lot lots x2 x4 kit achat acheter
 vente magasin livraison neuf neuve gratuit gratuite pack ensemble set paire moins cher fr france belgique suisse cm m kg mm 2 3 4 5 6 8 10 2x 4x x de jeu'''.split()}
RETAIL = {norm(w) for w in '''ikea conforama but leroy merlin amazon cdiscount maison maisons monde gifi lidl action castorama alinea redoute darty auchan carrefour leclerc intermarche hema jysk sklum
 sweeek vente-unique unique manomano temu aliexpress kave home atmosphera centrakor gemo casa bricomarche brico depot fly habitat idmarket homcom vasagle songmics woltu wahson costway
 eglo drawer miliboo made design madeindesign pier import pavane tabouret.fr mondedutabouret 4-pieds chaisier dimehouse kosmi richard diffusion oviala aosom outsunny bobochic
 bellelli vintahome maisonsdumonde la-redoute lapeyre cuisinella schmidt but.fr westwing vidaxl beliani masurie eamy mady carlo drakkar clohe home24 trouver ou acheter'''.split()}
COLORS = {norm(w) for w in 'noir noire blanc blanche gris grise beige vert verte bleu rouge rose jaune orange marron taupe terracotta moutarde bordeaux kaki ocre or dore doré argent chrome chromé naturel anthracite creme crème ivoire camel cognac caramel violet'.split()}
QW = re.compile(r"^(quel|quelle|quels|quelles|comment|pourquoi|combien|est-ce|est ce|peut-on|faut-il|ou mettre|où mettre|quand|qu'est|c'est quoi|a quelle|à quelle|quelle est)\b", re.I)
wb = openpyxl.load_workbook(XL, read_only=True)
cols = [('Accueil', 'tabouret de bar')] + [(r[1], r[2].lower()) for r in wb['Collections'].iter_rows(min_row=5, values_only=True) if r[0] and r[2]]
def spec(h1):
    t = [norm(x) for x in toks(h1)]
    base = 'chaise' if 'chaise' in t else 'tabouret'
    mods = [x for x in t if x not in BASE]
    neg = []
    if h1.endswith('avec dossier') or h1.endswith('avec accoudoir'): neg = ['san']
    if h1.endswith('design'): neg = ['italien']
    return base, mods, neg
# --- corpus de phrases
phr = []  # (texte, poids, source)
for f in glob.glob('../_donnees-niches-seo-2026-11-02/raw*.json.gz'):
    d = json.load(gzip.open(f, 'rt', encoding='utf-8'))
    if not isinstance(d, dict): continue
    for v in d.values():
        for x in v:
            p = x['p']
            if re.search(r'tabouret|chaises? (de )?bar|chaises? haute', p): phr.append((p, 1 + math.log10(max(x.get('v') or 10, 10)), 'semrush'))
S = json.load(open('suggest.json', encoding='utf-8'))
for c, d in S.items():
    for q, l in d.items():
        for s in l: phr.append((s, 1.0, 'suggest'))
phr = list({(p, s): (p, w, s) for p, w, s in phr}.values())
print('phrases', len(phr))
P = []
for f in glob.glob('pages_*.json'):
    P += json.load(open(f, encoding='utf-8'))
FO = '../../../raw/avis-tabouret-de-bar-2026-11-11/forums.json'
if os.path.exists(FO):
    for x in json.load(open(FO, encoding='utf-8')):
        if re.search(r'forum|houzz|doctissimo', x['url']) or not x.get('messages'): continue
        P.append({'domaine': x['url'].split('/')[2], 'url': x['url'], 'titre': x.get('titre_page') or x.get('titre', ''), 'h1': '', 'hn': [], 'texte': chr(10).join(x['messages'])})
P = list({p['url']: p for p in P}.values())
AV = json.load(open('../../../raw/avis-tabouret-de-bar-2026-11-11/corpus.json', encoding='utf-8'))
AV = [re.sub(r'</?em>', '', a['texte']) for a in AV if not a['src'].startswith('reddit') or re.search(r'tabouret|chaise de bar', a['texte'], re.I)]
print('avis', len(AV))
print('pages concurrentes', len(P))
def ngrams(ts, nmax=3):
    out = set()
    for n in range(1, nmax + 1):
        for i in range(len(ts) - n + 1):
            g = ts[i:i + n]; gn = [norm(x) for x in g]
            if gn[0] in STOP or gn[-1] in STOP or gn[0] in BASE or gn[-1] in BASE: continue
            if any(x in RETAIL for x in gn): continue
            if n == 1 and (gn[0] in STOP or len(gn[0]) < 3 or gn[0].isdigit()): continue
            out.add(' '.join(g))
    return out
# fréquence de fond des pages (df)
pdf = collections.Counter(); ptoks = []
for p in P:
    ts = toks(p['texte']); grams = collections.Counter()
    for sent in re.split(r'[.\n;:!?]', p['texte'].lower()):
        st = toks(sent)
        for g in ngrams(st): grams[g] += 1
    ptoks.append(grams); pdf.update(set(grams))
res = {}
for colname, h1 in cols:
    base, mods, neg = spec(h1)
    def match(text):
        t = {norm(x) for x in toks(text)}
        if mods and not all(m in t for m in mods): return False
        if not mods and base not in t: return False
        if base == 'chaise' and 'chaise' not in t: return False
        if any(n in t for n in neg): return False
        return True
    cand = collections.defaultdict(lambda: [0.0, set()])
    qs = []
    for p, w, src in phr:
        if not match(p): continue
        if QW.search(p): qs.append(p)
        ts = [x for x in toks(p) if norm(x) not in set(mods)]
        for g in ngrams(ts):
            gn = {norm(x) for x in g.split()}
            if gn & set(mods): continue
            cand[g][0] += w; cand[g][1].add(src)
    # pages concurrentes qui portent le sujet de la collection
    pm = [i for i, p in enumerate(P) if match(p['url'].replace('-', ' ') + ' ' + p['titre'] + ' ' + p['h1'])]
    for i in pm:
        for g, n in ptoks[i].items():
            gn = {norm(x) for x in g.split()}
            if gn & set(mods): continue
            idf = math.log((len(P) + 1) / (pdf[g] + 1)) + 0.3
            cand[g][0] += min(n, 6) * idf * 0.6; cand[g][1].add('pages')
    # avis clients qui parlent du sujet (même filtre que les mots-clés, sur la phrase)
    for txt in AV:
        for sent in re.split(r'[.;!?]|' + chr(10), txt):
            if len(sent) < 15 or not match(sent): continue
            ts = [x for x in toks(sent) if norm(x) not in set(mods)]
            for g in ngrams(ts):
                gn = {norm(x) for x in g.split()}
                if gn & set(mods): continue
                cand[g][0] += 0.8; cand[g][1].add('avis')
    rows = sorted(([g, round(s, 1), sorted(src)] for g, (s, src) in cand.items()), key=lambda r: (-len(r[2]), -r[1]))
    MODS_ALL = {m for _, h in cols for m in spec(h)[1]}
    for r in rows: r.append('croisement' if {norm(x) for x in r[0].split()} <= (MODS_ALL | COLORS) else '')
    res[h1] = {'colonne': colname, 'mods': mods, 'pages': [P[i]['url'] for i in pm][:12], 'lsi': rows[:80], 'questions': sorted(set(qs))}
    print(f'{h1:38} pages {len(pm):3}  cand {len(rows):5}  q {len(set(qs)):3} | ' + ', '.join(r[0] for r in rows[:14]))
json.dump(res, open('candidats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
