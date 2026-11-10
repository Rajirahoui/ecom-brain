# Trie l'export SEMrush carrelage adhésif : garde les mots d'acheteurs dans le thème,
# range par produit, pièce et motif, regroupe les variantes (accents, pluriels).
import csv, json, re, sys, unicodedata, collections, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_CSV = sys.argv[1]
OUT_MD = sys.argv[2]

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r"[’'\-]", ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def key_variant(s):
    # Google regroupe accents, pluriels et ordre des mots : même clé = même recherche.
    words = [re.sub(r'(x|s)$', '', w) for w in norm(s).split()]
    words = [w for w in words if w not in ('de', 'du', 'des', 'pour', 'en', 'a', 'la', 'le', 'les', 'l', 'd', 'et', 'sur')]
    return ' '.join(sorted(words))

def has(n, pat):
    return re.search(pat, n) is not None

ENSEIGNES = r"\b(leroy|merlin|castorama|casto|brico ?depot|bricomarche|bricorama|mr bricolage|weldom|point p|lapeyre|ikea|action|gifi|lidl|aldi|amazon|temu|aliexpress|ali express|shein|wish|foir ?fouille|maison du monde|maisons du monde|but|conforama|centrakor|hema|stokomani|b ?& ?m|maxi bazar|cdiscount|ebay|carrefour|auchan|leclerc|intermarche|decathlon|darty|boulanger|la redoute|tedi|normal|noz|zodio|alinea|smart ?tiles|smarttiles|d ?c ?fix|dcfix|venilia|quick ?step|gerflor|tarkett|grosfillex|lsc|ultragrip|bricoman|kiloutou|manomano|mano mano|thesmarttiles|vente unique|leboncoin|bon coin)\b"
OCCASION = r"\b(occasion|gratuit)\b"
INFO = r"\b(comment|pourquoi|tuto|tutoriel|est ce|quel|quelle|quels|quelles|peut on|peut ton|combien|c est quoi|definition|diy|fabriquer|soi meme|you ?tube|video|videos)\b"
RETRAIT = r"^(comment |pour )?(enlever|retirer|decoller|nettoyer|detacher|decaper)\b"
COLLE = r"\b(colle|coller|mortier|joint|joints|primaire|mastic|scotch|ruban|double face|bande)\b"
HORS_SUJET = r"\b(voiture|moto|vitre|fenetre|frigo|refrigerateur|ordinateur|telephone|ongle|ongles|enfant|bebe|lettre|chiffre|prenom|nom|logo|personnalise|imprimante|cricut|papier peint|tapisserie)\b"

def produit(n):
    if has(n, r'\b(dalle|dalles|lame|lames|parquet|lino|linoleum|vinyle sol|moquette|plafond)\b') and (not has(n, r'\b(carrelage|carreau|carreaux|faience)\b') or has(n, r'\b(sol|pvc|vinyle|sur (du |le )?carrelage)\b')):
        return 'sol / dalles (autre produit)'
    if has(n, r'\bcredence') and has(n, r'\b(inox|alu|aluminium|verre|miroir|plexi|panneau|panneaux|plaque|plaques|metal|cuivre|bois)\b') and not has(n, r'\b(carrelage|carreau|carreaux|faience|ciment|zellige|metro)\b'):
        return 'credence en panneau (autre produit)'
    return 'carreaux adhesifs (coeur)'

PIECES = [
    ('salle de bain', r'\b(salle de bain|salle d eau|sdb|douche|baignoire|lavabo)'),
    ('cuisine', r'\b(cuisine|credence|plan de travail)'),
    ('sol / escalier', r'\b(sol|escalier|marche|marches|contremarche|contre marche|terrasse)\b'),
    ('wc', r'\b(wc|toilette|toilettes)\b'),
    ('meuble / lave-mains', r'\b(meuble|meubles|lave mains?|lave main)\b'),
    ('mur (sans piece)', r'\b(mur|mural|murale|muraux|murales)\b'),
]
MOTIFS = [
    ('carreaux de ciment', r'\bciment'),
    ('zellige', r'\bzell?ig'),
    ('metro', r'\bmetro\b'),
    ('tomette / hexagonal', r'\b(tomette|tommette|hexagon)'),
    ('terrazzo', r'\bterrazzo'),
    ('marbre', r'\bmarbre'),
    ('azulejos / portugais / marocain', r'\b(azulejo|portugais|portugaise|marocain|marocaine|espagnol|mexicain|andalou)'),
    ('mosaique', r'\bmosaique'),
    ('couleur noir / blanc, damier', r'\b(noir et blanc|damier|noir|blanc)\b'),
    ('ancien / vintage / retro', r'\b(ancien|ancienne|vintage|retro|annees)'),
    ('imitation (bois, pierre, carrelage)', r'\b(imitation|effet|aspect|facon)\b'),
    ('3d / relief', r'\b(3d|relief|epais)\b'),
]

