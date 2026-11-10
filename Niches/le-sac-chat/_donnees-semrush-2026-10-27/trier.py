# Trie l'export SEMrush de le-sac-chat.com : un mot-clé par ligne, rien n'est jeté.
# Chaque mot reçoit une famille (produit, voyage, enseigne, hors niche...), un critère
# (taille, avion, chaton...) et la page du site qui devrait le porter.
# Usage : python3 trier.py sortie.csv sortie.md [sacs.csv]
import csv, json, re, sys, unicodedata, collections, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_CSV = sys.argv[1]
OUT_MD = sys.argv[2]
OUT_SACS = sys.argv[3] if len(sys.argv) > 3 else None

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r"[’'\-]", ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

STOP = {'de', 'du', 'des', 'pour', 'en', 'a', 'la', 'le', 'les', 'l', 'd', 'et', 'sur', 'un', 'une', 'son', 'sa', 'ses', 'mon', 'avec', 'dans'}
def key_variant(s):
    # Google regroupe accents, pluriels et ordre des mots : même clé = même recherche.
    words = [re.sub(r'(x|s)$', '', w) for w in norm(s).split()]
    return ' '.join(sorted(w for w in words if w not in STOP))

def has(n, pat):
    return re.search(pat, n) is not None

# Codes d'intention de l'API interne Keyword Magic (vérifié : les mots « gifi » portent le code 1).
INTENTS = {0: 'commerciale', 1: 'navigation', 2: 'information', 3: 'transaction'}

CHAT = r"\b(chat|chats|chaton|chatons|felin|feline|felins|maine coon|sphynx|ragdoll|persan|bengal|siamois|british shorthair|chartreux)\b"
AUTRE_ANIMAL = r"\b(chien|chiens|chiot|chiots|lapin|lapins|furet|furets|cochon d inde|cochons d inde|hamster|rat|rats|oiseau|oiseaux|perroquet|tortue|poule|poules|cobaye|chinchilla|reptile|serpent|lezard|poisson)\b"

ENSEIGNES = r"\b(gifi|action|animalis|zooplus|maxi ?zoo|maxizoo|jardiland|truffaut|botanic|carrefour|auchan|leclerc|lidl|aldi|intermarche|casino|amazon|cdiscount|temu|aliexpress|ali express|shein|wish|ebay|decathlon|ikea|la foir ?fouille|foir ?fouille|centrakor|stokomani|noz|tedi|hema|b ?& ?m|maisons? du monde|conforama|kiabi|primark|leroy merlin|castorama|bricorama|gamm vert|point vert|delbard|medor ?et ?cie|wanimo|zoomalia|polytrans|oscar ?(et|&)? ?plume|pecute|ibiyaya|trixie|ferplast|catit|petsafe|sherpa|pawhut|kerbl|savic|stefanplast|imac|nobby|karlie|flamingo|vadigran|zolux|beeztees|hunter|bobby|martin sellier|vetocanis|tractive|petcube|kong|feandrea|navaris|petcomer|lovpe|petshop|pet shop|monoprix|la redoute|vinted|leboncoin|bon coin|occasion|go sport|norauto|feu vert)\b"

# Un mot qui parle clairement de déplacement : il sauve un mot ambigu (« litière de voyage », « vomit en voiture »).
TRANSPORT_FORT = r"\b(transport|transports|transporter|transporte|voyage|voyager|voyages|cabine|avion|train|sncf|voiture|hublot|bulle|ventral|bandouliere|demenagement|demenager|vacances)\b"
SAC = r"\b(sac|sacs|sacoche|ventral|bandouliere|echarpe|portage)\b"

