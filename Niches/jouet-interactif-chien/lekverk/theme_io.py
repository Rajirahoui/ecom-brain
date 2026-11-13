"""Lecture / écriture de fichiers d'un thème Tildane par l'Admin API (clone lekverk, 13/11).
python theme_io.py lire <theme_id> <dossier_sortie> <fichier> [...]     télécharge des fichiers texte
python theme_io.py liste <theme_id> [motif]                              liste les fichiers
python theme_io.py pousser <theme_id> <dossier_source> <fichier> [...]  envoie des fichiers (texte ou image en BASE64)
Refuse d'écrire sur le thème publié (MAIN) : règle n° 1, ne rien casser du site chien."""
import base64, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gql import gql

BINAIRES = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.ico', '.woff', '.woff2', '.ttf'}

def gid(t): return t if t.startswith('gid://') else f'gid://shopify/OnlineStoreTheme/{t}'

def verifier_non_publie(t):
    th = gql('query($id:ID!){ theme(id:$id){ name role } shop{ myshopifyDomain } }', {'id': gid(t)})
    assert th['shop']['myshopifyDomain'] == '6373wj-0j.myshopify.com', th['shop']
    # 13/11 soir : Raji a fait publier « base lekverk ». On n'écrit que sur lui ou sur un thème non publié,
    # jamais sur « base B&B » (201567764824) ni sur un autre thème publié.
    assert not str(t).endswith('201567764824'), 'refus : thème « base B&B » du site chien'
    assert th['theme']['role'] != 'MAIN' or 'base lekverk' in th['theme']['name'], f"refus : {th['theme']['name']} est le thème publié"
    return th['theme']

def liste(t, motif=''):
    noms, apres = [], None
    while True:
        d = gql('query($id:ID!,$a:String){ theme(id:$id){ files(first:250, after:$a){ nodes{ filename size } pageInfo{ hasNextPage endCursor } } } }', {'id': gid(t), 'a': apres})['theme']['files']
        noms += [(n['filename'], n['size']) for n in d['nodes']]
        if not d['pageInfo']['hasNextPage']: return [n for n in noms if motif in n[0]]
        apres = d['pageInfo']['endCursor']

def lire(t, noms):
    d = gql('query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:50){ nodes{ filename body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }', {'id': gid(t), 'f': noms})
    return {n['filename']: n['body'].get('content') for n in d['theme']['files']['nodes']}

def pousser(t, source, noms):
    verifier_non_publie(t)
    for i in range(0, len(noms), 10):  # lots de 10 : les images en BASE64 sont lourdes
        fichiers = []
        for n in noms[i:i + 10]:
            p = Path(source) / n
            if p.suffix.lower() in BINAIRES:
                fichiers.append({'filename': n, 'body': {'type': 'BASE64', 'value': base64.b64encode(p.read_bytes()).decode()}})
            else:
                fichiers.append({'filename': n, 'body': {'type': 'TEXT', 'value': p.read_text(encoding='utf-8')}})
        r = gql('mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename code message } } }',
                {'id': gid(t), 'f': fichiers})['themeFilesUpsert']
        print('ok :', [x['filename'] for x in r['upsertedThemeFiles'] or []])
        if r['userErrors']: print('ERREURS :', r['userErrors'])

if __name__ == '__main__':
    action, t = sys.argv[1], sys.argv[2]
    if action == 'liste':
        for n, s in liste(t, sys.argv[3] if len(sys.argv) > 3 else ''): print(s, n)
    elif action == 'lire':
        sortie = Path(sys.argv[3])
        for n, c in lire(t, sys.argv[4:]).items():
            (sortie / n).parent.mkdir(parents=True, exist_ok=True); (sortie / n).write_text(c or '', encoding='utf-8'); print('lu', n, len(c or ''))
    elif action == 'pousser':
        pousser(t, sys.argv[3], sys.argv[4:])