def first(n, table):
    for name, pat in table:
        if has(n, pat):
            return name
    return '-'

rows = {}
for f in glob.glob(os.path.join(HERE, '*.json')):
    graine = os.path.basename(f)[:-5]
    for k in json.load(open(f)):
        p = k['phrase']
        r = rows.setdefault(p, {'mot_cle': p, 'volume': k['volume'], 'cpc_usd': k.get('cpc'), 'kd': k.get('kd'),
                                'intents': '-'.join(map(str, k.get('intents') or [])), 'graines': set()})
        r['graines'].add(graine)

for r in rows.values():
    n = norm(r['mot_cle'])
    raison = ''
    if has(n, ENSEIGNES): raison = 'enseigne / marque'
    elif has(n, OCCASION): raison = 'occasion / gratuit'
    elif has(n, RETRAIT): raison = 'retrait / nettoyage'
    elif has(n, COLLE): raison = 'colle / pose (pas le produit)'
    elif has(n, INFO): raison = 'information'
    elif has(n, HORS_SUJET): raison = 'hors sujet'
    elif r['intents'] == '1': raison = 'information (SEMrush)'
    r['garde'] = 'non' if raison else 'oui'
    r['raison'] = raison
    r['produit'] = produit(n)
    r['piece'] = first(n, PIECES)
    r['motif'] = first(n, MOTIFS)
    r['ambigu'] = 'colle ?' if has(n, r'\badhesif (pour|sur|de) carrelage\b') else ''
    r['variante'] = key_variant(r['mot_cle']) + (' |colle?' if r['ambigu'] else '')

ordered = sorted(rows.values(), key=lambda r: -r['volume'])
with open(OUT_CSV, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['mot_cle', 'volume_mois', 'cpc_usd', 'kd', 'intents', 'garde', 'raison_exclusion', 'produit', 'piece', 'motif', 'a_verifier', 'graines'])
    for r in ordered:
        w.writerow([r['mot_cle'], r['volume'], r['cpc_usd'], r['kd'], r['intents'], r['garde'], r['raison'], r['produit'], r['piece'], r['motif'], r['ambigu'], ' + '.join(sorted(r['graines']))])

# Volumes dédoublonnés : une clé de variante = une recherche Google, on garde le plus gros volume.
def dedup(rs):
    best = {}
    for r in rs:
        if r['volume'] > best.get(r['variante'], {'volume': -1})['volume']:
            best[r['variante']] = r
    return list(best.values())

kept = [r for r in ordered if r['garde'] == 'oui']
L = []
L.append(f"Mots-clés uniques tirés : {len(rows)} · gardés (acheteurs, dans le thème) : {len(kept)} · retirés : {len(rows)-len(kept)}")
L.append(f"Graines : {', '.join(sorted({g for r in rows.values() for g in r['graines']}))}")
L.append('')
L.append('Retirés par motif :')
for raison, c in collections.Counter(r['raison'] for r in ordered if r['garde'] == 'non').most_common():
    vol = sum(r['volume'] for r in ordered if r['raison'] == raison)
    L.append(f"- {raison} : {c} mots, {vol} recherches/mois")

def bloc(title, field, subset):
    L.append('')
    L.append(f"## {title}")
    L.append('| Groupe | Mots | Recherches/mois (dédoublonné) | Brut SEMrush | Têtes | CPC moyen |')
    L.append('|---|---|---|---|---|---|')
    groups = collections.defaultdict(list)
    for r in subset:
        groups[r[field]].append(r)
    for g, rs in sorted(groups.items(), key=lambda kv: -sum(x['volume'] for x in dedup(kv[1]))):
        d = dedup(rs)
        tete = ' · '.join(f"`{x['mot_cle']}` {x['volume']}" for x in sorted(d, key=lambda x: -x['volume'])[:3])
        cpcs = [x['cpc_usd'] for x in rs if x['cpc_usd']]
        cpc = f"{sum(cpcs)/len(cpcs):.2f} $" if cpcs else '-'
        L.append(f"| {g} | {len(rs)} | {sum(x['volume'] for x in d)} | {sum(x['volume'] for x in rs)} | {tete} | {cpc} |")

bloc('Par produit', 'produit', kept)
coeur = [r for r in kept if r['produit'] == 'carreaux adhesifs (coeur)']
bloc('Coeur de niche, par pièce', 'piece', coeur)
bloc('Coeur de niche, par motif', 'motif', coeur)

L.append('')
L.append('## Top 60 du coeur de niche (dédoublonné)')
L.append('| Mot-clé | Vol./mois | CPC | KD | Pièce | Motif | À vérifier |')
L.append('|---|---|---|---|---|---|---|')
for r in sorted(dedup(coeur), key=lambda x: -x['volume'])[:60]:
    L.append(f"| `{r['mot_cle']}` | {r['volume']} | {r['cpc_usd']} | {r['kd']} | {r['piece']} | {r['motif']} | {r['ambigu']} |")
open(OUT_MD, 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:12]))