SANTE = r"\b(sterilisation|sterilise|steriliser|castration|castrer|vermifuge|antiparasitaire|abces|maladie|malade|symptome|symptomes|soigner|soin|soins|consultation|urgence|urgences|traitement|medicament|antibiotique|diarrhee|fievre|infection|cancer|mort|mourir|euthanasie|euthanasier|tumeur|operation|chirurgie|prise de sang|radio|echographie|dent|dents|detartrage|yeux|oeil|otite|toux|eternue|gale|teigne|coryza|typhus|leucose|fiv|diabete|rein|reins|insuffisance|allergie|blessure|blesse|plaie|fracture|gestation|enceinte|accouchement|mise bas|tarif|tarifs|ordonnance|vaccin|vaccins|vaccination|puces|tique|tiques|vers|conjonctival|conjonctivite|lacrymal|oeil|paupiere)\b"
HORS_NICHE = [
    # (nom, motif, toujours hors niche même avec un mot de transport ?)
    ('conversation (chat en ligne)', r"\b(chat ?gpt|chatgpt|tchat|chat en ligne|messenger|whatsapp|snap|discord|twitch|chat gratuit|chat video|live chat|chat bot|chatbot|service client|sav|contact|assistance|conseiller)\b", True),
    ('lessive Le Chat (marque)', r"\b(lessive|lave linge|detergent|adoucissant)\b", True),
    ('fait divers', r"\b(ecrase|ecrasee|tue|tuee|abandonne|abandonnee|maltraitance|police|proces|amende|neko|accident)\b", True),
    ('santé (YMYL, à éviter)', SANTE, False),
    ('litière', r"\b(litiere|litieres|bac|bacs|maison de toilette|toilette pour chat|toilettes pour chat|autolavante|auto nettoyante|automatique)\b", False),
    ('panier pour dormir', r"\b(panier|paniers|corbeille|couchage|coussin|niche|dodo|lit|lits|hamac|tapis|plaid|dormir)\b", False),
    ('cage / enclos d intérieur', r"\b(cage|cages|enclos|parc|chatterie|isolement|volière|voliere)\b", False),
    ('nourriture', r"\b(croquette|croquettes|patee|nourriture|friandise|friandises|aliment|pate|sachet|sachets|kg de|kilos? de|gamelle|fontaine)\b", False),
    ('jouet / griffoir', r"\b(jouet|jouets|griffoir|griffoirs|arbre a chat|herbe a chat|cataire|tunnel|balle)\b", False),
    ('sac à main / mode', r"\b(sac a main|pochette|tote ?bag|tote|cabas|sac en toile|imprime|motif|tete de chat|oreilles de chat|oreille de chat|forme de chat|en forme|chat noir|hello kitty|kitty|gabby|chat potte|chapeau|bijou|porte monnaie|porte cle|porte cles|trousse|cartable|sac a dos scolaire|ecole|maternelle|sac banane|peluche|pyjama|t shirt|tee shirt|pull|coque|telephone)\b", False),
    ('sac poubelle / aspirateur', r"\b(poubelle|poubelles|aspirateur|congelation|biodegradable)\b", False),
]
PORTE = r"\b(porte|portes|chatiere|cale|barriere|fenetre|grillage|filet|moustiquaire)\b"

FAMILLES_PRODUIT = [
    ('poussette / roulettes', r"\b(poussette|poussettes|roulette|roulettes|trolley|chariot|roues|caddie)\b"),
    ('hublot / bulle / astronaute', r"\b(hublot|bulle|astronaute|capsule|transparent|transparente|panoramique)\b"),
    ('caisse / cage / boîte rigide', r"\b(caisse|caisses|cage|cages|boite|boites|box|kennel|transportin)\b"),
    ('panier de transport', r"\b(panier|paniers|corbeille|osier)\b"),
    ('sac de contention (toilettage, véto)', r"\b(contention|sac de toilettage|sac toilettage|sac pour couper les griffes)\b"),
    ('sac ventral / bandoulière / portage', r"\b(ventral|bandouliere|portage|porte bebe|echarpe|epaule|sling|kangourou|sac porte chats?)\b"),
    ('sac à dos', r"\b(sac a dos|sac dos|sacs a dos|sac a dis|backpack)\b"),
    ('sac de transport / sac pour chat', r"\b(sac|sacs|sacoche|bagage)\b"),
]
HARNAIS = r"\b(harnais|laisse|laisses|longe)\b"

