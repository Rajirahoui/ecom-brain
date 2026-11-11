# Ajoute l'onglet « Sémantique » au tableur des mots-clés (sauvegarde du tableur avant écriture).
import json, gzip, glob, sys, shutil, unicodedata, openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
sys.stdout.reconfigure(encoding='utf-8')
XL = '../2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx'
import os
if not os.path.exists('sauvegarde-tableur-avant-onglet-semantique.xlsx'): shutil.copy(XL, 'sauvegarde-tableur-avant-onglet-semantique.xlsx')
exec(open('selection.py', encoding='utf-8').read())
exec(open('selection_paa.py', encoding='utf-8').read())
S = appliquer(S)
import collections
assert not [q for q, n in collections.Counter(q for v in S.values() for q, _, _ in v['q']).items() if n > 1], 'question en double'
sug = set(x for v in json.load(open('suggest.json', encoding='utf-8')).values() for l in v.values() for x in l)
sem = set()
for f in glob.glob('../_donnees-niches-seo-2026-11-02/raw*.json.gz'):
    d = json.load(gzip.open(f, 'rt', encoding='utf-8'))
    if isinstance(d, dict):
        for v in d.values(): sem |= {x['p'] for x in v}
def ua(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn').replace('’', "'")
txt = []
for f in glob.glob('pages_*.json'): txt += [p['texte'] for p in json.load(open(f, encoding='utf-8'))]
txt += [a['texte'] for a in json.load(open('../../../raw/avis-tabouret-de-bar-2026-11-11/corpus.json', encoding='utf-8'))]
big = ua(' \n '.join(txt + list(sug) + list(sem)))
cand = json.load(open('candidats.json', encoding='utf-8'))
wb = openpyxl.load_workbook(XL)
if 'Sémantique' in wb.sheetnames: del wb['Sémantique']
ws = wb.create_sheet('Sémantique', index=2)
ws.append(['Sémantique par page · mots proches (LSI), questions H2/H3, noms propres, mots des clients'])
ws.append(['Relevé du 2026-11-11. Méthode La Meute 9.7 et leçon 14 : mots proches mais pas synonymes, glissés naturellement ; 3 ou 4 questions par page, chacune utilisée une seule fois sur le site ; noms propres réels. '
           'Source des questions : P = « Autres questions » de Google FR (relevé du 2026-11-11, 75 recherches sur 127), G = suggestion Google FR, S = requête réelle SEMrush (base du 2026-11-02), C = question d’un client (avis, forum), I = proposée, pas encore confirmée par Google. '
           'Mots en italique dans la colonne E : proposés, absents des 5 218 suggestions, 19 633 mots SEMrush, 503 pages concurrentes et 5 700 avis lus.'])
ws.append([])
hdr = ['N°', 'Colonne du menu', 'Page (H1)', 'Mots sémantiques à placer', 'dont proposés (pas vus dans les données)', 'Questions H2/H3 (source)', 'Noms propres', 'Mots des clients (à reprendre tels quels)', 'Pages concurrentes lues']
ws.append(hdr)
for c in ws[4]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3A5F'); c.alignment = Alignment(wrap_text=True, vertical='top')
ws['A1'].font = Font(bold=True, size=13)
ws['A2'].alignment = Alignment(wrap_text=True); ws.merge_cells('A2:I2'); ws.row_dimensions[2].height = 75
order = list(cand)
for i, h in enumerate(order):
    v = S[h]
    prop = [t for t in v['lsi'] if ua(t) not in big]
    qs = []
    for q, src, ref in v['q']:
        if src == 'G': src = 'G' if ref in sug else 'S'
        qs.append(f'{q} ({src})')
    row = [i if i else 'Accueil', cand[h]['colonne'], h[0].upper() + h[1:], ' · '.join(v['lsi']), ' · '.join(prop),
           '\n'.join(qs), ' · '.join(v['noms']), ' · '.join(f'« {c} »' for c in v['client']), len(cand[h]['pages'])]
    ws.append(row)
    for c in ws[ws.max_row]: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.cell(ws.max_row, 5).font = Font(italic=True, color='7F7F7F')
for col, w in zip('ABCDEFGHI', [8, 16, 30, 70, 32, 62, 34, 46, 12]): ws.column_dimensions[col].width = w
ws.freeze_panes = 'D5'
wb.save(XL)
print('onglet écrit :', len(order), 'pages ;', sum(len(S[h]['q']) for h in S), 'questions')
