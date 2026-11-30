"""Build the workbook « Création de sites — Belgique francophone (SEMrush BE) ».
usage: python3 build_xlsx.py fr_final.json serp-google-be-forme.json OUT.xlsx
fr_final.json comes from fr_final.py (keep / mixte / voisin lists)."""
import json, re, sys, unicodedata
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

SRC_JSON, SERP_JSON, OUT = sys.argv[1:4]
D = json.load(open(SRC_JSON, encoding='utf-8'))
SERP = json.load(open(SERP_JSON, encoding='utf-8'))


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def fold(s):
    """Same words, other spelling: accents, de/du/d', plural s, hyphens."""
    s = re.sub(r"[-']", ' ', norm(s)).replace('nn', 'n')
    s = re.sub(r'\bsites? web\b', 'site internet', s)  # same page: « site web » = « site internet »
    s = re.sub(r'\be ?commerce\b', 'ecommerce', s)
    drop = ('de', 'du', 'd', 'des', 'la', 'le', 'l', 'en', 'specialiste', 'specialisee', 'specialise')
    return ' '.join(w.rstrip('s') for w in s.split() if w not in drop)


# villages near Verviers that SEMrush gives 90-170 searches each: too high for their size
VERVIERS_CLUSTER = {'clermont', 'fleron', 'heusy', 'aubel', 'barchon', 'battice', 'herve', 'lontzen', 'thimister',
                    'welkenraedt', 'henri-chapelle', 'la calamine', 'kelmis', 'neu-moresnet', 'rocourt', 'dison', 'eupen'}

# group spellings: one row per folded form, best form first
groups = defaultdict(list)
for o in D['keep']:
    groups[fold(o['p'])].append(o)
rows = []
for g in groups.values():
    g.sort(key=lambda x: -(x['v'] or 0))
    best = g[0]
    tr = best.get('tr') or []
    ratio = round(min(tr) / max(tr), 2) if tr and max(tr) else None
    rows.append(dict(best, variants=', '.join(f"{x['p']} ({x['v']})" for x in g[1:] if x['v']),
                     ratio=ratio, suspect=best.get('ville', '') in VERVIERS_CLUSTER))
rows.sort(key=lambda x: -x['v'])


def pick(pattern, core, minv=50, exclude=None):
    out = []
    for r in rows:
        n = norm(r['p'])
        if re.search(core, n) and re.search(pattern, n) and r['v'] >= minv and not (exclude and re.search(exclude, n)):
            out.append(r)
    return out


CITY = r"\b(bruxelles|namur|liege|wallonie|charleroi|brabant wallon|mons|luxembourg|waterloo|nivelles|verviers|wavre|herstal|tournai|huy|arlon|dinant|mouscron|la louviere|gembloux|ottignies|louvain-la-neuve|eupen|seraing|hainaut|ardennes|ath|soignies|braine|ciney|marche|spa|malmedy|bastogne)\b"
OPTIONS = [
    ('Option A — accueil « agence web »', r'^agences? web\b', [
        ('Accueil (mot principal + synonymes)', r'^agences? web( belgique| digitale?)?$'),
        ('Villes / provinces', CITY),
        ('Services', r'\b(design|wordpress|e[- ]?commerce|eshop|e-shop|creation|shopify|odoo|woocommerce|seo)\b'),
        ('Secteurs', r'\b(tourisme|associations?|asbl|immobilier|horeca|restaurant)\b'),
    ], r'\b(marketing|mkg|referencement|communication|analytics|hubspot)\b'),
    ('Option B — accueil « création site internet »', r'^creation (de )?(sites? (internet|web|vitrine|e[- ]?commerce|ecommerce)|boutique en ligne)', [
        ('Accueil (mot principal + synonymes)', r'^creation (de )?sites? (internet|web)$'),
        ('Villes / provinces', CITY),
        ('Types de site', r'\b(vitrine|e[- ]?commerce|ecommerce|boutique en ligne|wordpress|professionn?el|one page|landing)\b'),
        ('Prix', r'^(prix|cout|tarif|devis)\b'),
    ], r'\b(facile|gratuit|drupal|dropshipping)\b'),
]
# prices do not start with « création », so the price column of option B has its own core
PRICE_CORE = r'^(prix|cout|tarif|devis) (creation )?(de )?sites? (internet|web)'

F = 'Arial'
H = Font(name=F, bold=True, color='FFFFFF', size=10)
N = Font(name=F, size=10)
B = Font(name=F, bold=True, size=10)
NOTE = Font(name=F, italic=True, size=9, color='555555')
RED = Font(name=F, size=10, color='B00020')
HF = PatternFill('solid', fgColor='1F3A5F')
SEC = PatternFill('solid', fgColor='E8EEF5')
thin = Side(style='thin', color='C9D3DF')
BR = Border(left=thin, right=thin, top=thin, bottom=thin)
SRC = ('Source : SEMrush, base Belgique (be), Keyword Magic, API interne, relevé du 2026-11-30. '
       'Clients francophones seulement : sans mots néerlandais ni villes flamandes, sans « faire soi-même » (gratuit, Wix, tuto…), sans emploi/formation. '
       'Volume = recherches/mois du mot exact (jamais additionné). KD = difficulté SEMrush (vide = SEMrush ne l\'a pas calculée).')


def header(ws, title, headers, widths, note=SRC):
    ws.cell(1, 1, title).font = Font(name=F, bold=True, size=13)
    ws.cell(2, 1, note).font = NOTE
    for j, (h, w) in enumerate(zip(headers, widths), 1):
        c = ws.cell(4, j, h)
        c.font, c.fill, c.border = H, HF, BR
        c.alignment = Alignment(wrap_text=True, vertical='center')
        ws.column_dimensions[chr(64 + j)].width = w
    ws.freeze_panes = 'A5'
    return 5