VOYAGE = [
    ('avion', r"\b(avion|cabine|soute|aerien|aerienne|aeroport|vol|vols|compagnie|iata|air france|transavia|easyjet|ryanair|vueling|volotea|air algerie|royal air maroc|tunisair|corsair|air caraibes|air austral|turkish|lufthansa|klm|emirates|qatar)\b"),
    ('train', r"\b(train|sncf|tgv|ouigo|eurostar|thalys|ter)\b"),
    ('voiture', r"\b(voiture|auto|automobile|route|siege|ceinture|camping car)\b"),
    ('bus / métro', r"\b(bus|car|metro|tram|transports en commun|rer|blablacar|flixbus)\b"),
    ('vacances / garde', r"\b(vacances|partir|garder|garde|pension|pet sitter|petsitter|camping|hotel)\b"),
    ('déménagement', r"\b(demenagement|demenager|demenage)\b"),
    ('vétérinaire (y aller)', r"\b(veterinaire|veto|clinique)\b"),
    ('balade / harnais', r"\b(balade|balader|promener|promenade|sortir|harnais|laisse|randonnee|rando|velo|exterieur|dehors)\b"),
    ('papiers / passeport / douane', r"\b(passeport|vaccin|vaccins|douane|papiers|frontiere|identification|puce|tatouage|certificat)\b"),
    ('stress / calmer', r"\b(stress|stresse|calmer|calme|anxieux|anxiete|miaule|miaulement|tranquillisant|feliway|calmant|peur|vomi|vomit|vomissement|mal des transports|nausee)\b"),
    ('voyage (général)', r"\b(voyage|voyager|voyages|deplacement|deplacer|trajet|transport|transports|transporter)\b"),
]
VETO_TRANSPORT = r"\b(emmener|amener|aller|transport|transporter|caisse|sac|cage|panier|voiture|stress|peur|calmer|attraper|mettre)\b"

CRITERES = [
    ('2 chats', r"\b(2 chats|deux chats|double|2 places|3 chats)\b"),
    ('chaton', r"\b(chaton|chatons|petit chat)\b"),
    ('grand chat / XXL', r"\b(xxl|xl|grand|grande|grands|gros|grosse|maine coon|large|geant)\b"),
    ('10 kg et plus', r"\b(10 ?kg|12 ?kg|15 ?kg|8 ?kg|9 ?kg|20 ?kg|10 kilos?)\b"),
    ('7 kg', r"\b(7 ?kg|6 ?kg|5 ?kg|7 kilos?)\b"),
    ('extensible / pliable', r"\b(extensible|extensibles|pliable|pliant|pliante|repliable|agrandissable)\b"),
    ('avion / cabine', r"\b(avion|cabine|soute|aerien|aerienne|vol|iata)\b"),
    ('voiture', r"\b(voiture|auto|siege|ceinture)\b"),
    ('train', r"\b(train|sncf|tgv)\b"),
    ('prix / pas cher', r"\b(pas cher|prix|promo|solde|soldes|discount|economique|bon marche|moins cher)\b"),
    ('meilleur / avis / comparatif', r"\b(meilleur|meilleurs|meilleure|avis|comparatif|test|top|classement|ideal)\b"),
    ('matière / couleur / style', r"\b(cuir|toile|tissu|osier|plastique|rigide|souple|noir|noire|blanc|blanche|rose|bleu|bleue|gris|grise|beige|vert|verte|rouge|marron|kaki|design|luxe|original|originale|chic|elegant)\b"),
    ('ventilé / confort', r"\b(ventile|aere|aeree|respirant|respirante|confort|confortable|isotherme|rafraichissant|climatise)\b"),
]

