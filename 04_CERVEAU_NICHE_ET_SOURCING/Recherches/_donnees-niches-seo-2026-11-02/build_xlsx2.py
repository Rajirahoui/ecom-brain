import json, re, sys, unicodedata
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]
d = json.load(open('excel_data2.json', encoding='utf-8'))
SERP = {}
for f in ('serp5.json', 'serp6.json'):
    try:
        SERP.update(json.load(open(f, encoding='utf-8')))
    except FileNotFoundError:
        pass
SPEC = re.compile(r'mondedutabouret|(^|\.)tabouret\.fr|chaisier|tabouret-de-bar|super-chaise|4-pieds')


def fold2(s):
    return ' '.join(w.rstrip('s').rstrip('e').rstrip('s') for w in fold(s).split() if w not in ('en', 'de'))


def serp_read(kw):
    k = fold2(kw)
    v = next((v for kk, v in SERP.items() if fold2(kk) == k), None)
    if not v:
        return 'non relevée'
    org = v['org'][:10]
    doms = [o['d'].replace('www.', '') for o in org]
    top3 = sum(1 for d_ in doms[:3] if SPEC.search(d_))
    n = sum(1 for d_ in doms if SPEC.search(d_))
    lect = 'dure' if top3 >= 2 else ('ouverte' if n == 0 else 'jouable')
    return lect + ' : ' + ', '.join(doms[:5])


def fold(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return ' '.join(w[:-1] if w.endswith('e') and len(w) > 3 else w for w in re.sub(r'[^a-z0-9 ]', ' ', s).split())


coll = d['coll']
prod = []
cf = {fold(c['kw']): c for c in coll}
for p in d['prod']:
    c = cf.get(fold(p['kw']))
    if c:  # same word as a collection (e.g. noir/noire): secondary keyword of that page
        c['sec'] = (c['sec'] + ', ' if c['sec'] else '') + p['kw']
        c['cum'] += p['cum']
        if not c['exact']:
            c['exact'], c['kd'] = p['cum'], p['kd']
        continue
    if p['coll'] == 'Tabouret de bar (accueil)' and re.search(r'metal|métal', p['kw']):
        p['coll'] = 'Tabouret de bar industriel'
    prod.append(p)

F = 'Arial'
H = Font(name=F, bold=True, color='FFFFFF', size=10)
N = Font(name=F, size=10)
B = Font(name=F, bold=True, size=10)
NOTE = Font(name=F, italic=True, size=9, color='555555')
HF = PatternFill('solid', fgColor='1F3A5F')
TF = PatternFill('solid', fgColor='E8EEF5')
thin = Side(style='thin', color='C9D3DF')
BR = Border(left=thin, right=thin, top=thin, bottom=thin)
SRC = ('Source : SEMrush, base France, Keyword Magic (API interne), relevé du 2026-11-02. '
       'Volume total = toutes les graphies du même mot (accents, pluriels, ordre). KD = difficulté SEMrush.')

wb = Workbook()


def sheet(ws, headers, widths, rows, numcols=(), title=None, wrapcols=()):
    ws.cell(1, 1, title).font = Font(name=F, bold=True, size=13)
    ws.cell(2, 1, SRC).font = NOTE
    r0 = 4
    for j, h in enumerate(headers, 1):
        c = ws.cell(r0, j, h)
        c.font, c.fill, c.border = H, HF, BR
        c.alignment = Alignment(wrap_text=True, vertical='center')
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            c = ws.cell(r0 + i, j, v)
            c.font, c.border = N, BR
            c.alignment = Alignment(vertical='top', wrap_text=(j in wrapcols))
            if j in numcols:
                c.number_format = '#,##0'
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(r0 + 1, 1)
    return r0, r0 + len(rows)


# 1. Lisez-moi
ws = wb.active
ws.title = 'Lisez-moi'
lines = [
    ('Recherche de mots-clés · TABOURET DE BAR', Font(name=F, bold=True, size=14)),
    (SRC, N),
    ('Méthode : formation La Meute, leçon 5.15 « Recherche de mots-clés » : un mot-clé = une page ; '
     'quatre tableaux (collection, produit, blog, en plus).', N),
    ('', N),
    ('Onglets', B),
    ('Collections : un mot-clé par collection du méga menu (moyenne traîne, 1 000 à 15 000 recherches). '
     'Ce mot-clé devient le H1 de la page.', N),
    ('Accueil (en plus) : le mot-clé principal et ses variantes à fort volume. Ils vont sur la page d’accueil, '
     'jamais sur une collection (sinon cannibalisation).', N),
    ('Fiches produits : longue traîne (20 à 1 000 recherches), à placer dans les titres et URL des fiches, '
     'rattachée à sa collection.', N),
    ('Blog : questions et recherches d’information, pour des articles qui renvoient vers les collections.', N),
    ('Écartés : mots retirés, avec la raison (marque, sans « de bar », accessoire, lot).', N),
    ('Résumé menu : nombre de collections et volume par colonne du méga menu (formules).', N),
    ('', N),
    ('Règles appliquées', B),
    ('1. Chaque collection contient « de bar », comme le mot-clé principal (règle de Raji, 2026-11-02).', N),
    ('2. Deux graphies du même mot (accent, pluriel, ordre, masculin/féminin) = une seule page : '
     'la seconde devient mot-clé secondaire de la même page.', N),
    ('3. Collections rangées par volume décroissant dans chaque colonne (la première place transmet le plus de force).', N),
    ('4. Accessoires et lots retirés pour l’instant (décision de Raji, 2026-11-02).', N),
    ('', N),
    ('Extraction', B),
    ('Extraction complète du 2026-11-02 : 5 graines lues jusqu’au bout, puis 319 graines en boule de neige ; 19 633 mots-clés, '
     'dont 15 020 contiennent « bar » et « tabouret » ou « chaise ».', N),
    ('Statut « sur la carte » = collection déjà sur la carte MindMeister de Raji. Statut « proposée » (lignes jaunes) = '
     'nouvelle collection de 500 recherches ou plus trouvée par l’extraction complète, à valider par Raji avant de toucher la carte.', N),
    ('Page Google : top 10 SEMrush (France). « dure » = deux spécialistes du tabouret dans le top 3 ; « ouverte » = aucun spécialiste '
     'dans le top 10 ; « jouable » = entre les deux. Spécialistes : Monde du Tabouret, Tabouret.fr, Chaisier, 4-pieds.', N),
    ('Carte du méga menu : https://mm.tt/map/4114448513?t=CGFgLcfB7e', N),
]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(i, 1, t)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical='top')
ws.column_dimensions['A'].width = 120

