"""Pousse des fichiers d'un dossier de thème construit vers le thème Tildane (themeFilesUpsert).
Usage : python3 pousser_fichiers.py <theme_id> <dossier_build> <fichier> [fichier ...]"""
import sys
from pathlib import Path
from gql import gql
tid, build, noms = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
fichiers = [{'filename': n, 'body': {'type': 'TEXT', 'value': (build / n).read_text(encoding='utf-8')}} for n in noms]
r = gql('''mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename code message } } }''',
        {'id': f'gid://shopify/OnlineStoreTheme/{tid}', 'f': fichiers})['themeFilesUpsert']
print('ok :', [x['filename'] for x in r['upsertedThemeFiles'] or []])
if r['userErrors']: print('ERREURS :', r['userErrors'])
