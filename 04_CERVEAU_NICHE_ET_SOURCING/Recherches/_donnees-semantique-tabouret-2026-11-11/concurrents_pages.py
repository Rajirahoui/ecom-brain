# Pages des spécialistes du tabouret : collections + guides/blog qui parlent de tabourets / chaises de bar.
# Sortie : pages_concurrents.json = [{domaine, url, type, titre, h1, hn, texte}]
import truststore; truststore.inject_into_ssl()  # le VPN/antivirus réécrit les certificats : on prend le magasin Windows
import re, json, gzip, time, random, sys, threading, requests, concurrent.futures as cf
from bs4 import BeautifulSoup
sys.stdout.reconfigure(encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36', 'Accept-Language': 'fr-FR,fr;q=0.9'}
SITES = {'www.tabouret.fr': 'https://www.tabouret.fr/sitemap.xml', 'www.chaisier.fr': 'https://www.chaisier.fr/sitemap.xml',
         'dimehouse.fr': 'https://dimehouse.fr/sitemap.xml', 'www.heth.fr': 'https://www.heth.fr/sitemap.xml', 'www.maisonpavane.com': 'https://www.maisonpavane.com/sitemap.xml'}
KEEP = re.compile(r'tabouret|chaises?-(de-)?bar|chaises?-haute|ilot|snack|comptoir|bar-', re.I)
GUIDE = re.compile(r'/blogs?/|/guide|/conseil|/magazine|/journal|/pages/|/inspiration|guide-de-choix|hauteur', re.I)
PROD = re.compile(r'/products/|\.html$|/produit|/p/', re.I)
def get(u, binary=False):
    for t in range(3):
        try:
            r = requests.get(u, headers=UA, timeout=25)
            if r.status_code == 429: time.sleep(8 * (t + 1)); continue
            return (r.content if binary else r.text) if r.ok else None
        except Exception: time.sleep(5)
    return None
def locs(u, depth=0):
    raw = get(u, binary=True)
    if raw is None: return []
    if u.split('?')[0].endswith('.gz') or raw[:2] == b'\x1f\x8b':
        try: raw = gzip.decompress(raw)
        except Exception: pass
    x = raw.decode('utf-8', 'replace'); L = [l.replace('&amp;', '&') for l in re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', x)]
    if '<sitemapindex' in x and depth < 2:
        out = []
        for s in L:
            if re.search(r'products', s): continue  # pas les fiches produit
            out += locs(s, depth + 1); time.sleep(1)
        return out
    return L
def texte(u, dom):
    h = get(u)
    if not h: return None
    s = BeautifulSoup(h, 'html.parser')
    for t in s(['script', 'style', 'noscript', 'svg', 'header', 'footer', 'nav', 'form', 'iframe']): t.decompose()
    for t in s.select('[class*="menu"], [class*="header"], [class*="footer"], [id*="menu"], [class*="newsletter"], [class*="cookie"], [class*="drawer"]'): t.decompose()
    title = s.title.get_text(strip=True) if s.title else ''
    h1 = ' | '.join(x.get_text(' ', strip=True) for x in s.find_all('h1'))
    hn = [f'{x.name}: ' + x.get_text(' ', strip=True) for x in s.find_all(['h2', 'h3'])][:60]
    paras = [p.get_text(' ', strip=True) for p in s.find_all(['p', 'li', 'td', 'dd', 'summary'])]
    paras = [p for p in paras if len(p) > 40]
    seen, keep = set(), []
    for p in paras:
        if p[:60] in seen: continue
        seen.add(p[:60]); keep.append(p)
    return {'domaine': dom, 'url': u, 'titre': title, 'h1': h1, 'hn': hn, 'texte': '\n'.join(keep)[:40000]}
def site(dom, sm):
    L = locs(sm)
    cand = [u for u in L if KEEP.search(u) and not PROD.search(u)] + [u for u in L if GUIDE.search(u) and not PROD.search(u) and not KEEP.search(u)]
    cand = list(dict.fromkeys(cand))[:130]
    print(dom, 'sitemap', len(L), 'retenues', len(cand), flush=True)
    out = []
    for u in cand:
        r = texte(u, dom)
        if r and (KEEP.search(u) or re.search(r'tabouret|chaise de bar|îlot', r['texte'], re.I)):
            r['type'] = 'guide' if GUIDE.search(u) else 'collection'; out.append(r)
        time.sleep(1.2 + random.random() * 1.5)
        if len(out) % 10 == 0 and out:
            json.dump(out, open(f'pages_{dom}.json', 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(out, open(f'pages_{dom}.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(dom, 'pages lues', len(out), flush=True)
    return out
res = []
with cf.ThreadPoolExecutor(len(SITES)) as ex:
    for r in ex.map(lambda kv: site(*kv), SITES.items()): res += r
json.dump(res, open('pages_concurrents.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('FINI', len(res), 'pages', sum(len(r['texte']) for r in res), 'caractères')
