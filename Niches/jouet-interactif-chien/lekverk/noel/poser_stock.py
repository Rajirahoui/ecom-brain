"""Suite de poser_noel.py (Raji, 20/11), sur le thème COPIE : python poser_stock.py <theme_id>
- phrase de Noël affichée seulement du 28/11 au 09/12 (réglage noel_debut ; Liquid + JS, pages en cache) ;
- ligne « Stock limité » au-dessus du bouton (réglage stock_texte, vide = masquée), point corail du logo qui pulse.
Pas de chiffre ni de jauge : le stock n'est pas suivi dans Shopify (vérifié le 20/11)."""
import sys, json, hashlib
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
from gql import gql

THEME = 'gid://shopify/OnlineStoreTheme/' + sys.argv[1]
SECTION, GABARIT = 'sections/tdn-produit.liquid', 'templates/product.ardoise-lumineuse.json'
REGLAGES = {'noel_debut': '2026-11-28', 'noel_fin': '2026-12-09', 'stock_texte': 'Stock limité'}

Q = '''query($id:ID!,$f:[String!]){theme(id:$id){role files(filenames:$f,first:5){nodes{filename checksumMd5
       body{... on OnlineStoreThemeFileBodyText{content}}}}}}'''
t = gql(Q, {'id': THEME, 'f': [SECTION, GABARIT]})['theme']
assert t['role'] == 'UNPUBLISHED', 'refus : ce thème est ' + t['role']
src = {n['filename']: n['body']['content'] for n in t['files']['nodes']}
for k, v in src.items():
    (ICI / 'sauvegarde' / ('avant-stock__' + k.replace('/', '__'))).write_text(v, encoding='utf-8')

def remplace(s, a, b):
    assert s.count(a) == 1, ('introuvable ou multiple', a[:60])
    return s.replace(a, b)

s = src[SECTION]
assert 'tdn-stock' not in s, 'déjà posé'
s = remplace(s, '''        {%- if s.noel_texte != blank -%}{%- if s.noel_fin == blank or tdn_auj <= s.noel_fin -%}
          <p class="tdn-noel" data-tdn-noel data-fin="{{ s.noel_fin }}">''',
'''        {%- if s.noel_texte != blank -%}
          {%- assign tdn_noel_on = true -%}
          {%- if s.noel_debut != blank and tdn_auj < s.noel_debut -%}{%- assign tdn_noel_on = false -%}{%- endif -%}
          {%- if s.noel_fin != blank and tdn_auj > s.noel_fin -%}{%- assign tdn_noel_on = false -%}{%- endif -%}
          <p class="tdn-noel" data-tdn-noel data-debut="{{ s.noel_debut }}" data-fin="{{ s.noel_fin }}"{% unless tdn_noel_on %} hidden{% endunless %}>''')
s = remplace(s, '''          </p>
        {%- endif -%}{%- endif -%}
''', '''          </p>
        {%- endif -%}
        {%- if s.stock_texte != blank -%}
          <p class="tdn-stock"><span class="tdn-stock__point" aria-hidden="true"></span>{{ s.stock_texte }}</p>
        {%- endif -%}
''')
s = remplace(s, '  .tdn-noel svg{', '  .tdn-noel[hidden]{display:none}\n'
    '  .tdn-stock{display:flex;align-items:center;justify-content:center;gap:10px;margin:2px 0 0;color:var(--tdn-ink);font-size:15px;font-weight:800;letter-spacing:.01em}\n'
    '  .tdn-stock__point{position:relative;flex:0 0 auto;width:10px;height:10px;border-radius:50%;background:#F0725C}\n'
    '  .tdn-stock__point:after{content:"";position:absolute;inset:0;border-radius:50%;background:#F0725C;animation:tdn-pouls 1.6s ease-out infinite}\n'
    '  @keyframes tdn-pouls{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6);opacity:0}}\n'
    '  @media (prefers-reduced-motion:reduce){.tdn-stock__point:after{animation:none}}\n'
    '  .tdn-noel svg{')
s = remplace(s, '''    var b = document.querySelector('[data-tdn-noel]'); if (!b || !b.dataset.fin) return;
    if (Date.now() > new Date(b.dataset.fin + 'T23:59:59+01:00').getTime()) b.remove();''',
'''    var b = document.querySelector('[data-tdn-noel]'); if (!b) return;
    var t = Date.now(), d = b.dataset.debut, f = b.dataset.fin;
    b.hidden = !((!d || t >= new Date(d + 'T00:00:00+01:00').getTime()) && (!f || t <= new Date(f + 'T23:59:59+01:00').getTime()));''')
s = remplace(s, '    { "type": "text", "id": "noel_fin",',
    '    { "type": "text", "id": "noel_debut", "label": "Urgence Noël : premier jour affiché (AAAA-MM-JJ)" },\n'
    '    { "type": "text", "id": "stock_texte", "label": "Ligne stock au-dessus du bouton (vide = masquée)" },\n'
    '    { "type": "text", "id": "noel_fin",')
json.loads(s[s.index('{% schema %}') + 12:s.index('{% endschema %}')])

g = src[GABARIT]
i = g.index('{')
j = json.loads(g[i:])
j['sections']['main']['settings'].update(REGLAGES)
g2 = g[:i] + json.dumps(j, ensure_ascii=False, indent=2)

M = '''mutation($t:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){themeFilesUpsert(themeId:$t,files:$f){
       upsertedThemeFiles{filename} userErrors{filename code message}}}'''
r = gql(M, {'t': THEME, 'f': [{'filename': SECTION, 'body': {'type': 'TEXT', 'value': s}},
                              {'filename': GABARIT, 'body': {'type': 'TEXT', 'value': g2}}]})['themeFilesUpsert']
assert not r['userErrors'], r['userErrors']
t = gql(Q, {'id': THEME, 'f': [SECTION, GABARIT]})['theme']
for n in t['files']['nodes']:
    attendu = hashlib.md5((s if n['filename'] == SECTION else g2).encode('utf-8')).hexdigest()
    print(n['filename'], 'MD5 OK' if attendu == n['checksumMd5'] else 'MD5 DIFFÉRENT')