INFO = r"\b(comment|pourquoi|quel|quelle|quels|quelles|est ce|peut on|faut il|combien|c est quoi|que faire|conseil|conseils|astuce|astuces|guide|regle|regles|reglementation|autorise|autorisee|accepte|obligatoire|tuto|diy|fabriquer|faire un|coudre|patron|habituer|apprendre|eduquer)\b"
COMPARAISON = r"\b(ou|vs|versus)\b"
OU_ACHETER = r"\bou (acheter|trouver|achete)\b"

PAGE = [
    ('avion / cabine', '/collections/sac-de-transport-avion-pour-chat'),
    ('2 chats', '/collections/sac-de-transport-pour-2-chats'),
    ('chaton', '/collections/sac-de-transport-pour-chaton'),
    ('10 kg et plus', '/collections/sac-de-transport-pour-chat-10-kg'),
    ('7 kg', '/collections/sac-de-transport-pour-chat-7-kg'),
    ('grand chat / XXL', '/collections/sac-de-transport-pour-chat-xxl'),
    ('extensible / pliable', '/collections/sac-transport-chat-extensible'),
]
PAGE_FAMILLE = {
    'sac à dos': '/collections/sac-a-dos-pour-chat',
    'caisse / cage / boîte rigide': '/collections/caisse-de-transport-pour-chat',
    'panier de transport': '/collections/panier-transport-chat',
    'sac de transport / sac pour chat': '/collections/tous-nos-sacs (ou accueil)',
    'transport (type non précisé)': '/collections/tous-nos-sacs (ou accueil)',
    'hublot / bulle / astronaute': 'aucune page (à créer ?)',
    'sac ventral / bandoulière / portage': 'aucune page (à créer ?)',
    'poussette / roulettes': 'aucune page (à créer ?)',
    'sac de contention (toilettage, véto)': 'aucune page (à créer ?)',
}

def first(n, table):
    for t in table:
        if has(n, t[1]):
            return t[0]
    return ''

def all_of(n, table):
    return [name for name, pat in table if has(n, pat)]

def hors_niche(n):
    fort = has(n, TRANSPORT_FORT)
    for nom, pat, toujours in HORS_NICHE:
        if has(n, pat) and (toujours or not fort):
            return nom
    if has(n, PORTE) and not fort and not has(n, SAC):
        return 'porte / chatière'
    if n in ('chat sncf', 'sncf chat'):
        return 'conversation (chat en ligne)'
    return ''

def classer(r):
    n = norm(r['mot_cle'])
    criteres = all_of(n, CRITERES)
    r['criteres'] = ' + '.join(criteres)
    m = re.search(ENSEIGNES, n)
    r['enseigne'] = m.group(0) if m else ''
    r['a_verifier'] = ''
    produit = first(n, FAMILLES_PRODUIT)
    voyage = first(n, VOYAGE)
    info = has(n, INFO)
    fort = has(n, TRANSPORT_FORT)
    hors = hors_niche(n)
    if hors:
        return 'hors niche', hors, ''
    if not has(n, CHAT):
        if has(n, AUTRE_ANIMAL):
            return 'autre animal (sans chat)', produit or voyage or '-', ''
        return 'sans le mot chat', produit or voyage or '-', ''
    if r['enseigne']:
        return 'enseigne / marque', r['enseigne'], ''
    if has(n, HARNAIS) and not info:
        return 'produit voisin', 'harnais / laisse', 'aucune page (produit absent du site)'
    if produit and has(n, COMPARAISON) and not has(n, OU_ACHETER) and not info:
        return 'question / blog', 'comparatif (X ou Y)', 'article de blog'
    if not produit and not info and has(n, r"\b(transport|transports|transporter)\b") and voyage == 'voyage (général)':
        produit = 'transport (type non précisé)'
    if produit and not info:
        if not fort and produit.startswith('sac'):
            r['a_verifier'] = 'sac à motif chat ?'
        if not fort and produit.startswith('caisse') and not has(n, r"\b(cage|boite)\b"):
            r['a_verifier'] = 'caisse = litière ?'
        for crit, url in PAGE:
            if crit in criteres:
                return 'produit', produit, url
        return 'produit', produit, PAGE_FAMILLE.get(produit, '')
    if voyage == 'vétérinaire (y aller)' and not has(n, VETO_TRANSPORT):
        return 'hors niche', 'santé (YMYL, à éviter)', ''
    if voyage or info or produit:
        return 'question / blog', voyage or ('choisir / utiliser un sac' if produit else 'autre question'), 'article de blog'
    return 'autre (chat sans transport)', '-', ''

