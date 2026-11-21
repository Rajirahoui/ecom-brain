"""SHIP GATE 22/11 : télécharge le texte de la boutique (thème publié, pages, politiques, produits) dans avant/."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gql import gql
from theme_io import liste, lire
OUT = Path(__file__).parent / 'avant'
th = gql('{ themes(first:20){ nodes{ id name role } } }')['themes']['nodes']
main = [t for t in th if t['role'] == 'MAIN'][0]
print('MAIN', main)
tid = main['id'].split('/')[-1]
noms = [n for n, s in liste(tid) if n.split('.')[-1] in ('liquid', 'json', 'js', 'css')]
for i in range(0, len(noms), 40):
    for n, c in lire(tid, noms[i:i+40]).items():
        p = OUT / 'theme' / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(c or '', encoding='utf-8')
print('thème :', len(noms), 'fichiers')
pages = gql('{ pages(first:50){ nodes{ id title handle body isPublished } } }')['pages']['nodes']
for pg in pages:
    (OUT / 'pages').mkdir(parents=True, exist_ok=True)
    (OUT / 'pages' / f"{pg['handle']}.html").write_text(f"<!-- {pg['id']} | {pg['title']} | publiée={pg['isPublished']} -->\n" + (pg['body'] or ''), encoding='utf-8')
print('pages :', [p['handle'] for p in pages])
pol = gql('{ shop{ shopPolicies{ id type title body url } } }')['shop']['shopPolicies']
for p in pol:
    (OUT / 'politiques').mkdir(parents=True, exist_ok=True)
    (OUT / 'politiques' / f"{p['type']}.html").write_text(f"<!-- {p['id']} | {p['title']} | {p['url']} -->\n" + (p['body'] or ''), encoding='utf-8')
print('politiques :', [p['type'] for p in pol])
prods = gql('{ products(first:20){ nodes{ id title handle status tags descriptionHtml templateSuffix seo{ title description } metafields(first:30){ nodes{ namespace key type value } } } } }')['products']['nodes']
(OUT / 'produits.json').write_text(json.dumps(prods, ensure_ascii=False, indent=1), encoding='utf-8')
print('produits :', [(p['handle'], p['status'], p['templateSuffix']) for p in prods])