# 2. Collections
ws = wb.create_sheet('Collections')
coll.sort(key=lambda c: (c['colonne'] != 'Chaises de bar', ['Chaises de bar', 'Par matière', 'Par fonction', 'Par couleur', 'Par style', 'Par usage'].index(c['colonne']), -c['cum']))
rows = [[i, c['colonne'], c['kw'], c['cum'], c['exact'], c['kd'], c['statut'], serp_read(c['kw']), c['sec'], c['url']] for i, c in enumerate(coll, 1)]
cr0, cr1 = sheet(ws, ['N°', 'Colonne du menu', 'Mot-clé de collection (H1)', 'Volume total / mois',
                      'Volume du mot exact', 'KD', 'Statut', 'Page Google (SEMrush, top 5)', 'Mots-clés secondaires (même page)', 'URL prévue'],
                 [5, 16, 30, 13, 13, 6, 13, 52, 60, 36], rows, numcols=(4, 5),
                 title='Mots-clés de collection · méga menu tabouret de bar', wrapcols=(8, 9))
PROP = PatternFill('solid', fgColor='FFF4CC')
for i, c in enumerate(coll, 1):
    if c['statut'] == 'proposée':
        for j in range(1, 11):
            ws.cell(cr0 + i, j).fill = PROP
t = cr1 + 1
ws.cell(t, 3, 'Total').font = B
for col in ('D', 'E'):
    c = ws[f'{col}{t}']
    c.value = f'=SUM({col}{cr0 + 1}:{col}{cr1})'
    c.number_format, c.font = '#,##0', B
for j in range(1, 11):
    ws.cell(t, j).fill = TF

# 3. Accueil (en plus)
ws = wb.create_sheet('Accueil (en plus)')
rows = [[h['kw'], h['cum'], h['kd'], h['sec'],
         'Mot-clé principal : titre, H1 et nom de domaine' if i == 0 else 'Variante ou synonyme : dans les textes de l’accueil']
        for i, h in enumerate(d['home'])]
