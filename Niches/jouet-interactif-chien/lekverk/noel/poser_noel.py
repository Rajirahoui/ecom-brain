"""Phrase d'urgence de Noël au-dessus du bouton de la fiche ardoise (demande de Raji, 20/11).
Écrit sur un thème COPIE (jamais le publié) : python poser_noel.py <theme_id>
- sections/tdn-produit.liquid : bloc .tdn-noel avant le bouton + 2 réglages (texte, date de fin) ;
  le bloc disparaît seul après la date de fin (Liquid côté serveur + JS côté navigateur, pages en cache).
- templates/product.ardoise-lumineuse.json : valeurs des 2 réglages.
Sauvegarde des fichiers d'origine dans ./sauvegarde/. MD5 vérifié contre checksumMd5."""
import sys, json, hashlib
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
from gql import gql

THEME = 'gid://shopify/OnlineStoreTheme/' + sys.argv[1]
SECTION, GABARIT = 'sections/tdn-produit.liquid', 'templates/product.ardoise-lumineuse.json'
TEXTE = "Pour l'avoir sous le sapin, commandez avant le <strong>jeudi 10 décembre</strong>."
FIN = '2026-12-09'

Q = '''query($id:ID!,$f:[String!]){theme(id:$id){role files(filenames:$f,first:5){nodes{filename checksumMd5
       body{... on OnlineStoreThemeFileBodyText{content}}}}}}'''
t = gql(Q, {'id': THEME, 'f': [SECTION, GABARIT]})['theme']
assert t['role'] == 'UNPUBLISHED', 'refus : ce thème est ' + t['role']
src = {n['filename']: n['body']['content'] for n in t['files']['nodes']}
assert set(src) == {SECTION, GABARIT}, src.keys()
(ICI / 'sauvegarde').mkdir(exist_ok=True)
for k, v in src.items():
    (ICI / 'sauvegarde' / k.replace('/', '__')).write_text(v, encoding='utf-8')

# --- section ---
s = src[SECTION]
assert 'tdn-noel' not in s, 'déjà posé'
BOUTON = '        <button type="submit" class="tdn-acheter"'
assert s.count(BOUTON) == 1
BLOC = '''        {%- assign tdn_auj = 'now' | date: '%Y-%m-%d' -%}
        {%- if s.noel_texte != blank -%}{%- if s.noel_fin == blank or tdn_auj <= s.noel_fin -%}
          <p class="tdn-noel" data-tdn-noel data-fin="{{ s.noel_fin }}">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v8a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-8"/><path d="M12 8v13"/><path d="M12 8S10.5 3 8 3a2.5 2.5 0 0 0 0 5"/><path d="M12 8s1.5-5 4-5a2.5 2.5 0 0 1 0 5"/></svg>
            <span>{{ s.noel_texte }}</span>
          </p>
        {%- endif -%}{%- endif -%}
'''
s = s.replace(BOUTON, BLOC + BOUTON)

STYLE = '<style>\n  .tdn-note{'
assert s.count(STYLE) == 1
CSS = ('<style>\n'
       '  .tdn-noel{display:flex;align-items:center;gap:11px;margin:0;padding:13px 16px;border-left:4px solid var(--tdn-ink);'
       'border-radius:0 10px 10px 0;background:var(--tdn-jaune-clair);color:var(--tdn-ink);font-size:14.5px;line-height:1.4;font-weight:550}\n'
       '  .tdn-noel svg{flex:0 0 auto;width:22px;height:22px}\n'
       '  .tdn-noel strong{font-weight:800;white-space:nowrap}\n'
       '  .tdn-note{')
s = s.replace(STYLE, CSS)

JS = '''<script>
  (function () {
    var b = document.querySelector('[data-tdn-noel]'); if (!b || !b.dataset.fin) return;
    if (Date.now() > new Date(b.dataset.fin + 'T23:59:59+01:00').getTime()) b.remove();
  })();
</script>
{% schema %}'''
assert s.count('{% schema %}') == 1
s = s.replace('{% schema %}', JS)

REG = '    { "type": "text", "id": "bouton", "label": "Bouton", "default": "Ajouter au panier" },\n'
assert s.count(REG) == 1
s = s.replace(REG,
    '    { "type": "inline_richtext", "id": "noel_texte", "label": "Urgence Noël : phrase au-dessus du bouton (vide = masquée)" },\n'
    '    { "type": "text", "id": "noel_fin", "label": "Urgence Noël : dernier jour affiché (AAAA-MM-JJ)", "info": "La phrase disparaît seule le lendemain." },\n'
    + REG)
schema = s[s.index('{% schema %}') + 12:s.index('{% endschema %}')]
json.loads(schema)  # schema toujours valide

# --- gabarit ---
g = src[GABARIT]
i = g.index('{')
j = json.loads(g[i:])
j['sections']['main']['settings'].update({'noel_texte': TEXTE, 'noel_fin': FIN})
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