rows = {}
# Tirages : graines générales (ici), graines de race (races/), mode related filtré « sac » + « chat » (tout/).
for f in sorted(glob.glob(os.path.join(HERE, '*.json')) + glob.glob(os.path.join(HERE, 'races', '*.json')) + glob.glob(os.path.join(HERE, 'tout', '*.json'))):
    graine = os.path.relpath(f, HERE)[:-5]
    for k in json.load(open(f)):
        p = k['phrase']
        r = rows.setdefault(p, {'mot_cle': p, 'volume': k['volume'], 'cpc_usd': k.get('cpc'), 'kd': k.get('kd'),
                                'intents': '+'.join(INTENTS.get(i, str(i)) for i in (k.get('intents') or [])),
                                'resultats': k.get('results'), 'graines': set()})
        r['graines'].add(graine)

for r in rows.values():
    r['famille'], r['sous_famille'], r['page_cible'] = classer(r)
    r['variante'] = key_variant(r['mot_cle'])

ORDRE = ['produit', 'produit voisin', 'question / blog', 'enseigne / marque', 'autre animal (sans chat)', 'sans le mot chat', 'autre (chat sans transport)', 'hors niche']
# Les sacs d'abord : c'est le cœur du site.
ORDRE_PRODUIT = ['sac de transport / sac pour chat', 'sac à dos', 'hublot / bulle / astronaute', 'sac ventral / bandoulière / portage', 'sac de contention (toilettage, véto)', 'transport (type non précisé)', 'poussette / roulettes', 'panier de transport', 'caisse / cage / boîte rigide']
def rang_sous(r):
    return (ORDRE_PRODUIT.index(r['sous_famille']), '') if r['sous_famille'] in ORDRE_PRODUIT else (99, r['sous_famille'])
ordered = sorted(rows.values(), key=lambda r: (ORDRE.index(r['famille']), rang_sous(r), -r['volume'], r['mot_cle']))
ENTETE = ['mot_cle', 'volume_mois', 'cpc_usd', 'kd', 'intention', 'famille', 'sous_famille', 'criteres', 'page_cible', 'a_verifier', 'enseigne', 'resultats_google', 'graines']
def ecrire(path, liste):
    with open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(ENTETE)
        for r in liste:
            cpc = '' if r['cpc_usd'] is None else str(r['cpc_usd']).replace('.', ',')
            w.writerow([r['mot_cle'], r['volume'], cpc, r['kd'], r['intents'], r['famille'], r['sous_famille'], r['criteres'], r['page_cible'], r['a_verifier'], r['enseigne'], r['resultats'], ' + '.join(sorted(r['graines']))])
ecrire(OUT_CSV, ordered)

# Raji (2026-10-27) : le mot « sac » ET le mot « chat », dans n'importe quel ordre, quelle que soit la famille.
# Du plus cherché au moins cherché ; le hors niche (croquettes, litière, sac à main...) en dernier.
MOT_SAC = r"\b(sac|sacs|sacoche|sacoches)\b"
MOT_CHAT = r"\b(chat|chats|chaton|chatons)\b"
sacs = [r for r in rows.values() if has(norm(r['mot_cle']), MOT_SAC) and has(norm(r['mot_cle']), MOT_CHAT)]
sacs.sort(key=lambda r: (r['famille'] == 'hors niche', -r['volume'], r['mot_cle']))
if OUT_SACS:
    ecrire(OUT_SACS, sacs)