sheet(ws, ['Mot-clé', 'Volume total / mois', 'KD', 'Graphies regroupées', 'Usage'], [30, 14, 6, 60, 50], rows,
      numcols=(2,), title='Page d’accueil · mot-clé principal et variantes', wrapcols=(4,))

# 4. Fiches produits
ws = wb.create_sheet('Fiches produits')
rows = [[p['kw'], p['cum'], p['kd'], p['coll'], '≥ 1 000 : candidat collection à étudier' if p['cum'] >= 1000 else '']
        for p in prod]
sheet(ws, ['Mot-clé longue traîne', 'Volume total / mois', 'KD', 'Collection de rattachement', 'Remarque'],
      [46, 14, 6, 34, 36], rows, numcols=(2,), title='Mots-clés de fiche produit (longue traîne)')

# 5. Blog
ws = wb.create_sheet('Blog')
rows = [[b['kw'], b['cum'], b['kd'], 'Article guide, avec liens vers les collections'] for b in d['blog']]
sheet(ws, ['Mot-clé (question)', 'Volume total / mois', 'KD', 'Usage'], [48, 14, 6, 46], rows, numcols=(2,),
      title='Mots-clés de blog (information)')

# 6. Écartés
ws = wb.create_sheet('Écartés')
rows = [[e['kw'], e['cum'], e['kd'], e['why']] for e in d['ecart']]
sheet(ws, ['Mot-clé', 'Volume total / mois', 'KD', 'Raison'], [46, 14, 6, 38], rows, numcols=(2,),
      title='Mots-clés écartés')

# 7. Résumé menu (formulas over the Collections sheet)
ws = wb.create_sheet('Résumé menu')
cols = []
for c in coll:
    if c['colonne'] not in cols:
        cols.append(c['colonne'])
ws.cell(1, 1, 'Résumé du méga menu par colonne').font = Font(name=F, bold=True, size=13)
for j, h in enumerate(['Colonne du menu', 'Nb de collections', 'Volume total / mois', 'Dont proposées (nb)', 'Dont proposées (volume)'], 1):
    c = ws.cell(3, j, h)
    c.font, c.fill, c.border = H, HF, BR
for i, col in enumerate(cols, 4):
    ws.cell(i, 1, col).font = N
    ws.cell(i, 2, f'=COUNTIF(Collections!$B${cr0 + 1}:$B${cr1},A{i})').font = N
    c = ws.cell(i, 3, f'=SUMIFS(Collections!$D${cr0 + 1}:$D${cr1},Collections!$B${cr0 + 1}:$B${cr1},A{i})')
    c.font, c.number_format = N, '#,##0'
    ws.cell(i, 4, f'=COUNTIFS(Collections!$B${cr0 + 1}:$B${cr1},A{i},Collections!$G${cr0 + 1}:$G${cr1},"proposée")').font = N
    c = ws.cell(i, 5, f'=SUMIFS(Collections!$D${cr0 + 1}:$D${cr1},Collections!$B${cr0 + 1}:$B${cr1},A{i},Collections!$G${cr0 + 1}:$G${cr1},"proposée")')
    c.font, c.number_format = N, '#,##0'
    for j in range(1, 6):
        ws.cell(i, j).border = BR
last = 3 + len(cols)
t = last + 1
ws.cell(t, 1, 'Total').font = B
ws.cell(t, 2, f'=SUM(B4:B{last})').font = B
c = ws.cell(t, 3, f'=SUM(C4:C{last})')
c.font, c.number_format = B, '#,##0'
ws.cell(t, 4, f'=SUM(D4:D{last})').font = B
c = ws.cell(t, 5, f'=SUM(E4:E{last})')
c.font, c.number_format = B, '#,##0'
for j in range(1, 6):
    ws.cell(t, j).fill = TF
ws.column_dimensions['A'].width = 22
ws.column_dimensions['B'].width = 18
ws.column_dimensions['C'].width = 20
ws.column_dimensions['D'].width = 20
ws.column_dimensions['E'].width = 22
ws.cell(t + 2, 1, 'Accueil (hors colonnes) : tabouret de bar, 63 900 recherches / mois, KD 22.').font = NOTE

wb.save(OUT)
print('ok', len(coll), len(prod), len(d['blog']), len(d['ecart']), cols)