def put(ws, r, vals, font=N, fill=None):
    for j, v in enumerate(vals, 1):
        c = ws.cell(r, j, v)
        c.font, c.border = font, BR
        if fill:
            c.fill = fill
        if isinstance(v, str) and len(v) > 40:
            c.alignment = Alignment(wrap_text=True, vertical='top')


wb = Workbook()

# 1. Méga menu
ws = wb.active
ws.title = 'Méga menu'
r = header(ws, 'Méga menu — option A « agence web » choisie par Raji le 2026-11-30 (option B gardée pour mémoire)',
           ['Colonne', 'Mot-clé (forme exacte la plus cherchée)', 'Volume', 'KD', 'Autres graphies (même page)', 'Remarque'],
           [30, 44, 10, 7, 60, 40])
used_A = set()
for title, core, cols, excl in OPTIONS:
    put(ws, r, [title, '', '', '', '', ''], B, SEC); r += 1
    for col, pat in cols:
        c = PRICE_CORE if col == 'Prix' else core
        items = pick(pat, c, exclude=excl)
        if col.startswith('Villes'):
            items = [i for i in items if not re.search(r'\b(design|wordpress|e[- ]?commerce|vitrine|prix|cout|devis|tarif|professionn?el)\b', norm(i['p']))]
        if col.startswith('Accueil'):
            items = items[:6]
        for i in items[:16]:
            rem = 'Volume à vérifier : village près de Verviers' if i['suspect'] else ''
            put(ws, r, [col, i['p'], i['v'], i['kd'], i['variants'], rem], RED if i['suspect'] else N); r += 1
    r += 1
ws.cell(r, 1, 'Règles appliquées : chaque case du menu contient le mot principal ; volume du mot exact, jamais la somme des graphies ; '
              'colonnes triées par volume. « agence web marketing / référencement / communication » sont rangés dans l\'onglet Voisins.').font = NOTE

# 2. Tous les mots clients
ws = wb.create_sheet('Mots clients FR')
r = header(ws, f'Tous les mots clients francophones — {len(rows)} mots (graphies regroupées), {sum(x["v"] for x in rows):,} recherches/mois'.replace(',', ' '),
           ['Mot-clé', 'Volume', 'KD', 'CPC $', 'Famille', 'Ville', 'Creux/pic 12 mois', 'Autres graphies', 'À vérifier'],
           [46, 9, 6, 7, 32, 16, 10, 60, 14])
for i in rows:
    put(ws, r, [i['p'], i['v'], i['kd'], i['cpc'], i['fam2'], i['ville'], i['ratio'], i['variants'], 'village Verviers' if i['suspect'] else ''],
        RED if i['suspect'] else N)
    r += 1
ws.auto_filter.ref = f'A4:I{r - 1}'

# 3. SERP
ws = wb.create_sheet('Google BE en direct')
r = header(ws, 'Page Google Belgique en direct (navigation privée, 2026-11-30, Google situe à Liège)',
           ['Mot-clé', 'Blocs avant le 1er site', '1er site (px, écran 1280×860)', 'Hauteur', 'Nb sites p.1', '10 premiers sites'],
           [32, 34, 14, 10, 9, 110],
           note='Haute < 500 px, moyenne 500-860, basse > 860. Les annonces changent d\'une recherche à l\'autre.')
LAB = {'ANNONCES': 'Annonces', 'LOCAL': 'Carte Google (Entreprises)', 'APERÇU IA': 'Aperçu IA', 'PRODUITS (grille gratuite)': 'Grille',
       'QUESTIONS': 'Questions', 'SHOPPING SPONSO': 'Shopping'}
for q, m in SERP.items():
    y = m['first_site_y']
    avant = []
    for b in m['blocks']:
        if y and b['y'] < y and b['b'] in LAB and (not avant or avant[-1] != LAB[b['b']]):
            avant.append(LAB[b['b']])
    haut = 'haute' if y and y < 500 else ('moyenne' if y and y < 860 else 'basse')
    sites = ' · '.join(b['t'] for b in m['blocks'] if b['b'] == 'SITE')
    put(ws, r, [q, ' > '.join(avant) or 'rien', y, haut, m['n_sites'], sites]); r += 1

# 4. À vérifier
ws = wb.create_sheet('À vérifier')
r = header(ws, 'À vérifier : langue mélangée (francophones ou flamands ?) et volumes de villages',
           ['Mot-clé', 'Volume', 'KD', 'Pourquoi'], [46, 9, 6, 70],
           note='SEMrush donne un seul volume pour toute la Belgique : ces mots peuvent venir des deux communautés.')
for o in D['mixte'][:150]:
    put(ws, r, [o['p'], o['v'], o['kd'], 'mot anglais sans marque française ni ville wallonne/bruxelloise']); r += 1
for i in [x for x in rows if x['suspect']][:60]:
    put(ws, r, [i['p'], i['v'], i['kd'], 'village près de Verviers : volume trop haut pour sa taille'], RED); r += 1

# 5. Voisins
ws = wb.create_sheet('Voisins (SEO, marketing)')
r = header(ws, 'Marché voisin : agences marketing / référencement / communication (pas de la création de site)',
           ['Mot-clé', 'Volume', 'KD'], [50, 9, 6])
for o in D['voisin']:
    put(ws, r, [o['p'], o['v'], o['kd']]); r += 1

wb.save(OUT)
print('écrit', OUT, len(rows), 'mots')