# Volumes dédoublonnés : une clé de variante = une recherche Google, on garde le plus gros volume.
def dedup(rs):
    best = {}
    for r in rs:
        if r['volume'] > best.get(r['variante'], {'volume': -1})['volume']:
            best[r['variante']] = r
    return list(best.values())

allr = list(rows.values())
L = []
L.append(f"Mots-clés uniques : {len(allr)} · dont à 0 recherche/mois : {sum(1 for r in allr if r['volume'] == 0)}")
L.append(f"Graines ({len({g for r in allr for g in r['graines']})}) : {', '.join(sorted({g for r in allr for g in r['graines']}))}")

def bloc(title, field, subset, nhead=3, multi=False):
    L.append('')
    L.append(f"## {title}")
    L.append('| Groupe | Mots | dont à 0 | Recherches/mois (dédoublonné) | Têtes |')
    L.append('|---|---|---|---|---|')
    groups = collections.defaultdict(list)
    for r in subset:
        keys = (r[field].split(' + ') if r[field] else ['(aucun)']) if multi else [r[field]]
        for k in keys:
            groups[k].append(r)
    for g, rs in sorted(groups.items(), key=lambda kv: -sum(x['volume'] for x in dedup(kv[1]))):
        d = dedup(rs)
        tete = ' · '.join(f"`{x['mot_cle']}` {x['volume']}" for x in sorted(d, key=lambda x: -x['volume'])[:nhead])
        L.append(f"| {g or '-'} | {len(rs)} | {sum(1 for x in rs if x['volume'] == 0)} | {sum(x['volume'] for x in d)} | {tete} |")

bloc('Par famille', 'famille', allr)
prod = [r for r in allr if r['famille'] == 'produit']
bloc('Produit, par type', 'sous_famille', prod)
bloc('Produit, par page cible', 'page_cible', prod)
bloc('Produit, par critère (un mot peut compter dans plusieurs critères)', 'criteres', prod, multi=True)
bloc('Questions / blog, par sujet', 'sous_famille', [r for r in allr if r['famille'] == 'question / blog'], nhead=4)
bloc('Enseignes et marques', 'sous_famille', [r for r in allr if r['famille'] == 'enseigne / marque'], nhead=2)
sacs_niche = [r for r in sacs if r['famille'] != 'hors niche']
L.append('')
L.append(f"## Sacs pour chat : les 150 plus cherchés (variantes regroupées)")
L.append(f"{len(sacs_niche)} mots contiennent les mots « sac » et « chat » (hors hors-niche), dont {sum(1 for r in sacs_niche if r['volume'] == 0)} à 0 recherche. La liste complète est dans le CSV des sacs.")
L.append('')
L.append('| Mot-clé | Vol./mois | KD | Famille | Page cible |')
L.append('|---|---|---|---|---|')
for r in sorted(dedup(sacs_niche), key=lambda x: -x['volume'])[:150]:
    L.append(f"| `{r['mot_cle']}` | {r['volume']} | {r['kd'] if r['kd'] is not None else '-'} | {r['famille']} · {r['sous_famille']} | {r['page_cible'] or '-'} |")
bloc('Hors niche (gardé dans le CSV, pas à viser)', 'sous_famille', [r for r in allr if r['famille'] == 'hors niche'], nhead=2)
open(OUT_MD, 'w').write('\n'.join(L) + '\n')
print('\n'.join(L[:3]))
print('sacs :', len(sacs), 'dont hors niche', sum(1 for r in sacs if r['famille'] == 'hors niche'))
