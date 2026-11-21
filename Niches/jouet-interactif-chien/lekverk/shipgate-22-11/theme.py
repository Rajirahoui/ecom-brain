"""SHIP GATE 22/11 — réponses de Raji dans le thème, sur une COPIE non publiée du thème publié.
python theme.py dupliquer            copie du MAIN -> imprime l'id
python theme.py ecrire <theme_id>    remplacements ciblés sur la copie (refuse le MAIN), relecture"""
import hashlib, json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gql import gql
from theme_io import lire, gid

REGLES = {
 'templates/product.ardoise-lumineuse.json': [
  ('Âge conseillé : [À VÉRIFIER sur la notice du fournisseur], avec un adulte pour les plus jeunes',
   'Âge conseillé : 3 ans et plus, avec un adulte pour les plus jeunes'),
  ('<p>[À VÉRIFIER] Âge et marquage CE à reprendre de la notice du fournisseur. Pour les plus jeunes, nous conseillons de jouer avec un adulte.</p>',
   '<p>Dès 3 ans. Pour les plus jeunes, nous conseillons de jouer avec un adulte.</p>'),
  ('<p>Livraison suivie : vous recevez le numéro de suivi', '<p>Livraison suivie en 7 à 10 jours : vous recevez le numéro de suivi')],
 'templates/index.json': [
  ('Votre commande est expédiée sous 2 jours, puis livrée en 2 à 4 jours.',
   'Votre commande est expédiée sous 2 jours et arrive chez vous en 7 à 10 jours.')],
 'snippets/tdn-bandeau-confiance.liquid': [
  ('Retours gratuits 14 j</li>', 'Retours gratuits 30 j</li>'),
  ('retours gratuits 14 jours : politique de retour', 'retours gratuits 30 jours (Raji, 22/11) : politique de retour')],
 'sections/tdn-produit.liquid': [
  ('aria-label="4,8 sur 5, 180 avis : voir les avis"', 'aria-label="4,8 sur 5, 180 avis chez notre fabricant : voir les avis"'),
  ('<span><strong>4,8/5</strong> · 180 avis</span>', '<span><strong>4,8/5</strong> · 180 avis chez notre fabricant</span>')],
}

def main_id():
    return [t for t in gql('{ themes(first:20){ nodes{ id name role } } }')['themes']['nodes'] if t['role'] == 'MAIN'][0]

if sys.argv[1] == 'dupliquer':
    m = main_id(); print('MAIN :', m)
    r = gql('mutation($id:ID!,$n:String){ themeDuplicate(id:$id, name:$n){ newTheme{ id name role } userErrors{ field message } } }',
            {'id': m['id'], 'n': 'Tildane - ship gate (22/11)'})['themeDuplicate']
    assert not r['userErrors'], r['userErrors']; nt = r['newTheme']; print('COPIE :', nt)
    for _ in range(60):
        t = gql('query($id:ID!){ theme(id:$id){ processing role } }', {'id': nt['id']})['theme']
        if not t['processing']: break
        time.sleep(5)
    print('prête :', t)
elif sys.argv[1] == 'ecrire':
    t = sys.argv[2]
    th = gql('query($id:ID!){ theme(id:$id){ name role } }', {'id': gid(t)})['theme']
    assert th['role'] != 'MAIN', f"refus : {th['name']} est publié"
    print('thème :', th)
    avant = lire(t, list(REGLES)); VUS = {}
    fichiers = []
    for f, regles in REGLES.items():
        c = avant[f]
        for a, n in regles:
            # le thème met une espace insécable avant « : » : on essaie la variante telle quelle puis insécable
            for a2, n2 in ((a, n), (a.replace(' :', ' :'), n.replace(' :', ' :'))):
                if c.count(a2) == 1: break
            k = c.count(a2); assert k == 1, f'{f} : {k} occurrence(s) de {a[:60]!r}'
            c = c.replace(a2, n2); VUS.setdefault(f, []).append((a2, n2))
        fichiers.append({'filename': f, 'body': {'type': 'TEXT', 'value': c}})
        if f.endswith('.json'): json.loads(re.sub(r'^/\*.*?\*/', '', c, flags=re.S))  # JSON valide
    r = gql('mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }',
            {'id': gid(t), 'f': fichiers})['themeFilesUpsert']
    assert not r['userErrors'], r['userErrors']; print('écrits :', [x['filename'] for x in r['upsertedThemeFiles']])
    time.sleep(3)
    d = gql('query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:10){ nodes{ filename checksumMd5 body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }',
            {'id': gid(t), 'f': list(REGLES)})['theme']['files']['nodes']
    envoye = {x['filename']: x['body']['value'] for x in fichiers}
    for n in d:
        c = n['body']['content']; f = n['filename']
        md5 = hashlib.md5(envoye[f].encode('utf-8')).hexdigest() == n['checksumMd5']
        nouveaux = all(b in c for _, b in VUS[f]); anciens = any(a in c for a, _ in VUS[f])
        print(f, '| MD5 identique :', md5, '| nouveaux textes présents :', nouveaux, '| anciens absents :', not anciens)
