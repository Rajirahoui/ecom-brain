"""Cherche toutes les mentions « Black Friday » dans le thème publié de Tildane, et sauvegarde les fichiers touchés dans avant/."""
import sys, os, re, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from gql import gql
ICI = os.path.dirname(os.path.abspath(__file__))
t = gql('{ themes(first:30, roles:[MAIN]) { nodes { id name role } } }')['themes']['nodes'][0]
print('MAIN', t['id'], t['name'])
fichiers, cur = [], None
while True:
    d = gql('''query($id:ID!,$c:String){ theme(id:$id){ files(first:250, after:$c){ pageInfo{hasNextPage endCursor}
      nodes{ filename body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }''', {'id': t['id'], 'c': cur})['theme']['files']
    fichiers += d['nodes']
    if not d['pageInfo']['hasNextPage']: break
    cur = d['pageInfo']['endCursor']
print(len(fichiers), 'fichiers')
motif = re.compile(r'black|friday|bf\b', re.I)
for f in fichiers:
    c = (f.get('body') or {}).get('content')
    if not c: continue
    lignes = [l for l in c.split('\n') if re.search(r'black|friday', l, re.I)]
    if lignes:
        p = os.path.join(ICI, 'avant', f['filename'])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w').write(c)
        print('\n==', f['filename'], len(lignes), 'lignes')
        for l in lignes:
            for m in re.finditer(r'.{0,90}(black|friday).{0,90}', l, re.I):
                print('   ', m.group(0).strip()[:200])
json.dump(t, open(os.path.join(ICI, 'avant', '_theme.json'), 'w'))
